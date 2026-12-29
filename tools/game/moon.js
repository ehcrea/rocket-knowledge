// Down to the Moon (moon): the Apollo lander brakes out of its orbit, and then a person chooses the place. Physics and pilot, nothing that draws.
// The same state as in ascent.js, but its middle is the Moon's: S.world holds the Moon's gravity and size, and that there is no air.
// Three parts: 'orbit' until the engine starts, 'brake' (the computer flies, as it did for Apollo), and 'hand', the last 160 m.
const MOON = ((PHYS, A) => {
  const { G0 } = PHYS, { clamp, wrap, look } = A, RAD = Math.PI / 180, MU = 4.9028e12, RM = 1737400, VOID = { p: 0, rho: 0, c: 1e9 };
  const WORLD = { MU, RE: RM, OMP: 0, air: () => VOID }, g = MU / RM ** 2;
  const LEM = { m0: 15103, st: [{ dry: 6855, prop: 8248, Tv: 45000, ispv: 311 }], payload: 0, fairing: 0 }, LEAST = 0.1; // Apollo 11; the engine can go down to a tenth
  // GATE: where the person takes over. HOLD: so long the braking takes, s. LEAD: so long before the right moment the exercise begins. LATE: so late a start still works
  const GATE = { h: 160, vh: 12, vr: -4 }, HOLD = 600, LEAD = 14, LATE = 25, FROM = 15240, LEAN = 20 * RAD, SOFT = { down: 3, side: 1.2, lean: 10 * RAD };
  const V0 = Math.sqrt(MU * (2 / (RM + FROM) - 1 / (RM + (FROM + 110000) / 2))), RUN = (V0 + GATE.vh) / 2 * HOLD;  // speed at the low end of its orbit; the way it needs to brake, m
  const along = (S) => Math.atan2(S.x, S.y) * RM;                                          // metres along the ground from the gate, eastwards
  // The ground near the landing place, metres from the gate: craters [along, across, radius, depth] and fields of boulders [from, to]
  const PITS = [[150, 0, 78, 15], [480, 6, 34, 7], [300, -105, 40, 8], [610, 95, 46, 9], [60, 120, 30, 6], [820, -90, 60, 11], [395, 140, 26, 5], [-120, -80, 45, 9], [980, 40, 30, 6], [690, -40, 24, 5]], ROCKS = [[228, 330], [650, 716]];
  const ground = (x, z = 0) => { let h = 0; for (const [a, b, r, d] of PITS) { const q = Math.hypot(x - a, z - b) / r; if (q < 1) h += d * (1.2 * q * q - 1) + 0; else if (q < 2) h += d * 0.2 * (2 - q) ** 2; } return h; };
  const slope = (x, z = 0) => Math.atan((ground(x + 4, z) - ground(x - 4, z)) / 8);
  const flat = (x) => Math.max(...[-5, 0, 5].map((d) => Math.abs(slope(x + d)))) < 5 * RAD && !ROCKS.some(([a, b]) => x > a - 5 && x < b + 5);
  const FREE = (() => { const out = []; let a = null; for (let x = -200; x <= 1600; x += 2) { const c = flat(x); if (c && a === null) a = x; if ((!c || x === 1600) && a !== null) { if (x - a > 20) out.push([a, x]); a = null; } } return out; })(); // the stretches where it can stand
  const clear = (x) => FREE.some(([a, b]) => x >= a && x <= b);
  const GOAL = 392;                                                                         // where "Show me" lands

  function start() {
    const a = -(RUN + V0 * LEAD * RM / (RM + FROM)) / RM, r = RM + FROM;
    return { world: WORLD, kind: 'moon', part: 'orbit', R: LEM, n: 1, st: LEM.st, m0: LEM.m0, tip: 0, t1: 0, emptyT: 0, t: 0, t0: 0, count: 3, phase: 'push', x: r * Math.sin(a), y: r * Math.cos(a), vx: V0 * Math.cos(a), vy: -V0 * Math.sin(a), ang: a - 88 * RAD, turn: 0, hold: 0, k: 0, prop: [LEM.st[0].prop], on: false, fair: false, sepT: -99,
      help: true, tipped: true, seen: 0, end: '', drops: [], thr: 0, acc: 0, loss: { g: 0, d: 0, s: 0 }, qmax: 0, gmax: 0, hot: 0, log: [], cmd: { turn: 0, lift: 0 }, fly: step, far: () => false, left: 0, want: -GATE.vr, level: 0, feet: FROM };
  }
  const mass = (S) => LEM.st[0].dry + S.prop[0], wait = (S) => (-along(S) - RUN) / (V0 * RM / (RM + FROM)); // seconds until the engine should start
  const next = (S) => (S.phase !== 'end' && S.part === 'orbit' ? 'engine' : ''), act = { engine(S) { if (next(S) !== 'engine') return; S.part = 'brake'; S.on = true; S.lit = S.t; S.left = 2 * -along(S) / (look(S).vh + GATE.vh); } };
  const end = (S, L, why) => { S.phase = 'end'; S.on = false; S.thr = 0; S.end = why; S.log.push(['end', S.t, L.h, L.V]); };
  // With help the computer keeps the sink rate asked for, and near the ground it lets nobody sink faster than this
  const most = (h) => Math.max(0.9, 0.6 + h / 13), sink = (S, h) => Math.min(S.want, most(h));

  function step(S, DT = A.DT) {
    if (S.phase === 'end') return; const L = look(S), m = mass(S), max = LEM.st[0].Tv, fuel = S.prop[0] > 0, down = MU / L.r ** 2 - L.vh ** 2 / L.r; let T = 0;
    if (S.part === 'brake') { // the way to the gate as a smooth curve: the push needed now, so that place and speed are right when the time is up
      const q = Math.max(2.5, S.left), ah = 6 * -along(S) / q ** 2 - (4 * L.vh + 2 * GATE.vh) / q, av = 6 * (GATE.h - L.h) / q ** 2 - (4 * L.vr + 2 * GATE.vr) / q + down, e = wrap(Math.atan2(ah, av) - L.tilt);
      S.turn += clamp(clamp(e * 1.2, -0.12, 0.12) - S.turn, -0.12 * DT, 0.12 * DT); S.ang += (S.turn + L.vh / L.r) * DT; T = fuel ? clamp(m * Math.hypot(ah, av), LEAST * max, max) : 0; S.left -= DT;
    } else if (S.part === 'hand') {
      const c = clamp(S.cmd.turn, -1, 1), l = clamp(S.cmd.lift || 0, -1, 1);
      if (S.help) { S.want = clamp(S.want - l * 2.2 * DT, -2, 8); if (l > 0) S.want = Math.min(S.want, most(S.feet)); S.hold = c ? c * LEAN : Math.abs(L.vh) < 0.8 ? clamp(-L.vh * 0.12, -0.09, 0.09) : 0; const vr = -sink(S, S.feet); T = m * (down + clamp((vr - L.vr) * 0.9, -1.2, 2.2)) / Math.max(0.8, Math.cos(L.tilt)); S.level = clamp(T / max, 0, 1); }
      else { S.hold = clamp(S.hold + c * 14 * RAD * DT, -0.7, 0.7); S.level = clamp(S.level + l * 0.22 * DT, LEAST, 1); T = S.level * max; }
      const e = wrap(S.hold - L.tilt); S.turn += clamp(clamp(e * 2, -0.3, 0.3) - S.turn, -0.5 * DT, 0.5 * DT); S.ang += (S.turn + L.vh / L.r) * DT; T = fuel ? clamp(T, LEAST * max, max) : 0;
    } else S.ang = L.up - 88 * RAD;
    const f = (x, y) => { const k = MU / Math.hypot(x, y) ** 3; return [T / m * Math.sin(S.ang) - k * x, T / m * Math.cos(S.ang) - k * y]; }, a = f(S.x, S.y), h = DT / 2, b = f(S.x + S.vx * h, S.y + S.vy * h);
    S.x += (S.vx + a[0] * h) * DT; S.y += (S.vy + a[1] * h) * DT; S.vx += b[0] * DT; S.vy += b[1] * DT; S.t += DT;
    S.prop[0] = Math.max(0, S.prop[0] - T / (LEM.st[0].ispv * G0) * DT); S.thr = T / max; S.acc = T / m; S.on = T > 0; S.gmax = Math.max(S.gmax, S.acc / G0);
    const Z = look(S), x = along(S); S.feet = S.part === 'hand' ? Z.h - ground(x) : Z.h;
    if (S.part === 'orbit' && wait(S) < -LATE) return end(S, Z, 'missed');
    if (S.part === 'brake' && S.left < 1.5) { S.part = 'hand'; S.near0 = S.t; S.want = -Z.vr; S.hold = 0; S.cmd.turn = 0; S.level = m * g / max; }
    if (S.part !== 'hand') { if (Z.h < 0) end(S, Z, 'hard'); return; }
    if (S.feet <= 0) { S.hit = -Z.vr; S.slip = Z.vh; S.lean = Z.tilt; S.spot = x; S.x -= Z.ux * S.feet; S.y -= Z.uy * S.feet; S.feet = 0; end(S, Z, S.hit > SOFT.down ? (fuel ? 'hard' : 'dry') : Math.abs(S.slip) > SOFT.side ? 'slide' : Math.abs(S.lean) > SOFT.lean ? 'leaning' : clear(x) ? 'landed' : 'rough'); S.ang = Z.up - slope(x); }
    else if (x > 1600 || x < -190 || S.feet > 600) end(S, Z, 'gone');
  }
  // where it comes down if nobody touches the controls: metres from the gate, and seconds from now
  function guess(S) { const L = look(S); let x = along(S), h = S.feet, v = L.vh, vr = L.vr, s = 0; const h0 = L.h; h = h0; for (; s < 240; s += 0.25) { const f = h - ground(x); if (f <= 0) break; if (S.help) { vr += clamp((-sink(S, f) - vr) * 0.9, -1.2, 2.2) * 0.25; if (Math.abs(v) < 0.8) v *= 0.95; } else { const a = S.level * LEM.st[0].Tv / mass(S); vr += (a * Math.cos(L.tilt) - g) * 0.25; v += a * Math.sin(L.tilt) * 0.25; } if (s > 90 && vr >= 0) return null; x += v * 0.25; h += vr * 0.25; } return s < 240 ? [x, s] : null; }
  function pilot(S) {
    S.cmd.turn = S.cmd.lift = 0; if (S.part === 'orbit') { if (wait(S) < 1) act.engine(S); return; } if (S.part !== 'hand') return;
    const L = look(S), d = GOAL - along(S), v = Math.sign(d) * Math.min(12, Math.sqrt(2 * 0.3 * Math.abs(d)), Math.abs(d) * 0.22), e = (v - L.vh) * 0.45; S.cmd.turn = Math.abs(e) < 0.03 ? 0 : clamp(e / g / LEAN, -1, 1);
    const w = Math.abs(d) > 12 ? clamp((S.feet - 14) / Math.max(6, Math.abs(d) / Math.max(1, Math.abs(L.vh)) + 4), 0, 4) : 2, k = S.want - w; S.cmd.lift = Math.abs(k) < 0.1 ? 0 : clamp(k / 0.3, -1, 1);
  }
  const mark = (S, L) => (L || look(S)).tilt;
  return { WORLD, LEM, GATE, HOLD, LEAD, LATE, RUN, V0, FROM, LEAN, SOFT, PITS, ROCKS, FREE, GOAL, MU, RM, g, start, step, next, act, mark, pilot, guess, along, ground, slope, clear, wait, most, mass };
})(PHYS, ASCENT);
