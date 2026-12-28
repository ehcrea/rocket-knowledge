// The one physics file: lessons, labs, builder, game and tests all use these numbers. phys.py puts it in Main.dc.html.
// ROCKET is our own two-stage rocket. It is invented, with values typical of kerosene rockets. Units: SI (kg, N, m, s).
const PHYS = (() => {
  const G0 = 9.80665, MU = 3.986004e14, RE = 6371000, P0 = 101325;
  const ROCKET = {
    d: 4.4, length: 57, payload: 8000, fairing: 1800,
    s1: { dry: 22000, prop: 400000, n: 7, T0: 7.6e6, Tv: 8.2e6, isp0: 282, ispv: 304.3, tank: [[4.0, 14.4], [14.4, 31.6]] }, // tanks: fuel, oxygen; metres above the nozzle ends
    s2: { dry: 4500, prop: 108000, n: 1, Tv: 9.3e5, ispv: 348, tank: [[37.2, 40.6], [40.6, 45.4]] },
  };
  const launchMass = (R) => R.s1.dry + R.s1.prop + R.s2.dry + R.s2.prop + R.payload + R.fairing;
  const ve = (isp) => isp * G0;                       // speed of the gas, as the thrust sees it
  const thrust = (mdot, v) => mdot * v;               // N
  const flow = (T, isp) => T / (isp * G0);            // kg/s
  const twr = (T, m) => T / (m * G0);
  const accel = (T, m) => T / m - G0;                 // straight up, no air
  const dv = (isp, m0, m1) => isp * G0 * Math.log(m0 / m1);
  // The gas in a nozzle, ideal and in one direction: g is the ratio of its specific heats, Rg its gas constant, T and pc the chamber.
  // The values are typical of kerosene and oxygen. A real engine reaches a few percent less.
  const GAS = { g: 1.2, Rg: 370, T: 3650, pc: 1.25e7 };
  function nozzle(ratio) { // ratio: area of the end over area of the throat
    const { g, Rg, T, pc } = GAS, k = (g - 1) / 2, area = (M) => Math.pow((1 + k * M * M) * 2 / (g + 1), (g + 1) / (2 * (g - 1))) / M;
    let a = 1, b = 30; for (let i = 0; i < 60; i++) { const m = (a + b) / 2; if (area(m) < ratio) a = m; else b = m; }
    const M = a, Te = T / (1 + k * M * M), pe = pc * Math.pow(Te / T, g / (g - 1)), v = M * Math.sqrt(g * Rg * Te);
    const flux = pc * Math.sqrt(g / (Rg * T)) * Math.pow(2 / (g + 1), (g + 1) / (2 * (g - 1))); // kg per second through 1 m2 of throat
    return { M, T: Te, p: pe, v, push: (pa) => v + (pe - pa) * ratio / flux }; // push: thrust for each kg per second, in m/s
  }
  // our two nozzles: the first from the thrust that is gained without air and the gas each engine burns, the second is typical
  const throat = (q) => q / (GAS.pc * Math.sqrt(GAS.g / (GAS.Rg * GAS.T)) * Math.pow(2 / (GAS.g + 1), (GAS.g + 1) / (2 * (GAS.g - 1))));
  const BELL = { pad: (ROCKET.s1.Tv - ROCKET.s1.T0) / P0 / throat(flow(ROCKET.s1.T0, ROCKET.s1.isp0)), space: 90 };
  const airp0 = (h) => P0 * Math.exp(-h / 7000);
  // One of our first-stage engines with another nozzle, at a height: the thrust, and what the gas does at the end. Where the air is far
  // stronger than the gas, the gas leaves the wall (near 0.35 times the air's pressure) and the rest of the nozzle does nothing.
  const Q1 = flow(ROCKET.s1.T0, ROCKET.s1.isp0) / ROCKET.s1.n, LOSS = nozzle(BELL.pad).push(0) - ve(ROCKET.s1.ispv);
  function bell(ratio, h) {
    const pa = airp0(h), n = nozzle(ratio), u = n.p / pa; let used = ratio;
    if (u < 0.35) { let a = 1.2, b = ratio; for (let i = 0; i < 40; i++) { const m = (a + b) / 2; if (nozzle(m).p > 0.35 * pa) a = m; else b = m; } used = a; }
    return { n, pa, u, used, F: Q1 * (nozzle(used).push(pa) - LOSS) };
  }
  // the best nozzle for a height, up to 150 times the throat
  const bestBell = (h) => { let a = 2, b = 150; for (let i = 0; i < 40; i++) { const m = (a + b) / 2; if (nozzle(m).p > airp0(h)) a = m; else b = m; } return Object.assign(bell(a, h), { ratio: a }); };
  const airp = (h) => P0 * Math.exp(-h / 7000);       // pressure of the air at a height in metres, roughly
  // Pumps: flow in kg/s, pressure in Pa, density in kg/m3, share of the power that ends up in the liquid
  const PUMP = { dp: 1.8e7, eta: 0.7 }, pump = (q, dp, rho, eta) => q * dp / rho / eta;

  // The rocket builder. rho: 1 m3 of fuel and oxygen together, in kg; isp: gas speed against kerosene (Dunn 1997, one comparison for all three).
  const FUELS = { kerosene: { rho: 1026, isp: 1 }, methane: { rho: 801, isp: 368.3 / 354.6 }, hydrogen: { rho: 358, isp: 455.9 / 354.6 } };
  const MATS = { aluminium: 1, steel: 1.4, carbon: 0.7 }; // weight of tanks and structure for the same strength; carbon: NASA's tank tests, steel: our estimate
  const ENG = 150;          // an engine pushes this many times its own weight
  const NEED = 9300;        // m/s to a low orbit, climbing and air included (real designs need 8.7 to 10; game/ascent.js flies each one)
  const SPLIT = { 1: [1], 2: [400 / 508, 108 / 508], 3: [0.74, 0.2, 0.06] };
  // Tanks weigh KT for each m3, legs and fins LEGS for each kg of propellant, upper engines push R2 times the weight: all three follow
  // from our rocket, so that building it gives exactly ROCKET.
  const s1 = ROCKET.s1, s2 = ROCKET.s2, KT = (s2.dry - s2.Tv / G0 / ENG) / (s2.prop / FUELS.kerosene.rho);
  const LEGS = (s1.dry - s1.Tv / G0 / ENG - KT * s1.prop / FUELS.kerosene.rho) / s1.prop, R2 = s2.Tv / G0 / (s2.dry + s2.prop + ROCKET.payload + ROCKET.fairing);
  const OURS = { pay: 8, prop: 508, n: 7, stages: 2, low: 'kerosene', up: 'kerosene', mat: 'aluminium' };
  function build(o) { // payload and propellant in tonnes; returns a rocket like ROCKET, with all its stages in st
    const payload = o.pay * 1e3, fairing = 1000 + 0.1 * payload, st = []; let above = payload + fairing;
    const props = SPLIT[o.stages].map((x) => x * o.prop * 1e3);
    for (let i = o.stages - 1; i >= 0; i--) {
      const prop = props[i], F = FUELS[i ? o.up : o.low], vol = prop / F.rho, tank = KT * MATS[o.mat] * vol; let s;
      if (i) { const Tv = R2 * G0 * (prop + tank + above) / (1 - R2 / ENG); s = { dry: tank + Tv / G0 / ENG, prop, n: 1, Tv, ispv: s2.ispv * F.isp, vol }; }
      else { const T0 = s1.T0 / s1.n * o.n, Tv = s1.Tv / s1.n * o.n; s = { dry: tank + Tv / G0 / ENG + LEGS * prop, prop, n: o.n, T0, Tv, isp0: s1.isp0 * F.isp, ispv: s1.ispv * F.isp, vol }; }
      st.unshift(s); above += s.dry + prop;
    }
    return { payload, fairing, st, s1: st[0], s2: st[1], m0: above };
  }
  // What each stage adds to the speed. The first burns a quarter of its fuel as if at the pad, the rest as if in space. The fairing goes with it.
  function speed(R) {
    const st = R.st || [R.s1, R.s2], out = []; let m = st.reduce((a, s) => a + s.dry + s.prop, R.payload + R.fairing);
    st.forEach((s, i) => { out.push(dv(i ? s.ispv : (s.isp0 + 3 * s.ispv) / 4, m, m - s.prop)); m -= s.prop + s.dry + (i ? 0 : R.fairing); });
    return out;
  }
  // Orbits. h: height in metres; places are x to the right and y up, from the middle of the Earth, moving clockwise.
  const AIR = 80000, DAY = 86164;                     // below AIR a satellite is stopped by the air; one turn of the Earth in seconds
  const round = (h) => Math.sqrt(MU / (RE + h));      // speed on a round orbit
  const period = (a) => 2 * Math.PI * Math.sqrt(a ** 3 / MU);
  const away = (h) => Math.SQRT2 * round(h);          // speed to leave for good
  const hop = (h1, h2) => { const p = RE + h1, q = RE + h2, a = (p + q) / 2, at = (r) => Math.sqrt(MU * (2 / r - 1 / a)); return { first: at(p) - round(h1), second: round(h2) - at(q), t: period(a) / 2 }; }; // from one round orbit to another
  function orbit(s) { // s: x, y, vx, vy. low and high are heights, dir the direction of the lowest point, clockwise from up
    const r = Math.hypot(s.x, s.y), v2 = s.vx ** 2 + s.vy ** 2, rv = s.x * s.vx + s.y * s.vy, H = Math.abs(s.x * s.vy - s.y * s.vx), a = 1 / (2 / r - v2 / MU);
    const ex = ((v2 - MU / r) * s.x - rv * s.vx) / MU, ey = ((v2 - MU / r) * s.y - rv * s.vy) / MU, e = Math.hypot(ex, ey), p = H * H / MU, bound = a > 0 && Number.isFinite(a);
    return { a, e, p, dir: e > 1e-9 ? Math.atan2(ex, ey) : 0, low: p / (1 + e) - RE, high: bound ? a * (1 + e) - RE : Infinity, T: bound ? period(a) : Infinity, r, h: r - RE, v: Math.sqrt(v2) };
  }
  function coast(s, dt) { // the exact place dt seconds on, for any path (universal variables)
    const r0 = Math.hypot(s.x, s.y), q = Math.sqrt(MU), al = 2 / r0 - (s.vx ** 2 + s.vy ** 2) / MU, u = (s.x * s.vx + s.y * s.vy) / q;
    if (al > 1e-12) dt %= period(1 / al);
    const C = (z) => (z > 1e-6 ? (1 - Math.cos(Math.sqrt(z))) / z : z < -1e-6 ? (Math.cosh(Math.sqrt(-z)) - 1) / -z : 0.5 - z / 24), Z = (z) => { const w = Math.sqrt(Math.abs(z)); return z > 1e-6 ? (w - Math.sin(w)) / w ** 3 : z < -1e-6 ? (Math.sinh(w) - w) / w ** 3 : 1 / 6 - z / 120; };
    const f = (c) => { const z = al * c * c; return u * c * c * C(z) + (1 - al * r0) * c ** 3 * Z(z) + r0 * c - q * dt; };
    let a = 0, b = q * dt / r0 + 1; while (f(b) < 0) b *= 2; for (let i = 0; i < 90; i++) { const m = (a + b) / 2; if (f(m) < 0) a = m; else b = m; } // f only rises, so halving always finds it
    const c = (a + b) / 2, z = al * c * c, F = 1 - c * c * C(z) / r0, G = dt - c ** 3 * Z(z) / q, x = F * s.x + G * s.vx, y = F * s.y + G * s.vy, r = Math.hypot(x, y), Fd = q / (r * r0) * (z * Z(z) - 1) * c, Gd = 1 - c * c * C(z) / r;
    return { x, y, vx: Fd * s.x + Gd * s.vx, vy: Fd * s.y + Gd * s.vy };
  }
  const push = (s, dv) => { const v = Math.hypot(s.vx, s.vy); return { x: s.x, y: s.y, vx: s.vx * (1 + dv / v), vy: s.vy * (1 + dv / v) }; }; // forwards, or backwards if below 0
  const ring = (h, v) => ({ x: 0, y: RE + h, vx: v == null ? round(h) : v, vy: 0 });
  const dense = (h) => (h < 11000 ? 1.225 * Math.pow(1 - h / 44331, 4.256) : 0.3639 * Math.exp((11000 - h) / 6342)); // air, kg/m3: the standard atmosphere, good to about 30 km
  // Materials and heat. wall: how thick a round tank must be to hold its pressure; WALL: 3 bar, and what aluminium may carry (300 MPa, a round value)
  const WALL = { p: 3e5, s: 3e8 }, wall = (p, d, s) => p * d / 2 / s;
  // heat: the energy of one kilogram at speed v; BOIL: what one litre of water at 20 degrees needs to become steam
  const BOIL = 4186 * 80 + 2.257e6, heat = (v) => v * v / 2;
  return { bell, bestBell, KT, WALL, wall, BOIL, heat, G0, MU, RE, P0, ROCKET, launchMass, ve, thrust, flow, twr, accel, dv, GAS, nozzle, BELL, throat, airp, PUMP, pump, FUELS, MATS, NEED, OURS, build, speed, AIR, DAY, round, period, away, hop, orbit, coast, push, ring, dense };
})();
