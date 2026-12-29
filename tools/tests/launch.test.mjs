// The launch: the physics, the pilots and the arithmetic of the picture. node --test tools/tests/*.mjs
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import { person } from '../game/people.mjs';
const read = (f) => fs.readFileSync(new URL('../' + f, import.meta.url), 'utf8');
const [P, A, L] = new Function(`const t = (x) => x, tf = (s, v) => s.replace(/\\{(\\w+)\\}/g, (_, k) => v[k]), nf = (v, d) => Number(v).toFixed(d || 0);` + read('phys.js') + read('game/ascent.js') + read('game/back.js') + read('game/moon.js') + read('game/launch.js') + ';return [PHYS, ASCENT, LAUNCH]')();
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
  console.log(`   shake: ${worst.toFixed(6)} points; without the trick ${naive.toFixed(1)}`); assert.ok(worst < 0.1); assert.ok(naive > 1);
});
// ---------------- the exercises of "Let's go to space!"
const play = (id, fly, max = 9000) => { const E = L.EX[id], S = E.begin(); S.help = true; const t0 = S.t; let c = '', n = 0; while (!(c = E.check(S, A.look(S))) && S.t - t0 < max && n++ < 6e5) { if (id === 'higher' && !S.on && A.toTop(S) > 90) { A.advance(S, 1 / 60, 1000, (q) => fly(q)); fly(S); } else { fly(S); (S.fly || A.step)(S); } } return { c, S, l: A.look(S) }; };
const showMe = (id) => (S) => (L.demo[id] || A.pilot)(S);
test('"Show me" finishes every exercise, and the card has a title and a whole text', () => {
  L.G.R = P.build(P.OURS);
  for (const id of Object.keys(L.EX)) { const { c, S, l } = play(id, showMe(id)); assert.equal(c, 'ok', `${id}: ${c} at ${S.t}`); const [a, b] = L.verdict('ok', S, l); assert.ok(a && b && !/NaN|undefined|Infinity|\{/.test(a + b), id + ': ' + b); }
});
test('every way to fail is noticed and explained', () => {
  const by = (id, f) => play(id, f, 4000), at = (deg) => (S) => { A.pilot(S); if (S.phase === 'up' && S.t > 5) S.cmd.turn = S.t < 30 && Math.abs(S.hold) < deg * Math.PI / 180 ? 1 : 0; };
  const got = [by('tip', at(0)), by('tip', at(25)), by('stage', () => {}), by('orbit', at(25)), by('higher', (S) => { S.cmd.turn = Math.abs(S.hold) < 1.55 + 1.5 && S.t < 60 ? 1 : 0; if (S.t > 50 && !S.on) A.act.engine(S); })];
  assert.equal(got[0].c, 'steep'); assert.ok(['flat', 'ground', 'air'].includes(got[1].c), got[1].c); assert.equal(got[2].c, 'late'); assert.ok(['ground', 'air', 'dry'].includes(got[3].c), got[3].c); assert.ok(['low', 'spent'].includes(got[4].c), got[4].c);
  for (const { c, S, l } of got) { const [a, b] = L.verdict(c, S, l); assert.ok(a && b && !/NaN|undefined|Infinity|\{/.test(a + b), c + ': ' + b); }
  L.G.R = P.build({ ...P.OURS, n: 4 }); assert.equal(by('own', showMe('own')).c, 'heavy'); L.G.R = P.build({ ...P.OURS, n: 5 }); assert.equal(by('own', showMe('own')).c, 'slow');
  L.G.R = P.build({ ...P.OURS, pay: 60 }); assert.equal(by('own', showMe('own')).c, 'dry');
});
