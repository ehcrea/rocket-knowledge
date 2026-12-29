// The flight to orbit: the physics, the pilot and nothing that draws. Runs in the page and in node (tools/tests/launch.test.mjs).
// The rocket flies in one plane, eastwards from the pad. Axes, metres from the middle of the Earth, not turning with it:
// x east at the pad, y up at the pad. Angles are measured from straight up, positive towards the east. Numbers from phys.js.
const ASCENT = ((PHYS) => {
  const { G0, MU, RE, P0 } = PHYS, OM = 7.2921e-5, LAT = 28.5 * Math.PI / 180, DT = 1 / 60, RAD = Math.PI / 180, LIFT = 1.1, MOST = 4.5 * G0;         // MOST: the engines never push harder than 4.5 g; LIFT: the clamps let go of a rocket only if it pushes this many times its weight
  const OMP = OM * Math.cos(LAT);           // how fast the air turns, seen in the plane of flight
  const OURS = PHYS.ROCKET, VOL = (OURS.s1.prop + OURS.s2.prop) / PHYS.FUELS.kerosene.rho;
  // How large a rocket from the builder is: its tanks as thick as fits our own rocket, its fairing (5.1 m on ours) as its payload needs.
  function size(R) { const k = R.st && R.st[0].vol ? Math.cbrt(R.st.reduce((a, s) => a + s.vol, 0) / VOL) : 1, d = OURS.d * k; return { k, d, wide: Math.max(d, 5.1 * Math.cbrt(R.payload / OURS.payload)) }; }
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

  // S: the whole state. phase: pad, up (first stage in the air), coast (between two stages), push (above the air), end.
  // st: the stages, 1 to 3; k: the one at the bottom now. tip: how far this rocket should tip over.
  const push = (R) => R.s1.T0 / G0 / (R.m0 || PHYS.launchMass(R)), when = (R) => (R.s1 ? clamp(12 * (push(OURS) - 1) / Math.max(0.01, push(R) - 1), 4, 45) : 0); // tip over at about 60 m/s: 12 s after launch for ours
  function start(rocket, tip) {
    const R = rocket || OURS, st = R.st || [R.s1, R.s2];
    return { R, st, n: st.length, m0: R.m0 || PHYS.launchMass(R), area: Math.PI / 4 * size(R).wide ** 2, tip: tip == null ? tune(R) : tip, t1: when(R), emptyT: 0, t: 0, count: 0, phase: 'pad', x: 0, y: RE, vx: OMP * RE, vy: 0, ang: 0, turn: 0, hold: 0, k: 0, prop: st.map((x) => x.prop), on: false, fair: true, sepT: 0,
      help: true, tipped: false, seen: 0, end: '', drops: [], thr: 0, acc: 0, loss: { g: 0, d: 0, s: 0 }, qmax: 0, gmax: 0, log: [], cmd: { turn: 0 } };
  }
  const mass = (S) => { let m = S.R.payload + (S.fair ? S.R.fairing : 0); for (let i = S.n - 1; i >= S.k; i--) m += S.st[i].dry + S.prop[i]; return m; };
  // a satellite already on its way around the Earth, with a small engine of its own that adds about 1 m/s in each second
  const SAT = { payload: 7200, fairing: 0, m0: 8000, st: [{ dry: 0, prop: 800, Tv: 8000, ispv: 310 }] };
  function ring(h) { const S = start(SAT, 0); return Object.assign(S, { phase: 'push', y: RE + h, vx: Math.sqrt(MU / (RE + h)), ang: Math.PI / 2, turn: 0, hold: Math.PI / 2, fair: false, area: 10, seen: 1e-9, tipped: true, count: 3, byHand: true }); }
  // what the instruments show, from the state alone
  const EARTH = { MU, RE, OMP, air };
  function look(S) { // S.world: another body than the Earth
    const { MU, RE, OMP, air } = S.world || EARTH, r = Math.hypot(S.x, S.y), ux = S.x / r, uy = S.y / r, ex = uy, ey = -ux, vr = S.vx * ux + S.vy * uy, vh = S.vx * ex + S.vy * ey;
    const ax = S.vx - OMP * r * ex, ay = S.vy - OMP * r * ey, V = Math.hypot(ax, ay), a = air(r - RE), up = Math.atan2(S.x, S.y);
    const E = (S.vx ** 2 + S.vy ** 2) / 2 - MU / r, H = r * vh, sma = -MU / 2 / E, ecc = Math.sqrt(Math.max(0, 1 + 2 * E * H * H / MU / MU));
    return { r, h: r - RE, ux, uy, ex, ey, vr, vh, ax, ay, V, air: a, q: 0.5 * a.rho * V * V, up, tilt: wrap(S.ang - up), wind: V > 1 ? wrap(Math.atan2(ax, ay) - up) : 0,
      path: wrap(Math.atan2(S.vx, S.vy) - up), sma, ecc, peri: sma > 0 ? sma * (1 - ecc) - RE : -Infinity, apo: sma > 0 ? sma * (1 + ecc) - RE : Infinity, vc: Math.sqrt(MU / r) };
  }

  // Where the nose should point, measured from straight up. This is the green mark and the pilot of "Show me".
  function mark(S, L) {
    L = L || look(S);
    if (S.phase === 'pad' || (S.phase === 'up' && (S.t < S.t1 || (L.V < 60 && S.t < S.t1 + 2)))) return 0;
    if (S.phase === 'up') return S.t < S.t1 + 12 ? S.tip * Math.min(1, (S.t - S.t1) / 4) : L.wind;
    if (S.phase === 'coast') return Math.min(L.wind, 80 * Math.PI / 180);
    if (S.phase !== 'push') return L.path;
    // how long the engines still have to push: the stages below the last until they are empty, the last until the speed is there
    let m = mass(S), dv = Math.max(0, L.vc - L.vh), tgo = 0; const A = S.st[S.k].Tv / m;
    for (let i = S.k; i < S.n; i++) { const s = S.st[i], ve = s.ispv * G0, gain = ve * Math.log(m / (m - S.prop[i])); if (i === S.n - 1 || gain > dv) { const soft = Math.min(dv, Math.max(0, ve * Math.log(m * MOST / s.Tv))); tgo += m * ve / s.Tv * (1 - Math.exp(-soft / ve)) + (dv - soft) / MOST; break; } tgo += S.prop[i] * ve / s.Tv + 6; dv -= gain; m -= S.prop[i] + s.dry; }
    tgo = Math.max(5, tgo);
    const need = 6 * (GOAL - L.h) / tgo ** 2 - 4 * L.vr / tgo + MU / L.r ** 2 - L.vh ** 2 / L.r;
    // too low or sinking: first climb out of the air
    const low = L.h < 130000 ? clamp((130000 - L.h) / 60000, 0, 1) * clamp((500 - L.vr) / 400, 0, 1) * 0.95 : 0;
    return Math.PI / 2 - Math.asin(clamp(need / A, -0.3 + low, S.n > 1 ? 0.95 : 0.65));
  }

  const act = { // the buttons
    launch(S) { if (S.phase === 'pad' && !S.count) S.count = 1e-9; },
    drop(S) { if (next(S) !== 'drop') return; S.drops.push(Object.assign(body(S, 'booster', -1.2), { k: S.k })); S.k++; S.phase = 'coast'; S.sepT = S.t; },
    engine(S) { if (S.phase === 'push' && S.prop[S.k] > 0) S.on = !S.on; },
  };
  const next = (S) => (S.phase === 'pad' ? (S.count ? '' : 'launch') : S.phase !== 'up' && S.phase !== 'push' ? '' : S.prop[S.k] <= 0 ? (S.k < S.n - 1 ? 'drop' : '') : S.phase === 'push' ? 'engine' : '');
  const body = (S, kind, dv, side) => ({ kind, x: S.x, y: S.y, vx: S.vx + Math.sin(S.ang) * dv + (side || 0) * Math.cos(S.ang), vy: S.vy + Math.cos(S.ang) * dv - (side || 0) * Math.sin(S.ang), ang: S.ang, spin: kind === 'booster' ? 0.02 : 0.25 * Math.sign(side), t: 0, side: Math.sign(side || 0) });

  // one step, DT seconds long except in trial flights
  function step(S, DT = 1 / 60) {
    if (S.phase === 'end') return;
    if (S.phase === 'pad') { if (S.count) { S.count += DT; S.thr = clamp((S.count - 0.6) / 2, 0, 1); if (S.count >= 3) { if (S.st[0].T0 < LIFT * mass(S) * G0) { S.phase = 'end'; S.end = S.st[0].T0 <= mass(S) * G0 ? 'heavy' : 'slow'; S.log.push(['end', 0, 0, 0]); } else { S.phase = 'up'; S.on = true; } } } return; }
    const L = look(S), st = S.st[S.k], low = S.phase === 'up', m = mass(S);
    // steering: the pilot turns the wanted direction, the rocket follows at the speed its engines can turn it
    const rate = (low ? 2.5 : 4) * Math.PI / 180, c = clamp(S.cmd.turn, -1, 1);
    if (c) { S.hold = !low || S.tipped || S.t < 1 ? S.hold + c * rate * DT : clamp(S.hold + c * rate * DT, -0.35, 0.35); if (S.phase === 'up' && L.V > 40 && Math.abs(S.hold) > 0.03) S.tipped = true; }
    // Help is only in the controls: hands off, the first stage points into the wind and the second keeps its angle to the horizon.
    // Without help the nose stays where it points among the stars.
    if (!S.help) S.hold -= L.up - (S.up0 === undefined ? L.up : S.up0);
    else if (S.phase === 'up' && S.tipped && !c && Math.abs(wrap(S.hold - L.wind)) < 0.12 && S.t > S.t1 + 12) S.hold += wrap(L.wind - S.hold) * Math.min(1, DT * 1.5);
    S.up0 = L.up;
    // in thick air the wind on the rocket is stronger than its engines can hold: the further off the wind, the harder it pushes back
    let want = S.hold; if (L.q > 2000) { const lim = Math.min(0.6, 3000 / L.q * 1.0); want = L.wind + clamp(wrap(want - L.wind), -lim, lim); }
    const go = clamp(wrap(want - L.tilt) * 1.6, -rate, rate); S.turn += clamp(go - S.turn, -0.06 * DT * 3, 0.06 * DT * 3); S.ang += (S.turn - L.vh / L.r * -1) * DT;
    if (low && S.n === 1 && L.h > 50000) { S.phase = 'push'; S.sepT = S.t; } // with a single stage
    if (S.phase === 'coast' && S.t - S.sepT > 6) { S.phase = 'push'; S.on = true; }
    // thrust: the first stage gains as the air thins; it eases off where the air presses hardest and near empty, and never pushes more
    // than twice the weight at launch: a rocket with engines to spare leaves some of them at rest
    let T = 0, flow = 0; S.thr = 0;
    if (S.on && S.prop[S.k] > 0) {
      T = st.T0 ? st.Tv - (st.Tv - st.T0) * L.air.p / P0 : st.Tv; flow = st.T0 ? st.T0 / (st.isp0 * G0) : st.Tv / (st.ispv * G0);
      let th = low ? Math.min(1, 2 * G0 * S.m0 / T) : 1; if (!S.k && L.q > 30000) th = Math.min(th, 0.75); if (T * th / m > MOST) th = MOST * m / T; T *= th; flow *= th; S.thr = th;
    }
    const D = L.q * cd(L.V / L.air.c) * S.area, free = T === 0 && L.h > 140000;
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
    if (S.on && S.prop[S.k] <= 0) { S.on = false; S.emptyT = S.t; S.log.push([S.k === S.n - 1 ? 'dry' : 'empty', S.t, L.h, L.V]); }
    if (S.fair && !low && L.h > 110000) { S.fair = false; S.drops.push(body(S, 'fairing', 0.5, 3), body(S, 'fairing', 0.5, -3)); S.log.push(['fairing', S.t, L.h, L.V]); }
    judge(S);
  }
  // has something been reached, or lost?
  function judge(S) {
    const L = look(S);
    if (S.phase === 'push' && L.peri > SAFE && S.help && !S.byHand && S.on && (L.vh >= L.vc || L.peri > GOAL - 5000)) S.on = false; // with help the engine stops by itself
    if (S.phase === 'push' && !S.on && L.peri > SAFE && !S.seen) { S.seen = S.t; S.log.push(['orbit', S.t, L.h, L.V]); }
    if (L.h < 0 && S.t > 1) { S.phase = 'end'; S.on = false; S.end = 'ground'; } else if (S.phase !== 'up' && S.phase !== 'pad' && S.t - S.sepT > 5 && L.h < 70000 && L.vr < 0) { S.phase = 'end'; S.on = false; S.end = 'air'; }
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
  const coasting = (S) => (S.far ? S.far(S) : S.phase === 'push' && !S.on && look(S).peri > 140000);
  function leap(S, dt) { const u = Math.atan2(S.x, S.y), tilt = S.ang - u; kepler(S, dt); S.t += dt; S.drops.length = 0; S.ang = Math.atan2(S.x, S.y) + tilt; S.turn = 0; S.up0 = Math.atan2(S.x, S.y); }

  // Time in: dt real seconds at speed w. The steps are always DT long, so the flight is the same on every screen; left over is how far
  // the picture is between two steps. pilot(S) is asked before every step.
  function advance(S, dt, w, pilot) {
    if (w > 10 && coasting(S)) { leap(S, dt * w); S.acc0 = 0; S.old = null; return 0; }
    S.acc0 = (S.acc0 || 0) + dt * Math.min(w, 20);
    while (S.acc0 >= DT - 1e-9) { S.acc0 -= DT; S.old = { t: S.t, x: S.x, y: S.y, ang: S.ang, d: S.drops.map((d) => [d, d.x, d.y, d.ang]) }; if (pilot) pilot(S); (S.fly || step)(S); }
    return clamp(S.acc0 / DT, 0, 1);
  }
  // "Show me": flies with the same buttons and the same steering as a person
  function pilot(S) {
    const n = next(S); if (n === 'launch') act.launch(S); if (n === 'drop' && S.t - S.emptyT > 1.5) act.drop(S);
    if (S.phase === 'push' && S.on && look(S).peri > GOAL - 5000) act.engine(S);
    const e = wrap(mark(S) - S.hold); S.cmd.turn = S.phase === 'coast' && S.t - S.sepT < 1.5 ? 0 : clamp(e / 0.02, -1, 1);
    if (Math.abs(e) < 0.002) S.cmd.turn = 0;
  }
  // "Show me" for the change of orbit: push forwards until the far side is high enough, wait until up there, and push again
  function hop(S, goal) {
    const L = look(S), e = wrap(L.path - S.hold); S.cmd.turn = Math.abs(e) < 0.002 ? 0 : clamp(e / 0.02, -1, 1);
    const want = L.apo < goal - 300 || (L.vr < 4 && L.h > goal - 5000 && L.peri < goal - 1500); if (want !== S.on && Math.abs(e) < 0.02) act.engine(S);
  }
  // seconds until the highest point of the orbit
  function toTop(S) { const L = look(S), a = L.sma, w = Math.sqrt(MU / a ** 3), E = Math.atan2((S.x * S.vx + S.y * S.vy) / Math.sqrt(MU * a), 1 - L.r / a), M = E - L.ecc * Math.sin(E); return (((Math.PI - M) / w) % (2 * Math.PI / w) + 2 * Math.PI / w) % (2 * Math.PI / w); }
  // How far should this rocket tip over? A strong one leaves the thick air sooner and must tip further. Found by trial flights with
  // coarse steps, as real flights are planned on a computer beforehand; the angle that leaves the most fuel wins. Ours is known: 7 degrees.
  const tuned = new WeakMap();
  // speed left over at the end of a trial flight, m/s; below 0: the speed that is missing
  function trial(R, tip) {
    const S = start(R, tip); while (S.phase !== 'end' && !S.seen && S.t < 1500 && !(S.k === S.n - 1 && S.prop[S.k] <= 0)) { pilot(S); step(S, 0.1); }
    const L = look(S), m = mass(S); return S.seen ? S.st[S.k].ispv * G0 * Math.log(m / (m - S.prop[S.k])) : S.phase === 'end' ? L.vh - 2e4 : Math.min(-5, L.vh - L.vc - Math.abs(L.vr) / 2);
  }
  function plan(R) { // { tip, spare }: tries a likely angle first, then goes on in the direction that gets better
    if (tuned.has(R)) return tuned.get(R); const p = push(R), out = { tip: 7 * RAD, spare: -Infinity };
    if (p >= LIFT) {
      const tried = {}, go = (i) => tried[i] === undefined ? (tried[i] = trial(R, first * 1.3 ** i * RAD)) : tried[i], first = clamp(7 + 26 * (Math.min(p, 2) - 1.45), 2.5, 21); let at = 0, w = go(1) > go(-1) ? 1 : -1;
      while (Math.abs(at) < 7 && go(at + w) > go(at)) at += w; for (const d of [-0.4, 0.4]) if (go(at + d) > go(at)) { at += d; break; } out.tip = first * 1.3 ** at * RAD; out.spare = go(at);
    }
    tuned.set(R, out); return out;
  }
  const tune = (R) => (R === OURS ? 7 * RAD : plan(R).tip);
  // For the Rocket builder: does this design reach orbit? Found by flying it, so the game can never say something else.
  function verdict(o) {
    const R = PHYS.build(o), by = PHYS.speed(R), sum = by.reduce((a, b) => a + b, 0), p = push(R), spare = plan(R).spare;
    return { R, by, sum, push: p, spare, need: p < LIFT ? PHYS.NEED : sum - spare, say: p <= 1 ? 'heavy' : p < LIFT ? 'slow' : spare > 0 ? 'orbit' : 'short' };
  }
  // about the most payload, in tonnes, with which the same rocket still reaches orbit (0 if none): a few flights, each closer
  function most(o) {
    const at = (pay) => { const R = PHYS.build(Object.assign({}, o, { pay })); return { R, sum: PHYS.speed(R).reduce((a, b) => a + b, 0), p: push(R) }; };
    let need = PHYS.NEED, pay = 0; for (let n = 0; n < 3; n++) { let a = 0.01, b = 400; for (let i = 0; i < 30; i++) { const c = (a + b) / 2, q = at(c); if (q.p >= LIFT && q.sum >= need) a = c; else b = c; } pay = a; const q = at(a); if (q.p < LIFT) return 0; need = Math.min(2e4, q.sum - plan(q.R).spare); }
    for (let n = 0; n < 5 && pay >= 0.1 && plan(at(pay).R).spare <= 0; n++) pay *= 0.96; // never promise more than a trial flight can carry
    return pay < 0.1 || plan(at(pay).R).spare <= 0 ? 0 : pay;
  }
  return { DT, GOAL, SAFE, SAT, OM, OMP, LAT, air, start, mass, look, mark, act, next, step, kepler, coasting, advance, pilot, hop, toTop, ring, size, tune, verdict, most, LIFT, MOST, wrap, clamp };
})(PHYS);
