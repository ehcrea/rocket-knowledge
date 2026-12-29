// Meeting and docking: two pushes, then the last metres. node --test tools/tests/*.mjs
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs';
const read = (f) => fs.readFileSync(new URL('../' + f, import.meta.url), 'utf8'), main = read('../design/project/Main.dc.html');
const [P, A, L] = new Function(`const t = (x) => x, tf = (s, v) => s.replace(/\\{(\\w+)\\}/g, (_, k) => v[k]), nf = (v, d) => Number(v).toFixed(d || 0);` + read('phys.js') + read('game/ascent.js') + read('game/back.js') + read('game/moon.js') + read('game/launch.js') + ';return [PHYS, ASCENT, LAUNCH]')();
const B = L.back, D = B.DOCK, near = (a, b, tol) => assert.ok(Math.abs(a - b) <= tol, `${a} is not within ${tol} of ${b}`);
const fly = (S, pilot, see) => { const t0 = S.t; while (S.phase !== 'end' && S.t - t0 < 20000) { const l = A.look(S); if (see) see(S, l); pilot(S, l); B.step(S); } return S; };
const tell = (S, k) => { const [a, b] = L.verdict(k || (S.end === 'docked' ? 'ok' : S.end), S, A.look(S)); assert.ok(a && b && !/NaN|undefined|Infinity|\{/.test(a + b), S.end + ': ' + b); };
const lesson = (id) => { const i = main.indexOf(`{ id: '${id}', group: '`); return main.slice(i, main.indexOf('sources:', i)); }, says = (id, ...xs) => { for (const x of xs) assert.ok(lesson(id).includes(x), `${id} does not say ${x}`); };

test('"Show me" docks softly, and the numbers in the lesson are those of this flight', () => {
  const sw = []; let was = false, touch = 0; const S = fly(B.dock(), B.pilot, (s, l) => { if (s.part === 'near') touch = s.rel.vx; else if (s.on !== was) { was = s.on; sw.push([s.t - s.t0, B.gap(s, l) / 1e3, l.h / 1e3]); } });
  assert.equal(S.end, 'docked'); tell(S); assert.ok(touch > 0.1 && touch < D.soft, touch); near(touch, 0.2, 0.03);
  near(sw[0][1], 47, 1.5); near(sw[0][2], 380, 1); near((sw[2][0] - sw[1][0]) / 60, 46, 1.5); near(sw[2][2], 400, 1); assert.ok(P.hop(D.low, D.h).first < 6);
  near((Math.sqrt(P.MU / (P.RE + D.low) ** 3) - B.TN) * B.TR, 34, 0.5); near(P.round(D.h) / 1e3, 7.7, 0.05); says('dock', 'At 380 km', '400 km', '34 m every second', 'less than 6 m/s', '46 minutes', '47 km ahead', '0.2 m/s', '7.7 km');
});
test('one push straight at the station takes you up and away, as the lesson says', () => {
  const at = (s) => B.drift({ x: -1000, y: 0, vx: 1, vy: 0 }, s); let best = -1e9; for (let s = 0; s < 2000; s += 5) best = Math.max(best, at(s).x);
  near(1000 + best, 400, 45); near(at(2 * Math.PI / B.TN).x / -1e3, 17.6, 0.2); says('dock', '400 m closer', 'almost 18 km');
});
test('the drift formula agrees with small steps', () => {
  let q = { x: -150, y: -7, vx: 0.4, vy: 0.1 }; const n = B.TN, f = B.drift(q, 300), h = 0.01; for (let i = 0; i < 30000; i++) { q.vx -= 2 * n * q.vy * h; q.vy += (3 * n * n * q.y + 2 * n * q.vx) * h; q = { x: q.x + q.vx * h, y: q.y + q.vy * h, vx: q.vx, vy: q.vy }; }
  near(f.x, q.x, 0.05); near(f.y, q.y, 0.05);
});
test('docking: every way to fail is noticed and explained', () => {
  const idle = (S) => { S.cmd.turn = 0; S.cmd.lift = 0; }, end = (pilot) => { const S = fly(B.dock(), pilot); tell(S); return S.end; };
  assert.equal(end((S) => { if (!S.did0) { S.did0 = 1; B.act.engine(S); } else B.pilot(S); }), 'wide');
  assert.equal(end(idle), 'under');
  let n = 0; assert.equal(end((S, l) => { if (l.h > 398e3 && S.part !== 'near') return idle(S); B.pilot(S); }), 'past');
  assert.equal(end((S, l) => { B.pilot(S); if (S.part === 'near') { S.cmd.turn = S.rel.vx < 1 ? 1 : 0; } }), 'hard');
  assert.equal(end((S) => { B.pilot(S); if (S.part === 'near') S.cmd.lift = 0; }), 'off');
  for (const e of ['low', 'away', 'sunk', 'empty']) tell(Object.assign(B.dock(), { end: e }), e);
});
test('docking works without help too, and the same at every pace of the screen', () => {
  const S = B.dock(); S.help = false; assert.equal(fly(S, B.pilot).end, 'docked');
  const run = (fps, w) => { const s = B.dock(); let n = 0; while (s.phase !== 'end' && n++ < 2e6) A.advance(s, 1 / fps, s.part === 'near' ? Math.min(w, 4) : w, (x) => { if (x.phase !== 'end') B.pilot(x); }); return s.end; };
  for (const [f, w] of [[30, 10], [60, 10], [144, 10]]) assert.equal(run(f, w), 'docked', f + ' ' + w);
});
