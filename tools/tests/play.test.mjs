// The exercises as they run on the page: "Show me" from the first second to the end, with the page's own clock, steps and messages.
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs';
const read = (f) => fs.readFileSync(new URL('../' + f, import.meta.url), 'utf8');
const [A, L] = new Function(`const t = (x) => x, tf = (s, v) => s.replace(/\\{(\\w+)\\}/g, (_, k) => v[k]), nf = (v, d) => Number(v).toFixed(d || 0);` + read('phys.js') + read('game/ascent.js') + read('game/back.js') + read('game/launch.js') + ';return [ASCENT, LAUNCH]')();
const G = L.G, ROCKET = { r: 2.2, len: 57, aim: [28, 47], key: 'ours' }, SHIP = { higher: () => L.alone(), home: () => L.capsule() }; // our rocket's own model needs a browser
const start = (ex) => { G.ex = ex; G.ship = SHIP[ex] ? SHIP[ex]() : ROCKET; G.R = null; L.el.toast = null; L.reset(true); G.still = false; L.el.toast = { classList: { remove() {}, add() {} } }; };
const watch = (ex, each) => { start(ex); G.auto = G.shown = true; let sec = 0; while (!G.wait && sec < 400) { const S = G.S, l = A.look(S); each(S, l, sec); L.move(1 / 30); sec += 1 / 30; } return sec; };

for (const ex of Object.keys(L.EX).filter((x) => x !== 'own')) test(`"Show me" of ${ex}: succeeds without long waits, its steps never go back, and it always says something`, () => {
  let last = 0, calm = 0, worst = 0, seen = new Set(), was = '';
  const sec = watch(ex, (S, l) => {
    const [names, i] = L.steps(S, l); assert.ok(i >= last, `step ${last} to ${i} at ${S.t}`); assert.ok(i <= names.length); last = i; seen.add(i);
    const a = L.ahead(S, l); if (a) assert.ok(a[0] >= 1 && a[0] <= 200 && !Number.isNaN(a[1]), `${a}`);
    const say = L.coach(l); assert.equal(typeof say, 'string'); if (say !== was || G.speed > 1.5 || S.phase === 'pad') calm = 0; else calm += 1 / 30; was = say; worst = Math.max(worst, calm);
  });
  assert.equal(G.res && G.res[0], 'ok', `${ex} ended with ${G.res} after ${sec} s`); assert.ok(sec < 170, `${ex} takes ${sec} s`); assert.ok(worst < 25, `${worst} s without anything new`); assert.ok(seen.size >= 2);
  console.log(`${ex}: ${sec.toFixed(0)} s to watch, at most ${worst.toFixed(0)} s without anything new`);
});
test('skipping ahead stops by itself before the next decision, and the flight still succeeds', () => {
  start('orbit'); A.act.launch(G.S); let sec = 0, fast = 0; const tilt = (S, l) => A.wrap(A.mark(S, l) - l.tilt);
  while (!G.wait && sec < 300) { const S = G.S, l = A.look(S), n = A.next(S); if (n === 'drop') { assert.ok(G.speed < 4, 'still fast when the stage is empty'); A.act.drop(S); } if (S.phase === 'push' && S.on && l.peri > A.SAFE) A.act.engine(S);
    if (!G.ff && L.ahead(S, l) && L.ahead(S, l)[1] > 4) G.ff = true; if (!G.ff) { const o = tilt(S, l); G.keys = { right: o > 0.03, left: o < -0.03 }; } else G.keys = {}; L.move(1 / 60); sec += 1 / 60; if (G.speed > 2) fast += 1 / 60; }
  assert.equal(G.res && G.res[0], 'ok', String(G.res)); assert.ok(sec < 120, sec); assert.ok(fast > 20);
});
test('the camera can move the craft out from behind the instruments', () => {
  start('home'); assert.ok(L.scene(1.6).at.every(Number.isFinite)); G.shift = 0.2; const C = L.scene(1.6), m = L.matrix(C, 1, 1000); G.shift = 0; const D = L.scene(1.6), k = L.matrix(D, 1, 1000);
  const y = (M, v) => (M[1] * v[0] + M[5] * v[1] + M[9] * v[2]) / (M[3] * v[0] + M[7] * v[1] + M[11] * v[2]), v = C.F.map((q) => q * 50); assert.ok(Math.abs(y(m, v) - y(k, v) - 0.2) < 1e-6, 'the picture moves up by the asked share');
});
