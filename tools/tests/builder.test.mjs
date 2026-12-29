// The Rocket builder's answers and the simulated flights. node --test tools/tests/*.mjs
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; 
const read = (f) => fs.readFileSync(new URL('../' + f, import.meta.url), 'utf8');
const [P, A, L] = new Function(`const t = (x) => x, tf = (s, v) => s.replace(/\\{(\\w+)\\}/g, (_, k) => v[k]), nf = (v, d) => Number(v).toFixed(d || 0);` + read('phys.js') + read('game/ascent.js') + read('game/back.js') + read('game/moon.js') + read('game/launch.js') + ';return [PHYS, ASCENT, LAUNCH]')();
const play = (id, fly, max = 9000) => { const E = L.EX[id], S = E.begin(); S.help = true; let c = '', n = 0; while (!(c = E.check(S, A.look(S))) && S.t < max && n++ < 6e5) { if (id === 'higher' && !S.on && A.toTop(S) > 90) { A.advance(S, 1 / 60, 1000, (q) => fly(q)); fly(S); } else { fly(S); A.step(S); } } return { c, S, l: A.look(S) }; };
const showMe = (id) => (S) => (L.demo[id] || A.pilot)(S);
// The Rocket builder and the launch must agree, for one, two and three stages.
const fly = (R) => { const S = A.start(R), gain = [0, 0, 0]; let n = 0; while (!S.seen && S.phase !== 'end' && S.t < 1300 && n++ < 9e4) { A.pilot(S); const k = S.k, on = S.phase === 'up' || S.phase === 'push'; A.step(S); if (on) gain[k] += S.acc * A.DT; } return { S, gain }; };
test('the builder and the flight give the same rocket the same speed', () => {
  const R = P.build(P.OURS), { S, gain } = fly(R), s = R.s2, left = P.dv(s.ispv, s.dry + S.prop[1] + R.payload, s.dry + R.payload), sum = A.verdict(P.OURS).sum;
  assert.ok(S.seen); assert.ok(Math.abs((gain[0] + gain[1] + left) / sum - 1) < 0.01, `${gain[0] + gain[1] + left} ${sum}`);
});
test('what the builder says about orbit comes true in the simulated flight', () => {
  let yes = 0, no = 0;
  for (const low of ['kerosene', 'methane', 'hydrogen']) for (const up of ['kerosene', 'hydrogen']) for (const n of [7, 14]) {
    const o = { ...P.OURS, low, up, n }, push = (prop) => { const R = P.build({ ...o, prop }); return R.s1.T0 / P.G0 / R.m0; }; let prop = 50; while (push(prop) > 1.45) prop += 5;
    const top = A.most({ ...o, prop });
    for (const f of [0.85, 1.35]) { const q = { ...o, prop, pay: top * f }, j = A.verdict(q), got = !!fly(j.R).S.seen; assert.equal(got, j.say === 'orbit', `${low} ${up} ${n} ${prop} t, payload ${q.pay.toFixed(1)} t: ${j.say}, flight ${got}`); got ? yes++ : no++; }
  }
  assert.ok(yes === 12 && no === 12);
});

test('rockets with one, two and three stages: the builder and "Show me" agree', () => {
  let n = 0; for (const o of [{ stages: 1, pay: 1, low: 'hydrogen', mat: 'carbon' }, { stages: 1, pay: 1 }, { stages: 3, pay: 20 }, { stages: 3, prop: 1200, n: 15, low: 'hydrogen', up: 'methane', pay: 20 }, { pay: 40 }, { n: 12 }, { n: 6 }]) {
    const q = { ...P.OURS, ...o }, v = A.verdict(q); L.G.R = v.R; const { c } = play('own', showMe('own')); assert.equal(c === 'ok', v.say === 'orbit', JSON.stringify(o) + v.say + c); n++;
  } assert.equal(n, 7);
});
test('"With at most ... of payload" is never a promise the flight cannot keep', () => {
  let n = 0; for (const stages of [1, 2, 3]) for (const low of ['kerosene', 'hydrogen']) for (const prop of [300, 1000]) { const o = { ...P.OURS, stages, low, prop, n: Math.max(3, Math.round(prop / 60)) }, m = A.most(o); if (m) { n++; assert.equal(A.verdict({ ...o, pay: m }).say, 'orbit', JSON.stringify(o)); } }
  assert.ok(n >= 4, n);
});
