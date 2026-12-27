// The launch: the physics, the pilots and the arithmetic of the picture. node --test tools/tests/*.mjs
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import { person } from '../game/people.mjs';
const read = (f) => fs.readFileSync(new URL('../' + f, import.meta.url), 'utf8');
const [P, A, L] = new Function(read('phys.js') + read('game/ascent.js') + read('game/launch.js') + ';return [PHYS, ASCENT, LAUNCH]')();
const show = (stop = (S) => S.seen) => { const S = A.start(); while (!stop(S) && S.phase !== 'end' && S.t < 1500) { A.pilot(S); A.step(S); } return S; };

test('the first stage: thrust, gas speed and flow agree at the ground and in space', () => {
  const s = P.ROCKET.s1; assert.ok(Math.abs(P.flow(s.T0, s.isp0) / P.flow(s.Tv, s.ispv) - 1) < 0.002);
});
test('"Show me" reaches orbit with fuel to spare', () => {
  const S = show(), l = A.look(S); assert.ok(S.seen > 420 && S.seen < 600, S.seen); assert.ok(l.peri > 180e3 && l.apo < 215e3, `${l.peri} ${l.apo}`); assert.ok(S.prop[1] > 10000); assert.ok(S.gmax <= 4.51);
});
test('the losses on the way up are like those of real rockets', () => { // Saturn V 1534 (gravity) and 40 m/s (drag), Titan IV 1442 and 156: Humble, Henry and Larson, table 2.10
  const { g, d } = show().loss; assert.ok(d > 35 && d < 160, `drag ${d}`); assert.ok(g > 700 && g < 1700, `gravity ${g}`);
});
test('the exact orbit keeps its energy, comes back to its start, and agrees with small steps', () => {
  const S = show(), e = (s) => (s.vx ** 2 + s.vy ** 2) / 2 - P.MU / Math.hypot(s.x, s.y), a = A.look(S).sma, T = 2 * Math.PI * Math.sqrt(a ** 3 / P.MU), o = { x: S.x, y: S.y, vx: S.vx, vy: S.vy }, s = { ...o }, E = e(s);
  for (let i = 0; i < 1000; i++) A.kepler(s, T / 100); assert.ok(Math.abs(e(s) / E - 1) < 1e-9); assert.ok(Math.hypot(s.x - o.x, s.y - o.y) < 1, 'after ten turns: ' + Math.hypot(s.x - o.x, s.y - o.y));
  const k = { ...o }, q = { ...o }; A.kepler(k, 600); for (let i = 0; i < 60000; i++) { const h = 0.005, g = (x, y) => -P.MU / Math.hypot(x, y) ** 3, c = g(q.x, q.y); q.vx += c * q.x * h; q.vy += c * q.y * h; q.x += q.vx * h; q.y += q.vy * h; const c2 = g(q.x, q.y); q.vx += c2 * q.x * h; q.vy += c2 * q.y * h; q.x += q.vx * h; q.y += q.vy * h; }
  assert.ok(Math.hypot(q.x - k.x, q.y - k.y) < 100, Math.hypot(q.x - k.x, q.y - k.y));
});
test('the flight is the same at 30, 60 and 144 pictures a second, and at Time x4', () => {
  const run = (fps, w) => { const S = A.start(); while (!S.seen) A.advance(S, 1 / fps, w, (s) => { if (!s.seen) A.pilot(s); }); return [S.seen, S.prop[1]]; }, a = run(30, 1); // the moment of reaching orbit and the fuel then
  for (const [f, w] of [[60, 1], [144, 1], [60, 4], [30, 10]]) assert.deepEqual(run(f, w), a, `${f} ${w}`);
});
test('tipping over far too much, and never tipping over, both fail', () => {
  const fly = (deg) => { const S = A.start(); while (S.phase !== 'end' && !S.seen && S.t < 1500) { A.pilot(S); if (S.phase === 'up' && S.t > 5 && S.t < 30) S.cmd.turn = Math.abs(S.hold) < deg * Math.PI / 180 ? 1 : 0; if (deg === 0 && S.phase !== 'coast') S.cmd.turn = 0; A.step(S); } return S; };
  const far = fly(20), none = fly(0); assert.ok(far.end, 'too far'); assert.ok(!none.seen, 'straight up');
});
test('clumsy pilots: most reach orbit, with help and without', () => {
  const share = (o) => { let n = 0; for (let i = 0; i < 40; i++) n += person(A, i, o).ok; return n / 40; };
  assert.ok(share({}) >= 0.95); assert.ok(share({ clumsy: 2 }) >= 0.75); assert.ok(share({ help: false }) >= 0.9);
});
test('nothing shakes: a bolt on the rocket, worked out as the graphics chip does, stays within a tenth of a point', () => {
  const f = Math.fround, S = show(), G = L.G; G.S = S; G.near = 0.55; const mul = (m, v, F) => [0, 1, 2, 3].map((i) => { let s = 0; for (let j = 0; j < 4; j++) s = F(s + F(F(m[j * 4 + i]) * F(v[j]))); return s; });
  let worst = 0, naive = 0; const bolt = [1.1, 20, 0.4];
  for (let i = 0; i < 200; i++) {
    A.kepler(S, 1 / 60); S.t += 1 / 60; const C = L.scene(1.6), VP = L.matrix(C, 1, 40000), c = Math.cos(C.ang), s = Math.sin(C.ang), rot = (F) => [F(F(c * bolt[0]) + F(s * bolt[1])), F(F(-s * bolt[0]) + F(c * bolt[1])), bolt[2]], o = L.rel(C.at, C);
    const at = (F, sum) => { const q = mul(VP, [...sum, 1], F); return [q[0] / q[3] * 640, q[1] / q[3] * 400]; }, id = (x) => x, r = rot(f), t = rot(id);
    const good = at(id, t.map((v, k) => v + o[k])), chip = at(f, r.map((v, k) => f(v + f(o[k])))), plain = at(f, r.map((v, k) => f(f(v + f(C.at[k])) - f(C.eye[k])))); // plain: the whole-Earth numbers handed to the chip
    worst = Math.max(worst, Math.hypot(chip[0] - good[0], chip[1] - good[1])); naive = Math.max(naive, Math.hypot(plain[0] - good[0], plain[1] - good[1]));
  }
  console.log(`   shake: ${worst.toFixed(4)} points; without the trick ${naive.toFixed(1)}`); assert.ok(worst < 0.1); assert.ok(naive > 1);
});
// The Rocket builder and the launch must agree. The green mark tips every rocket over by 7 degrees, while the best angle depends on the design. So these designs all start with about 1.45 times their weight in thrust, and are flown with 7 and with 5 degrees.
const A5 = new Function('PHYS', read('game/ascent.js').replace('TIP = 7 *', 'TIP = 5 *') + ';return ASCENT')(P);
const fly = (R, A0 = A) => { const A = A0, S = A.start(R), gain = [0, 0]; let n = 0; while (!S.seen && S.phase !== 'end' && S.t < 1300 && n++ < 9e4) { A.pilot(S); const k = S.k, on = S.phase === 'up' || S.phase === 'push'; A.step(S); if (on) gain[k] += S.acc * A.DT; } return { S, gain }; };
test('the builder and the flight give the same rocket the same speed', () => {
  const R = P.build(P.OURS), { S, gain } = fly(R), s = R.s2, left = P.dv(s.ispv, s.dry + S.prop[1] + R.payload, s.dry + R.payload), sum = P.judge(P.OURS).sum;
  assert.ok(S.seen); assert.ok(Math.abs((gain[0] + gain[1] + left) / sum - 1) < 0.01, `${gain[0] + gain[1] + left} ${sum}`);
});
test('what the builder says about orbit comes true in the simulated flight', () => {
  let yes = 0, no = 0;
  for (const low of ['kerosene', 'methane', 'hydrogen']) for (const up of ['kerosene', 'hydrogen']) for (const n of [7, 14]) {
    const o = { ...P.OURS, low, up, n }, push = (prop) => P.judge({ ...o, prop }).push; let prop = 50; while (push(prop) > 1.45) prop += 5;
    const top = P.most({ ...o, prop });
    for (const f of [0.85, 1.35]) { const q = { ...o, prop, pay: top * f }, j = P.judge(q), got = [A, A5].some((a) => fly(j.R, a).S.seen); assert.equal(got, j.say === 'orbit', `${low} ${up} ${n} ${prop} t, payload ${q.pay.toFixed(1)} t: ${j.say}, flight ${got}`); got ? yes++ : no++; }
  }
  assert.ok(yes === 12 && no === 12);
});
