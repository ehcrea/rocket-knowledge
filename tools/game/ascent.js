// The flight to orbit: the physics, the pilot and nothing that draws. Runs in the page and in node (tools/tests/launch.test.mjs).
// The rocket flies in one plane, eastwards from the pad. Axes, metres from the middle of the Earth, not turning with it:
// x east at the pad, y up at the pad. Angles are measured from straight up, positive towards the east. Numbers from phys.js.
const ASCENT = ((PHYS) => {
  const { G0, MU, RE, P0 } = PHYS, OM = 7.2921e-5, LAT = 28.5 * Math.PI / 180, DT = 1 / 60;
  const OMP = OM * Math.cos(LAT);           // how fast the air turns, seen in the plane of flight
  const AREA = Math.PI / 4 * 5.1 ** 2;      // the fairing is the widest part, 5.1 m
  const GOAL = 200000, SAFE = 150000;       // the height aimed for; an orbit with its lowest point above SAFE counts
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v)), wrap = (a) => a - 2 * Math.PI * Math.round(a / (2 * Math.PI));

  // the standard atmosphere to 85 km, thinning out evenly above
  const LAYERS = [[0, 288.15, -0.0065, 101325], [11000, 216.65, 0, 22632], [20000, 216.65, 0.001, 5474.9], [32000, 228.65, 0.0028, 868.02], [47000, 270.65, 0, 110.91], [51000, 270.65, -0.0028, 66.94], [71000, 214.65, -0.002, 3.956]];
  function air(h) {
    h = Math.max(0, h); let p, T;
    if (h > 84852) { T = 187; p = 0.37 * Math.exp(-(h - 84852) / 6000); } else {
      let b = LAYERS[0]; for (const l of LAYERS) if (h >= l[0]) b = l;
      T = b[1] + b[2] * (h - b[0]); p = b[2] ? b[3] * Math.pow(T / b[1], -G0 * 0.0289644 / (8.31446 * b[2])) : b[3] * Math.exp(-G0 * 0.0289644 * (h - b[0]) / (8.31446 * b[1]));
    }
    return { p, rho: p / (287.05 * T), c: Math.sqrt(1.4 * 287.05 * T) };
  }
  const cd = (M) => (M < 0.8 ? 0.3 : M < 1.2 ? 0.3 + 0.5 * (M - 0.8) : Math.max(0.25, 0.5 - 0.08 * (M - 1.2)));

  // S: the whole state. phase: pad, up (first stage), coast (between the stages), push (second stage), orbit, end
  function start(rocket) {
    const R = rocket || PHYS.ROCKET;
    return { R, t: 0, count: 0, phase: 'pad', x: 0, y: RE, vx: OMP * RE, vy: 0, ang: 0, turn: 0, hold: 0, k: 0, prop: [R.s1.prop, R.s2.prop], on: false, fair: true, sepT: 0,
      help: true, tipped: false, seen: 0, end: '', drops: [], thr: 0, acc: 0, loss: { g: 0, d: 0, s: 0 }, qmax: 0, gmax: 0, log: [], cmd: { turn: 0 } };
  }
  const mass = (S) => (S.k ? 0 : S.R.s1.dry + S.prop[0]) + S.R.s2.dry + S.prop[1] + S.R.payload + (S.fair ? S.R.fairing : 0);
  // what the instruments show, from the state alone
  function look(S) {
    const r = Math.hypot(S.x, S.y), ux = S.x / r, uy = S.y / r, ex = uy, ey = -ux, vr = S.vx * ux + S.vy * uy, vh = S.vx * ex + S.vy * ey;
    const ax = S.vx - OMP * r * ex, ay = S.vy - OMP * r * ey, V = Math.hypot(ax, ay), a = air(r - RE), up = Math.atan2(S.x, S.y);
    const E = (S.vx ** 2 + S.vy ** 2) / 2 - MU / r, H = r * vh, sma = -MU / 2 / E, ecc = Math.sqrt(Math.max(0, 1 + 2 * E * H * H / MU / MU));
    return { r, h: r - RE, ux, uy, ex, ey, vr, vh, ax, ay, V, air: a, q: 0.5 * a.rho * V * V, up, tilt: wrap(S.ang - up), wind: V > 1 ? wrap(Math.atan2(ax, ay) - up) : 0,
      path: wrap(Math.atan2(S.vx, S.vy) - up), sma, ecc, peri: sma > 0 ? sma * (1 - ecc) - RE : -Infinity, apo: sma > 0 ? sma * (1 + ecc) - RE : Infinity, vc: Math.sqrt(MU / r) };
  }

  // Where the nose should point, measured from straight up. This is the green mark and the pilot of "Show me".
  const TIP = 7 * Math.PI / 180;
  function mark(S, L) {
    L = L || look(S);
    if (S.phase === 'pad' || (S.phase === 'up' && (S.t < 12 || L.V < 60))) return 0;
    if (S.phase === 'up') return S.t < 24 ? TIP * Math.min(1, (S.t - 12) / 4) : L.wind;
    if (S.phase === 'coast') return Math.min(L.wind, 80 * Math.PI / 180);
    if (S.phase !== 'push') return L.path;
    const ve = S.R.s2.ispv * G0, A = S.R.s2.Tv / mass(S), tgo = Math.max(5, ve / A * (1 - Math.exp(-Math.max(0, L.vc - L.vh) / ve)));
    const need = 6 * (GOAL - L.h) / tgo ** 2 - 4 * L.vr / tgo + MU / L.r ** 2 - L.vh ** 2 / L.r;
    // too low or sinking: first climb out of the air
    const low = L.h < 130000 ? clamp((130000 - L.h) / 60000, 0, 1) * clamp((500 - L.vr) / 400, 0, 1) * 0.95 : 0;
    return Math.PI / 2 - Math.asin(clamp(need / A, -0.3 + low, 0.95));
  }

  const act = { // the buttons
    launch(S) { if (S.phase === 'pad' && !S.count) S.count = 1e-9; },
    drop(S) { if (S.phase !== 'up' || S.prop[0] > 0) return; S.drops.push(body(S, 'booster', -1.2)); S.k = 1; S.phase = 'coast'; S.sepT = S.t; },
    engine(S) { if (S.phase === 'push' && S.prop[1] > 0) S.on = !S.on; },
  };
  const next = (S) => (S.phase === 'pad' ? (S.count ? '' : 'launch') : S.phase === 'up' ? (S.prop[0] > 0 ? '' : 'drop') : S.phase === 'push' && S.prop[1] > 0 ? 'engine' : '');
  const body = (S, kind, dv, side) => ({ kind, x: S.x, y: S.y, vx: S.vx + Math.sin(S.ang) * dv + (side || 0) * Math.cos(S.ang), vy: S.vy + Math.cos(S.ang) * dv - (side || 0) * Math.sin(S.ang), ang: S.ang, spin: kind === 'booster' ? 0.02 : 0.25 * Math.sign(side), t: 0, side: Math.sign(side || 0) });

  // one step of DT seconds
  function step(S) {
    if (S.phase === 'end') return;
    if (S.phase === 'pad') { if (S.count) { S.count += DT; S.thr = clamp((S.count - 0.6) / 2, 0, 1); if (S.count >= 3) { S.phase = 'up'; S.on = true; } } return; }
    const R = S.R, L = look(S), st = S.k ? R.s2 : R.s1, m = mass(S);
    // steering: the pilot turns the wanted direction, the rocket follows at the speed its engines can turn it
    const rate = (S.k ? 4 : 2.5) * Math.PI / 180, c = clamp(S.cmd.turn, -1, 1);
    if (c) { S.hold = S.k || S.tipped || S.t < 1 ? S.hold + c * rate * DT : clamp(S.hold + c * rate * DT, -0.35, 0.35); if (S.phase === 'up' && L.V > 40 && Math.abs(S.hold) > 0.03) S.tipped = true; }
    // Help is only in the controls: hands off, the first stage points into the wind and the second keeps its angle to the horizon.
    // Without help the nose stays where it points among the stars.
    if (!S.help) S.hold -= L.up - (S.up0 === undefined ? L.up : S.up0);
    else if (S.phase === 'up' && S.tipped && !c && Math.abs(wrap(S.hold - L.wind)) < 0.12 && S.t > 24) S.hold += wrap(L.wind - S.hold) * Math.min(1, DT * 1.5);
    S.up0 = L.up;
    // in thick air the wind on the rocket is stronger than its engines can hold: the further off the wind, the harder it pushes back
    let want = S.hold; if (L.q > 2000) { const lim = Math.min(0.6, 3000 / L.q * 1.0); want = L.wind + clamp(wrap(want - L.wind), -lim, lim); }
    const go = clamp(wrap(want - L.tilt) * 1.6, -rate, rate); S.turn += clamp(go - S.turn, -0.06 * DT * 3, 0.06 * DT * 3); S.ang += (S.turn - L.vh / L.r * -1) * DT;
    if (S.phase === 'coast' && S.t - S.sepT > 6) { S.phase = 'push'; S.on = true; }
    // thrust: the first stage gains as the air thins; it eases off where the air presses hardest and near empty
    let T = 0, flow = 0; S.thr = 0;
    if (S.on && S.prop[S.k] > 0) {
      T = S.k ? st.Tv : st.Tv - (st.Tv - st.T0) * L.air.p / P0; flow = S.k ? st.Tv / (st.ispv * G0) : st.T0 / (st.isp0 * G0);
      let th = 1; if (!S.k && L.q > 30000) th = 0.75; if (T * th / m > 4.5 * G0) th = 4.5 * G0 * m / T; T *= th; flow *= th; S.thr = th;
    }
    const D = L.q * cd(L.V / L.air.c) * AREA, free = T === 0 && L.h > 140000;
    S.acc = T / m; S.qmax = Math.max(S.qmax, L.q); S.gmax = Math.max(S.gmax, T / m / G0);
    if (T) { const vi = Math.hypot(S.vx, S.vy), nx = Math.sin(S.ang), ny = Math.cos(S.ang), al = (nx * S.vx + ny * S.vy) / vi; S.loss.g += MU / L.r ** 2 * L.vr / vi * DT; S.loss.d += D / m * DT; S.loss.s += T / m * (1 - al) * DT; }
    if (free) kepler(S, DT); else {
      // midpoint step: the pull and the air half a step on
      const f = (x, y, vx, vy) => { const r = Math.hypot(x, y), rx = vx - OMP * y, ry = vy + OMP * x, V = Math.hypot(rx, ry), dq = V ? D / m / V : 0, g = MU / r ** 3; return [T / m * Math.sin(S.ang) - g * x - dq * rx, T / m * Math.cos(S.ang) - g * y - dq * ry]; };
      const a = f(S.x, S.y, S.vx, S.vy), h = DT / 2, b = f(S.x + S.vx * h, S.y + S.vy * h, S.vx + a[0] * h, S.vy + a[1] * h);
      S.x += (S.vx + a[0] * h) * DT; S.y += (S.vy + a[1] * h) * DT; S.vx += b[0] * DT; S.vy += b[1] * DT;
    }
    S.prop[S.k] = Math.max(0, S.prop[S.k] - flow * DT); S.t += DT;
    for (const d of S.drops) { const r = Math.hypot(d.x, d.y), g = MU / r ** 3; d.vx -= g * d.x * DT; d.vy -= g * d.y * DT; d.x += d.vx * DT; d.y += d.vy * DT; d.ang += d.spin * DT; d.t += DT; }
    if (S.drops.length && S.drops[0].t > 90) S.drops.shift();
    if (S.on && S.prop[S.k] <= 0) { S.on = false; S.log.push([S.k ? 'dry' : 'empty', S.t, L.h, L.V]); }
    if (S.fair && S.k && L.h > 110000) { S.fair = false; S.drops.push(body(S, 'fairing', 0.5, 3), body(S, 'fairing', 0.5, -3)); S.log.push(['fairing', S.t, L.h, L.V]); }
    judge(S);
  }
  // has something been reached, or lost?
  function judge(S) {
    const L = look(S);
    if (S.phase === 'push' && L.peri > SAFE && S.help && S.on && (L.vh >= L.vc || L.peri > GOAL - 5000)) S.on = false; // with help the engine stops by itself
    if (S.phase === 'push' && !S.on && L.peri > SAFE && !S.seen) { S.seen = S.t; S.log.push(['orbit', S.t, L.h, L.V]); }
    if (L.h < 0 && S.t > 1) { S.phase = 'end'; S.on = false; S.end = 'ground'; } else if (S.k && S.t - S.sepT > 5 && L.h < 70000 && L.vr < 0) { S.phase = 'end'; S.on = false; S.end = 'air'; }
    if (S.phase === 'end') S.log.push(['end', S.t, L.h, L.V]);
  }

  // The exact orbit, dt seconds on (Kepler's equation from the present place and speed). No small steps, so it can be as long as you like.
  function kepler(S, dt) {
    const r0 = Math.hypot(S.x, S.y), a = 1 / (2 / r0 - (S.vx ** 2 + S.vy ** 2) / MU); if (!(a > 0)) return false;
    const n = Math.sqrt(MU / a ** 3), sg = (S.x * S.vx + S.y * S.vy) / Math.sqrt(MU * a), k = 1 - r0 / a, M = n * dt; let E = M;
    for (let i = 0; i < 30; i++) { const s = Math.sin(E), c = Math.cos(E), d = (E - k * s + sg * (1 - c) - M) / (1 - k * c + sg * s); E -= d; if (Math.abs(d) < 1e-14) break; }
    const s = Math.sin(E), c1 = 2 * Math.sin(E / 2) ** 2, f = 1 - a / r0 * c1, g = dt - (E - s) / n, x = f * S.x + g * S.vx, y = f * S.y + g * S.vy, r = Math.hypot(x, y);
    const fd = -Math.sqrt(MU * a) / (r * r0) * s, gd = 1 - a / r * c1, vx = fd * S.x + gd * S.vx, vy = fd * S.y + gd * S.vy;
    S.x = x; S.y = y; S.vx = vx; S.vy = vy; return true;
  }
  // may time jump along the exact orbit? Only without thrust, and only if it stays above the air
  const coasting = (S) => S.phase === 'push' && !S.on && look(S).peri > 140000;
  function leap(S, dt) { const u = Math.atan2(S.x, S.y), tilt = S.ang - u; kepler(S, dt); S.t += dt; S.drops.length = 0; S.ang = Math.atan2(S.x, S.y) + tilt; S.turn = 0; S.up0 = Math.atan2(S.x, S.y); }

  // Time in: dt real seconds at speed w. The steps are always DT long, so the flight is the same on every screen; left over is how far
  // the picture is between two steps. pilot(S) is asked before every step.
  function advance(S, dt, w, pilot) {
    if (w > 10 && coasting(S)) { leap(S, dt * w); S.acc0 = 0; S.old = null; return 0; }
    S.acc0 = (S.acc0 || 0) + dt * Math.min(w, 10);
    while (S.acc0 >= DT - 1e-9) { S.acc0 -= DT; S.old = { x: S.x, y: S.y, ang: S.ang, d: S.drops.map((d) => [d, d.x, d.y, d.ang]) }; if (pilot) pilot(S); step(S); }
    return clamp(S.acc0 / DT, 0, 1);
  }
  // "Show me": flies with the same buttons and the same steering as a person
  function pilot(S) {
    const n = next(S); if (n === 'launch') act.launch(S); if (n === 'drop' && S.t - (S.log.length ? S.log[S.log.length - 1][1] : 0) > 1.5) act.drop(S);
    if (S.phase === 'push' && S.on && look(S).peri > GOAL - 5000) act.engine(S);
    const e = wrap(mark(S) - S.hold); S.cmd.turn = S.phase === 'coast' && S.t - S.sepT < 1.5 ? 0 : clamp(e / 0.02, -1, 1);
    if (Math.abs(e) < 0.002) S.cmd.turn = 0;
  }
  return { DT, GOAL, SAFE, AREA, OM, OMP, LAT, air, start, mass, look, mark, act, next, step, kepler, coasting, advance, pilot, wrap, clamp };
})(PHYS);
