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
  const airp = (h) => P0 * Math.exp(-h / 7000);       // pressure of the air at a height in metres, roughly
  // Pumps: flow in kg/s, pressure in Pa, density in kg/m3, share of the power that ends up in the liquid
  const PUMP = { dp: 1.8e7, eta: 0.7 }, pump = (q, dp, rho, eta) => q * dp / rho / eta;

  // The rocket builder. rho: 1 m3 of fuel and oxygen together, in kg; isp: gas speed against kerosene (Dunn 1997, one comparison for all three).
  const FUELS = { kerosene: { rho: 1026, isp: 1 }, methane: { rho: 801, isp: 368.3 / 354.6 }, hydrogen: { rho: 358, isp: 455.9 / 354.6 } };
  const MATS = { aluminium: 1, steel: 1.4, carbon: 0.7 }; // weight of tanks and structure for the same strength; carbon: NASA's tank tests, steel: our estimate
  const ENG = 150;          // an engine pushes this many times its own weight
  const NEED = 9300;        // m/s to a low orbit, climbing and air included (found by flying designs in game/ascent.js)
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
  function judge(o) {
    const R = build(o), by = speed(R), sum = by.reduce((a, b) => a + b, 0), push = twr(R.s1.T0, R.m0);
    return { R, by, sum, push, spare: sum - NEED, say: push <= 1 ? 'heavy' : push < 1.2 ? 'slow' : sum < NEED ? 'short' : 'orbit' };
  }
  // the most payload, in tonnes, with which the same rocket still reaches orbit (0 if none)
  function most(o) { let a = 0, b = 400; for (let i = 0; i < 40; i++) { const c = (a + b) / 2; if (judge(Object.assign({}, o, { pay: c })).say === 'orbit') a = c; else b = c; } return a; }
  return { G0, MU, RE, P0, ROCKET, launchMass, ve, thrust, flow, twr, accel, dv, GAS, nozzle, BELL, throat, airp, PUMP, pump, FUELS, MATS, NEED, OURS, build, speed, judge, most };
})();
