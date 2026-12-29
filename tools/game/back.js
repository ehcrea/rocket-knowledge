// The way back: a capsule from orbit (home) and the first stage landing on a ship (land); and the way to a space station (dock). Physics and pilots, nothing that draws.
// Same state, axes and units as ascent.js; both fall with their base first, so the nose points against the way they fly.
const BACK = ((PHYS, A) => {
  const { G0, MU, RE, P0 } = PHYS, { clamp, wrap, look, OMP } = A, RAD = Math.PI / 180, POLE = 1.74e-4;
  const heat = (L, r) => POLE * Math.sqrt(L.air.rho / r) * L.V ** 3;                       // W per m2 at the middle of the base (Sutton and Graves), r: how round it is, m
  const temp = (q) => Math.max(20, (q / (0.85 * 5.67e-8)) ** 0.25 - 273);                   // how hot a surface gets that glows away all this heat, degrees
  const back = (L) => wrap((L.h < 140000 ? L.wind : L.path) + Math.PI);                     // against the way it flies
  const base = (R, x) => Object.assign({ R, n: R.st.length, st: R.st, m0: 0, tip: 0, t1: 0, emptyT: 0, t: 0, count: 3, x: 0, y: RE, vx: 0, vy: 0, ang: 0, turn: 0, hold: 0, k: 0, prop: R.st.map((s) => s.prop), on: false, fair: false, sepT: -99, help: true, tipped: true, seen: 0, end: '',
    drops: [], thr: 0, acc: 0, loss: { g: 0, d: 0, s: 0 }, qmax: 0, gmax: 0, hot: 0, hotmax: 0, brake: 0, log: [], cmd: { turn: 0 }, fly: step, phase: 'push', legs: 0, open: 0 }, x);
  // one midpoint step under gravity, air and thrust; N: the push of the air sideways, turned clockwise from the nose
  function go(S, L, T, m, D, N, DT) {
    const f = (x, y, vx, vy) => { const r = Math.hypot(x, y), rx = vx - OMP * y, ry = vy + OMP * x, V = Math.hypot(rx, ry) || 1, g = MU / r ** 3, ax = rx / V, ay = ry / V; return [T / m * Math.sin(S.ang) - g * x - D / m * ax - N / m * ay, T / m * Math.cos(S.ang) - g * y - D / m * ay + N / m * ax]; };
    const a = f(S.x, S.y, S.vx, S.vy), h = DT / 2, b = f(S.x + S.vx * h, S.y + S.vy * h, S.vx + a[0] * h, S.vy + a[1] * h);
    S.x += (S.vx + a[0] * h) * DT; S.y += (S.vy + a[1] * h) * DT; S.vx += b[0] * DT; S.vy += b[1] * DT; S.t += DT;
    for (const d of S.drops) { const r = Math.hypot(d.x, d.y), g = MU / r ** 3; d.vx -= g * d.x * DT; d.vy -= g * d.y * DT; d.x += d.vx * DT; d.y += d.vy * DT; d.ang += d.spin * DT; d.t += DT; } if (S.drops.length && S.drops[0].t > 90) S.drops.shift();
  }
  function steer(S, L, DT, rate, lim) { // as in ascent.js: the hand turns the wanted direction, and the air holds the base in front
    const c = clamp(S.cmd.turn, -1, 1); if (c) S.hold = wrap(S.hold + c * rate * DT); const b = back(L); if (lim < 3) S.hold = b + clamp(wrap(S.hold - b), -lim, lim);
    if (!S.help && !c && S.up0 !== undefined && L.h > 100000) S.hold -= L.up - S.up0; S.up0 = L.up;
    const w = clamp(wrap(S.hold - L.tilt) * 1.6, -rate, rate); S.turn += clamp(w - S.turn, -0.5 * DT, 0.5 * DT); S.ang += (S.turn + L.vh / L.r) * DT;
  }
  const end = (S, L, why) => { S.phase = 'end'; S.on = false; S.thr = 0; S.end = why; S.log.push(['end', S.t, L.h, L.V]); };

  // ---------------- home: our own capsule for four people, and behind it the service module with the engine
  const CAP = { m: 5600, d: 3.8, cd: 1.3, ld: 0.3, round: 4.5, low: -33, chute: 1400, burn: 90000 }; // cd, ld: like Apollo's; low: the height at which its base meets the water
  const HOME = { payload: CAP.m, fairing: 0, st: [{ dry: 1600, prop: 800, Tv: 8000, ispv: 310 }, { dry: 0, prop: 0, Tv: 1, ispv: 1 }] };
  const FROM = 5.15, WHEN = 48600; // where and when it starts: who brakes at once comes down in the Pacific, by day
  function home(a = FROM, t = WHEN) { const r = RE + 400000, v = Math.sqrt(MU / r); return base(HOME, { kind: 'home', m0: 8000, t, t0: t, x: r * Math.sin(a), y: r * Math.cos(a), vx: v * Math.cos(a), vy: -v * Math.sin(a), ang: a + Math.PI / 2, hold: Math.PI / 2, seen: 1e-9, far: (S) => !S.on && look(S).h > 135000 }); }
  function homeStep(S, L, DT) {
    const on = S.on && !S.k && S.prop[0] > 0, m = CAP.m + (S.k ? 0 : HOME.st[0].dry + S.prop[0]), T = on ? 8000 : 0, A0 = Math.PI / 4 * CAP.d ** 2;
    if (S.open) S.wide = Math.min((S.wide || 1) + (L.h > 3000 ? 20 : 250) * DT, L.h > 3000 ? 90 : CAP.chute, 3 * CAP.m * G0 / Math.max(1, L.q)); // small parachutes first, the large ones 3 km up, and each opens in steps, so that the jerk stays gentle
    const D = L.q * (A0 * CAP.cd + (S.wide || 0)); let up = 0;
    if (S.k && !S.wide) { up = CAP.ld * (L.vr > -40 && L.h > 50000 ? -0.2 : 1); } // it leans a little and so glides: that makes the way down longer and the braking gentler
    steer(S, L, DT, 10 * RAD, L.q > 40 ? clamp(400 / L.q, 0.04, 3) : 4); go(S, L, T, m, D, D * up, DT);
    S.thr = on ? 1 : 0; S.acc = T / m; S.brake = Math.hypot(D, D * up) / m / G0; S.gmax = Math.max(S.gmax, S.brake); S.hot = heat(L, CAP.round); S.hotmax = Math.max(S.hotmax, S.hot);
    if (on) S.prop[0] = Math.max(0, S.prop[0] - 8000 / (310 * G0) * DT); if (S.on && !S.prop[0]) S.on = false;
    const Z = look(S); if (!S.k && Z.h < CAP.burn) end(S, Z, 'module'); else if (S.torn) end(S, Z, 'torn'); else if (Z.h < CAP.low) end(S, Z, Z.V > 12 ? 'splash' : 'home');
  }

  // ---------------- land: our own first stage. It let the second stage go early and kept some fuel for the way back.
  const ST = PHYS.ROCKET.s1, ONE = { T0: ST.T0 / ST.n, Tv: ST.Tv / ST.n, flow: ST.T0 / (ST.isp0 * G0) / ST.n }, KEEP = 32000, LAND = { least: 0.4, cd: 1.0, cn: 3, lean: 9 * RAD, soft: 6, miss: 40, round: 2.2 };
  const DOWN = { payload: 0, fairing: 0, st: [{ dry: ST.dry, prop: KEEP, T0: ST.T0, Tv: ST.Tv, ispv: ST.ispv, isp0: ST.isp0 }] };
  let first = null; // the moment the exercise begins: on the way down, 75 km up
  function early() { if (first) return first; const S = A.start(); while (S.prop[0] > KEEP) { A.pilot(S); A.step(S); } const cut = look(S), q = { x: S.x, y: S.y, vx: S.vx, vy: S.vy, t: S.t }; let L; do { A.kepler(q, 0.05); q.t += 0.05; L = look(Object.assign({ ang: 0 }, q)); } while (L.h > 75000 || L.vr > 0); return (first = { q, cut, stage: S }); }
  function land() { const { q } = early(), S = base(DOWN, Object.assign({ kind: 'land', m0: ST.dry + KEEP, site: 0, far: () => false }, q)); S.t0 = q.t; S.hold = back(look(S)); S.ang = S.hold + Math.atan2(S.x, S.y); if (land.site === undefined) { const Z = base(DOWN, Object.assign({}, S, { prop: [KEEP], drops: [], log: [], cmd: { turn: 0 }, free: true })); while (Z.phase !== 'end' && Z.t < 900) { pilot(Z); step(Z); } land.site = place(Z); } S.site = land.site; return S; }
  const place = (S) => Math.atan2(S.x, S.y) - OMP * S.t;       // where it is on the turning Earth, as an angle from the launch pad
  // where would it come down from here with its engines off? Coarse steps; asked now and then
  function ahead(S, way) { const q = { x: S.x, y: S.y, vx: S.vx, vy: S.vy, t: S.t, ang: S.ang, drops: [] }, m = ST.dry + S.prop[0]; for (let i = 0; i < 4000; i++) { const L = look(q); if (way && i % 10 === 0) way.push([place(q), L.h]); if (L.h < 0) break; go(q, L, 0, m, L.q * LAND.cd * drag(L) * A1, 0, L.h > 3000 ? 0.4 : 0.1); } return place(q); }
  const A1 = Math.PI / 4 * PHYS.ROCKET.d ** 2, drag = (L) => { const M = L.V / L.air.c; return M < 0.8 ? 0.9 : M < 1.3 ? 0.9 + (M - 0.8) : 1.4; };
  const full = (S, L) => ONE.Tv - (ONE.Tv - ONE.T0) * L.air.p / P0, high = (L) => L.h > 20000; // high up three engines brake, for the landing one
  function landStep(S, L, DT) {
    const m = ST.dry + S.prop[0], n = high(L) ? 3 : 1, on = S.on && S.prop[0] > 0, D = L.q * LAND.cd * drag(L) * A1 * (on ? 0.4 : 1), h = Math.max(0.1, L.h); let th = 0;
    if (on) { th = Math.min(1, A.MOST * m / (full(S, L) * n)); if (n === 1) th = clamp((m * (Math.max(0, L.vr * L.vr - 2) / 2 / h + G0) - D * Math.max(0, -L.vr) / Math.max(1, L.V)) / full(S, L), LAND.least, 1); }
    if (S.help && !S.cmd.turn) S.hold = back(L) + (S.free && L.h > 6000 ? 0 : lean(S, L, on, th, m)); // with help the fins steer by themselves
    steer(S, L, DT, 6 * RAD, on && n === 1 ? 4 : L.q > 300 || on ? LAND.lean : 4); if (on && n === 1) S.hold = clamp(S.hold, -0.35, 0.35); const T = on ? full(S, L) * n * th : 0, al = clamp(wrap(L.tilt - back(L)), -0.3, 0.3);
    go(S, L, T, m, D, L.V > 15 && !on ? -L.q * A1 * LAND.cn * al : 0, DT); if (on) { S.prop[0] = Math.max(0, S.prop[0] - ONE.flow * n * th * DT); S.used = S.used || {}; S.used[n] = (S.used[n] || 0) + DT; } if (S.on && !S.prop[0]) S.on = false;
    S.thr = th; S.eng = n; S.acc = T / m; S.brake = D / m / G0; S.gmax = Math.max(S.gmax, (T + D) / m / G0); S.hot = heat(L, LAND.round); S.hotmax = Math.max(S.hotmax, S.hot); S.qmax = Math.max(S.qmax, L.q); S.legs = clamp(S.legs + (L.h < 400 ? DT / 1.6 : 0), 0, 1);
    const Z = look(S), off = (place(S) - S.site) * RE; S.off = off; if (S.hotmax > HOT) end(S, Z, 'hot'); else if (Z.h <= 0) { S.miss = off; S.hit = Z.V; end(S, Z, Z.V > LAND.soft ? 'crash' : !S.free && Math.abs(off) > LAND.miss ? 'beside' : 'landed'); } else if (n === 1 && Z.h > 15 && Z.vr > 0.5) end(S, Z, 'early');
  }
  const HOT = 90000;             // our own limit: with a good first burn it stays below half of this
  // how far to lean from straight against the wind, so that it comes down on the ship
  function lean(S, L, on, th, m) {
    if (on && !high(L)) { const T = Math.max(1.5, 2 * L.h / Math.max(1, -L.vr)), dx = (place(S) - S.site) * RE, vx = L.vh - OMP * L.r, most = clamp(L.h / 350, 0.06, 0.32), can = most * full(S, L) * th / m, near = 6 * Math.abs(dx) / T ** 2 < can * 2 || L.h > 900, a = near ? -6 * dx / T ** 2 - 4 * vx / T : -3 * vx / T; return wrap(clamp(a / Math.max(4, full(S, L) * th / m), -most, most) - back(L)); } // too far off in the last seconds: then at least straight down
    if (on || L.h > 45000) return 0; if (!(S.ask > S.t)) { S.ask = S.t + 0.5; S.err = (ahead(S) - S.site) * RE; } return clamp(S.err / (L.h * 0.12 + 60), -1, 1) * LAND.lean;
  }
  // the height at which the landing engine should start: a bit before full thrust would only just be enough
  // how far a good hand would lean now, for the green mark: from straight against the wind, or from straight up while the landing engine runs
  const wish = (S, L) => { const on = S.on && S.prop[0] > 0, a = lean(S, L, on, Math.max(LAND.least, S.thr), ST.dry + S.prop[0]); return on && !high(L) ? wrap(a + back(L)) : a; };
  // If the landing engine ran from now on at this part of its thrust: the height where the fall ends, or minus the speed left at the deck.
  function stops(S, th) { let L = look(S), h = L.h, v = -L.vr, m = ST.dry + S.prop[0], p = S.prop[0]; for (let i = 0; i < 900; i++) { if (v <= 0) return h; if (h <= 0) return -v; const a = A.air(h), l = { h, V: v, air: a }, T = p > 0 ? full(S, l) * th : 0; v += (G0 - T / m - 0.5 * a.rho * v * v * LAND.cd * drag(l) * A1 * 0.4 / m) * 0.1; h -= v * 0.1; const f = p > 0 ? ONE.flow * th * 0.1 : 0; p -= f; m -= f; } return h; }

  // ---------------- dock: the same capsule flies to a space station. The station goes round in an exact circle, so its place follows from the time alone.
  // First 'meet': catch up on a lower orbit and rise with two pushes. Then 'near', the last 150 m: the motion as seen from the station,
  // x along its way and y up, in metres from the port (Clohessy and Wiltshire). Who pushes forwards also rises, who climbs also falls back.
  const DOCK = { h: 400000, low: 380000, lead: 125000, from: -150, below: -7, push: 0.15, side: 0.08, soft: 0.3, wide: 0.5, reach: 6000, face: 1.7, cone: 0.12, site: 110 * RAD };
  const TR = RE + DOCK.h, TN = Math.sqrt(MU / TR ** 3), HALF = Math.PI * Math.sqrt(((TR + RE + DOCK.low) / 2) ** 3 / MU), LEAD = (Math.PI - TN * HALF) * TR; // LEAD: so far ahead must the station be when the first push begins
  const berth = (S, t) => S.at0 + TN * ((t === undefined ? S.t : t) - S.t0);                    // the station's angle round the Earth
  const gap = (S, L) => wrap(berth(S) - (L ? L.up : Math.atan2(S.x, S.y))) * TR;                // how far ahead the station is, m
  const pace = (d) => clamp(d / 20, 0.2, 2);                                                   // how fast to come closer at this distance, m/s
  function dock(a = 5.9, t = 30000) { const r = RE + DOCK.low, v = Math.sqrt(MU / r); return base(HOME, { kind: 'dock', part: 'meet', m0: 8000, t, t0: t, at0: a + DOCK.lead / TR, x: r * Math.sin(a), y: r * Math.cos(a), vx: v * Math.cos(a), vy: -v * Math.sin(a), ang: a + Math.PI / 2, hold: Math.PI / 2, seen: 1e-9, pushes: 0, far: (S) => S.part === 'meet' && !S.on }); }
  // the last 150 m; the computer has brought the capsule there with small pushes, which takes most of another orbit's half
  function close(S) { let j = wrap(S.a0 + DOCK.site - berth(S)); while (j < 0.4) j += 2 * Math.PI; S.took = S.t - S.t0; S.t += j / TN; S.part = 'near'; S.on = false; S.thr = 0; S.rel = { x: DOCK.from, y: DOCK.below, vx: 0, vy: 0 }; S.near0 = S.t; S.drops = []; S.old = null; S.turn = 0; S.jump = true; ride(S); }
  function ride(S) { const b = berth(S), q = S.rel, r = TR + q.y, a = b + q.x / TR, v = Math.sqrt(MU / TR); S.x = r * Math.sin(a); S.y = r * Math.cos(a); S.vx = (v + q.vx) * Math.cos(a) + q.vy * Math.sin(a); S.vy = -(v + q.vx) * Math.sin(a) + q.vy * Math.cos(a); S.ang = b + Math.PI / 2; S.hold = Math.PI / 2; }
  // where the capsule would drift from here without thrusters, for the map: exact, s seconds on
  function drift(q, s) { const n = TN, c = Math.cos(n * s), i = Math.sin(n * s); return { x: q.x + (4 * i / n - 3 * s) * q.vx + 6 * (i - n * s) * q.y - 2 / n * (1 - c) * q.vy, y: (4 - 3 * c) * q.y + i / n * q.vy + 2 / n * (1 - c) * q.vx }; }
  function nearStep(S, DT) {
    const q = S.rel, c = S.cmd, f = clamp(c.turn, -1, 1), l = clamp(c.lift || 0, -1, 1), fuel = S.prop[0] > 0 ? 1 : 0; let ax = f * DOCK.push * fuel, ay = l * DOCK.side * fuel;
    const ox = -2 * TN * q.vy, oy = 3 * TN * TN * q.y + 2 * TN * q.vx; // what the orbit does by itself
    if (S.help && fuel) { ay = -oy + (l ? (Math.abs(q.vy) < 0.6 || q.vy * l < 0 ? l * DOCK.side : 0) : clamp(-q.vy / 0.8, -DOCK.side, DOCK.side)); if (!f) ax = -ox; } // with help the computer holds the line, and stops the drift up or down
    q.vx += (ax + ox) * DT; q.vy += (ay + oy) * DT; q.x += q.vx * DT; q.y += q.vy * DT; S.t += DT; S.fire = [f * fuel, l * fuel]; S.thr = 0; S.acc = Math.hypot(ax, ay);
    S.prop[0] = Math.max(0, S.prop[0] - 8000 * (Math.abs(f) * DOCK.push + Math.abs(l) * DOCK.side) / (290 * G0) * DT); ride(S);
    if (q.x >= 0) { S.hit = q.vx; S.miss = q.y; S.slip = q.vy; end(S, look(S), Math.abs(q.y) > DOCK.wide ? 'off' : q.vx > DOCK.soft || Math.abs(q.vy) > 0.2 ? 'hard' : 'docked'); } else if (Math.hypot(q.x, q.y) > 400) end(S, look(S), 'away');
  }
  function dockStep(S, L, DT) {
    if (S.a0 === undefined) S.a0 = S.at0; if (S.part === 'near') return nearStep(S, DT);
    const on = S.on && S.prop[0] > 0, m = CAP.m + 1600 + S.prop[0], T = on ? 8000 : 0, was = S.on; S.hold = Math.PI / 2; S.turn = 0; S.ang = L.up + S.hold; // the computer keeps the nose the way it flies
    if (on) { go(S, L, T, m, 0, 0, DT); S.prop[0] = Math.max(0, S.prop[0] - 8000 / (310 * G0) * DT); } else { A.kepler(S, DT); S.t += DT; }
    S.thr = on ? 1 : 0; S.acc = T / m; const Z = look(S); if (!S.prop[0]) S.on = false;
    if (S.on && (S.help || S.auto) && (S.pushes < 2 ? Z.apo >= DOCK.h : Z.vh >= Z.vc)) S.on = false; // with help the computer stops the engine at the right moment
    if (was && !S.on) S.cut = S.t; const g = gap(S, Z), v = Math.hypot(Z.vh - Math.sqrt(MU / TR), Z.vr); S.g = g;
    if (S.pushes && !S.on && S.t - S.cut > 1.5 && Math.abs(g) < DOCK.reach && Math.abs(Z.h - DOCK.h) < 3000 && v < 4) close(S);
    else if (Z.peri < 100000) end(S, Z, 'low'); else if (!S.on && S.pushes && S.t - S.cut > HALF * (S.pushes > 1 ? 0.06 : 1.03)) end(S, Z, Math.abs(g) > DOCK.reach ? 'wide' : 'past'); else if (!S.pushes && wait(S, Z) < -60) end(S, Z, 'under'); // a push up to a minute late still works
  }
  // seconds until the first push should begin, and until the capsule is at the station's height
  const wait = (S, L) => (gap(S, L) - LEAD) / ((Math.sqrt(MU / L.r ** 3) - TN) * TR);
  // is this the moment to press the button?
  const due = (S, L) => (S.on ? (S.pushes < 2 ? L.apo >= DOCK.h - 300 : L.vh >= L.vc) : S.pushes ? S.pushes < 2 && L.vr < 0.6 && L.h > DOCK.h - 3000 : wait(S, L) < 6);
  // for the map: where the capsule would come out if it pushed now, or where it is rising to; [km from the station, km high]
  function guess(S) {
    const q = { x: S.x, y: S.y, vx: S.vx, vy: S.vy }, out = []; let T = HALF; if (!S.pushes) { const v = Math.hypot(q.vx, q.vy), k = 1 + 5.68 / v; q.vx *= k; q.vy *= k; } else { const L = look(S); if (S.pushes > 1 || L.vr < 0.5) return out; T = A.toTop(S); }
    for (let i = 0; i <= 40; i++) { if (i) A.kepler(q, T / 40); out.push([wrap(Math.atan2(q.x, q.y) - berth(S, S.t + T * i / 40)) * TR / 1000, (Math.hypot(q.x, q.y) - RE) / 1000]); } return out;
  }
  function dockPilot(S) {
    const L = look(S); S.auto = true; if (S.part === 'meet') { S.cmd.turn = 0; if (!S.on && (S.pushes ? due(S, L) : wait(S, L) < 3)) act.engine(S); return; }
    const q = S.rel, v = q.x > -12 && Math.abs(q.y) > 0.3 ? 0 : pace(-q.x) * 0.94, e = v - q.vx, u = clamp(-q.y / 7, -0.5, 0.5) - q.vy; S.cmd.turn = Math.abs(e) < 0.02 ? 0 : clamp(e / 0.08, -1, 1); S.cmd.lift = Math.abs(q.y) < 0.12 && Math.abs(q.vy) < 0.05 ? 0 : clamp(u / 0.05, -1, 1);
  }

  const step = (S, DT = A.DT) => { if (S.phase !== 'end') (S.kind === 'home' ? homeStep : S.kind === 'dock' ? dockStep : landStep)(S, look(S), DT); };
  // the buttons
  const next = (S) => { if (S.phase === 'end') return ''; const L = look(S); if (S.kind === 'dock') return S.part === 'meet' && S.prop[0] > 0 ? 'engine' : ''; if (S.kind === 'land') return S.prop[0] > 0 && L.h < 72000 ? 'engine' : ''; if (S.k) return !S.open && L.h < 20000 ? 'chute' : ''; return !S.on && L.peri < 90000 ? 'drop' : S.prop[0] > 0 ? 'engine' : 'drop'; };
  const act = { engine(S) { if (S.prop[S.k] <= 0) return; S.on = !S.on; if (S.kind === 'dock') { if (S.on) S.pushes++; else S.cut = S.t; } }, drop(S) { S.drops.push({ kind: 'booster', k: 0, x: S.x, y: S.y, vx: S.vx - Math.sin(S.ang) * 1.5, vy: S.vy - Math.cos(S.ang) * 1.5, ang: S.ang, spin: 0.05, t: 0, side: 0 }); S.k = 1; S.on = false; S.sepT = S.t; }, chute(S) { if (look(S).V > 300) S.torn = true; else S.open = S.t; } };
  const mark = (S, L) => { L = L || look(S); return S.kind === 'dock' ? L.path : S.kind === 'home' ? back(L) : S.phase === 'end' ? 0 : wrap(wish(S, L) + (S.on && !high(L) ? 0 : back(L))); };
  const DIP = 50000; // braking from 400 km: aim for a lowest point 50 km up
  function pilot(S) {
    if (S.kind === 'dock') return dockPilot(S); const L = look(S), n = next(S);
    if (S.kind === 'home') { const e = wrap(back(L) - S.hold); S.cmd.turn = Math.abs(e) < 0.004 ? 0 : clamp(e / 0.05, -1, 1); if (!S.k) { if (n === 'engine' && S.on !== (L.peri > DIP && Math.abs(e) < 0.05)) act.engine(S); if (n === 'drop' && !S.on && (S.rest = (S.rest || 0) + A.DT) > 4) act.drop(S); } else if (n === 'chute' && L.h < 8000 && L.V < 250) act.chute(S); return; }
    S.cmd.turn = 0; const want = high(L) ? L.h < 65000 && !S.did : S.on || (L.h < 6000 && stops(S, 0.7) < 20); if (high(L) && S.on && L.V < SLOW) S.did = true; if (n && S.on !== !!(want && !(high(L) && S.did))) act.engine(S);
  }
  const SLOW = 1050;
  return { dock, DOCK, TR, TN, HALF, LEAD, berth, gap, pace, drift, wait, due, guess, close, home, land, step, next, act, mark, pilot, ahead, place, stops, wish, early, heat, back, CAP, LAND, KEEP, DIP, high, HOT, temp };
})(PHYS, ASCENT);
