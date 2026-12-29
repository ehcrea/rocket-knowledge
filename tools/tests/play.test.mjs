// The exercises as they run on the page: "Show me" from the first second to the end, with the page's own clock, steps and messages.
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs';
const read = (f) => fs.readFileSync(new URL('../' + f, import.meta.url), 'utf8');
const [A, L] = new Function(`const t = (x) => x, tf = (s, v) => s.replace(/\\{(\\w+)\\}/g, (_, k) => v[k]), nf = (v, d) => Number(v).toFixed(d || 0);` + read('phys.js') + read('game/ascent.js') + read('game/back.js') + read('game/moon.js') + read('game/launch.js') + ';return [ASCENT, LAUNCH]')();
const G = L.G, ROCKET = { r: 2.2, len: 57, aim: [28, 47], key: 'ours' }, SHIP = { higher: () => L.alone(), home: () => L.capsule(), dock: () => L.capsule(), moon: () => ({ r: 2, len: 9, aim: [25.4], key: 'lem', size: 0.16 }) }; // our rocket's own model needs a browser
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
test('docking: whoever skips ahead and never pushes, or pushes only once, still gets an answer', () => {
  for (const [pushes, want] of [[0, 'under'], [1, 'past']]) { start('dock'); let sec = 0; while (!G.wait && sec < 300) { const S = G.S, l = A.look(S), a = L.ahead(S, l); if (!G.ff && a && a[1] > 4) G.ff = true; if (S.pushes < pushes || S.on) L.back.pilot(S, l); L.move(1 / 60); sec += 1 / 60; }
    assert.equal(G.res && G.res[0], want, `${pushes} pushes: ${G.res} after ${sec} s, ${G.S.part} ${G.S.t - G.S.t0}`); }
});
test('near the port nobody is told to keep still while they are too fast to dock', () => {
  start('dock'); G.auto = G.shown = true; let sec = 0; while (G.S.part !== 'near' && sec < 200) { L.move(1 / 30); sec += 1 / 30; } const S = G.S; G.auto = false; S.rel.y = 0; S.rel.vy = 0;
  for (const d of [1, 2, 3, 4, 5]) for (const v of [0.31, 0.36, 0.5]) { S.rel.x = -d; S.rel.vx = v; assert.equal(L.coach(A.look(S)), 'Too fast. Brake.', `${d} m, ${v} m/s`); }
  S.rel.x = -4; S.rel.vx = 0.22; assert.equal(L.coach(A.look(S)), 'Almost there. Keep still.');
});
test('beside the station nothing jumps, however unevenly the pictures come', () => {
  start('dock'); G.auto = G.shown = true; let sec = 0; while (G.S.part !== 'near' && sec < 200) { L.move(1 / 30); sec += 1 / 30; } let q = 7, a = null, worst = 0, n = 0;
  while (!G.wait && n < 9000) { q = q * 16807 % 2147483647; const dt = 1 / 60 * (0.6 + 0.8 * q / 2147483647); L.move(dt); const C = L.scene(2), B = L.back, r = Math.hypot(...C.at), b = B.berth(G.S, C.t), d = [Math.sin(b) * B.TR - C.at[0] / r * (C.h + 6371e3), Math.cos(b) * B.TR - C.at[1] / r * (C.h + 6371e3)]; if (a && G.speed < 1.05) { worst = Math.max(worst, Math.hypot(d[0] - a[0], d[1] - a[1])); n++; } a = d; }
  assert.ok(n > 1000, n + ' pictures'); assert.ok(worst < 0.12, `the station jumps by ${worst} m`);
});
test('the camera can move the craft out from behind the instruments', () => {
  start('home'); assert.ok(L.scene(1.6).at.every(Number.isFinite)); G.shift = 0.2; const C = L.scene(1.6), m = L.matrix(C, 1, 1000); G.shift = 0; const D = L.scene(1.6), k = L.matrix(D, 1, 1000);
  const y = (M, v) => (M[1] * v[0] + M[5] * v[1] + M[9] * v[2]) / (M[3] * v[0] + M[7] * v[1] + M[11] * v[2]), v = C.F.map((q) => q * 50); assert.ok(Math.abs(y(m, v) - y(k, v) - 0.2) < 1e-6, 'the picture moves up by the asked share');
});
test('the picture does not shake: from one moment to the next the camera turns evenly, and the craft stays in its place', () => {
  for (const ex of ['lift', 'tip', 'stage', 'land']) {
    let a = null, b = null, n = 0, worst = 0; const turn = (C) => C.F.map((v, i) => v * C.U[i]).reduce((x, y) => x + y, 0), side = (C) => C.F.map((v, i) => v * C.E[i]).reduce((x, y) => x + y, 0);
    watch(ex, () => { G.time += 1 / 30; const C = L.scene(2), c = [turn(C), side(C), G.speed]; if (a && a[2] < 1.2 && c[2] < 1.2) { const d = Math.hypot(a[0] - 2 * b[0] + c[0], a[1] - 2 * b[1] + c[1]); n += d > 2e-4 ? 1 : 0; worst = Math.max(worst, d); } a = b; b = c; });
    assert.ok(n < 6, `${ex}: ${n} jerks, the largest ${worst}`); // a change of view may start and end; a shake would give hundreds
  }
});
// Real screens do not keep an even pace. Whatever stands on the ground must stay where it is, however the pictures fall between two steps.
const uneven = (ex, sec, each) => { start(ex); let q = 7, clock = 0; while (clock < sec && !G.over) { q = q * 16807 % 2147483647; const dt = [1 / 60, 1 / 120, 1 / 144][q % 3] * (0.8 + 0.4 * q / 2147483647); clock += dt; L.move(dt); each(L.scene(2), clock, dt); } };
test('on the pad nothing moves, however unevenly the pictures come', () => {
  for (const ex of ['lift', 'tip', 'stage', 'orbit'].filter((x) => { start(x); return G.S.phase === 'pad'; })) uneven(ex, 5, (C) => { const gap = Math.hypot(C.at[0], C.at[1]) * A.wrap(Math.atan2(C.at[0], C.at[1]) - A.OMP * C.t); assert.ok(Math.abs(gap) < 0.001, `${ex}: the pad is ${gap} m from the rocket`); });
});
test('in flight the ground passes evenly, however unevenly the pictures come', () => {
  for (const ex of ['lift', 'tip', 'land']) { let a = null, worst = 0; start(ex); if (G.S.phase === 'pad') A.act.launch(G.S);
    let q = 7, sec = 0, seen = 0; while (sec < 40 && !G.wait) { q = q * 16807 % 2147483647; const dt = 1 / 60 * (0.6 + 0.8 * q / 2147483647); sec += dt; L.move(dt); const C = L.scene(2), at = [C.h, Math.hypot(C.at[0], C.at[1]) * A.wrap(Math.atan2(C.at[0], C.at[1]) - A.OMP * C.t)], S = G.S;
      if (a && G.speed < 1.05 && C.t > a[2]) { const v = [0, 1].map((i) => (at[i] - a[i]) / (C.t - a[2])); if (a[3]) { worst = Math.max(worst, Math.hypot(v[0] - a[3][0], v[1] - a[3][1]) * dt); seen++; } a = [...at, C.t, v]; } else a = [...at, C.t, null]; }
    assert.ok(seen > 200, `${ex}: only ${seen} pictures`); assert.ok(worst < 0.1, `${ex}: a jump of ${worst} m`); }
});
