// Down to the Moon: braking, the last 160 metres, and what the page says about it. node --test tools/tests/*.mjs
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs';
const read = (f) => fs.readFileSync(new URL('../' + f, import.meta.url), 'utf8'), main = read('../design/project/Main.dc.html');
const [P, A, L] = new Function(`const t = (x) => x, tf = (s, v) => s.replace(/\\{(\\w+)\\}/g, (_, k) => v[k]), nf = (v, d) => Number(v).toFixed(d || 0);` + read('phys.js') + read('game/ascent.js') + read('game/back.js') + read('game/moon.js') + read('game/launch.js') + ';return [PHYS, ASCENT, LAUNCH]')();
const M = L.moon, G = L.G, near = (a, b, tol) => assert.ok(Math.abs(a - b) <= tol, `${a} is not within ${tol} of ${b}`);
const fly = (S, pilot, max = 1500) => { while (S.phase !== 'end' && S.t < max) { pilot(S, A.look(S)); M.step(S); } return S; }, hand = () => { const S = M.start(); while (S.part !== 'hand') { M.pilot(S); M.step(S); } S.cmd.turn = S.cmd.lift = 0; return S; };
const begin = () => { G.ex = 'moon'; G.ship = { r: 2, len: 9, aim: [25.4], key: 'lem', size: 0.16 }; G.R = null; L.el.toast = null; L.reset(true); G.still = false; L.el.toast = { classList: { remove() {}, add() {} } }; };
const lesson = (() => { const i = main.indexOf("{ id: 'moon', group: '"); return main.slice(i, main.indexOf('sources:', i)); })();

test('"Show me" lands softly on smooth ground, with the numbers of the real lander', () => {
  const S = fly(M.start(), M.pilot); assert.equal(S.end, 'landed'); assert.ok(S.hit < 1.5 && Math.abs(S.slip) < 0.5, `${S.hit} ${S.slip}`); assert.ok(M.clear(S.spot));
  near(M.LEM.m0, 15103, 1); near(M.g, 1.62, 0.01); near(M.V0, 1690, 15); near(M.RUN / 1e3, 500, 30); assert.ok(S.prop[0] > 600 && S.prop[0] < 1800, S.prop[0]);
  near((8248 - S.prop[0]) / 1e3, 7, 0.4); near(S.t / 60, 11, 0.7); // as the worked example says
});
test('the physics is that of the Moon: free fall and an orbit come out right', () => {
  const S = hand(); S.prop[0] = 0; S.vx = S.vy = 0; const h0 = A.look(S).h, t0 = S.t; for (let i = 0; i < Math.round(5 / A.DT); i++) M.step(S); near(h0 - A.look(S).h, 0.5 * M.g * (S.t - t0) ** 2, 0.4);
  const O = M.start(), e0 = A.look(O); while (O.t < 20) M.step(O); near(A.look(O).V, e0.V, 1); near(A.look(O).peri, 15240, 60);
});
test('every way to fail is noticed and explained', () => {
  const tell = (k) => { const S = hand(); S.hit = 4; S.slip = 3; const [a, b] = L.verdict(k, S, A.look(S)); assert.ok(a && b && !/NaN|undefined|Infinity|\{/.test(a + b), k + b); }; G.ex = 'moon';
  for (const e of ['hard', 'dry', 'slide', 'leaning', 'rough', 'missed', 'gone']) tell('moon-' + e);
  assert.equal(fly(M.start(), () => {}).end, 'missed'); assert.equal(fly(hand(), () => {}).end, 'slide'); assert.equal(fly(hand(), (S) => { S.cmd.lift = 1; }).end, 'gone');
  const h = hand(); h.help = false; assert.ok(['hard', 'slide'].includes(fly(h, () => {}).end)); const d = hand(); d.prop[0] = 40; assert.equal(fly(d, () => {}).end, 'dry');
  const r = hand(); r.x = Math.sin(275 / M.RM) * (M.RM + 40); r.y = Math.cos(275 / M.RM) * (M.RM + 40); r.vx = r.vy = r.turn = 0; r.ang = 275 / M.RM; assert.equal(fly(r, () => {}).end, 'rough');
});
test('somebody who only does what the messages say lands, whatever their reaction', () => {
  for (const [lag, tap] of [[0.3, 0.35], [0.7, 0.5], [1.1, 0.6]]) { begin(); let sec = 0, said = [], keys = {}, until = 0; const log = [];
    while (!G.wait && sec < 400) { const S = G.S, s = L.coach(A.look(S)); said.push([sec, s]); const old = said.filter((x) => x[0] <= sec - lag).pop(); if (old && log[log.length - 1] !== old[1]) log.push(old[1]);
      if (old && /Start the engine/.test(old[1]) && M.next(S)) { M.act.engine(S); G.ff = true; }
      if (S.part === 'hand' && sec > until) { const w = old ? old[1] : ''; keys = { left: /to the left/.test(w), right: /to the right/.test(w), up: /[Ss]ink slower/.test(w), down: /sink faster/.test(w) }; until = sec + tap; }
      G.keys = S.part === 'hand' ? keys : {}; L.move(1 / 60); sec += 1 / 60; }
    assert.equal(G.res && G.res[0], 'ok', `reaction ${lag} s: ${G.res} at ${M.along(G.S)} after ${sec} s; ${log.join(' | ')}`); assert.ok(sec < 200, sec); console.log(`reaction ${lag} s: down after ${sec.toFixed(0)} s, ${log.length} messages`); }
});
test('no message contradicts the ring on the ground', () => {
  for (const x of [-100, 100, 150, 280, 390, 480, 580, 680, 900]) { const S = hand(); const r = M.RM + M.ground(x) + 60; S.x = Math.sin(x / M.RM) * r; S.y = Math.cos(x / M.RM) * r; S.vx = S.vy = 0; M.step(S); G.ex = 'moon'; G.S = S; assert.equal(/good place/i.test(L.coach(A.look(S))), M.clear(x), `at ${x}`); }
});
test('the ground passes evenly under the lander, however unevenly the pictures come', () => {
  begin(); let q = 7, sec = 0, a = null, worst = 0, n = 0; G.auto = G.shown = true; while (!G.wait && sec < 200) { q = q * 16807 % 2147483647; const dt = 1 / 60 * (0.6 + 0.8 * q / 2147483647); sec += dt; L.move(dt); if (G.S.part !== 'hand') continue; const C = L.scene(2), at = [Math.atan2(C.at[0], C.at[1]) * M.RM, C.h], eye = [Math.atan2(C.eye[0], C.eye[1]) * M.RM, C.H];
    assert.ok(C.H > M.ground(eye[0], C.eye[2]) + 1, 'the camera is under the ground'); if (a && C.t > a.t) { const v = [...at, ...eye].map((x, i) => (x - a.p[i]) / (C.t - a.t)); if (a.v) { worst = Math.max(worst, ...v.map((x, i) => Math.abs(x - a.v[i]) * dt)); n++; } a = { p: [...at, ...eye], t: C.t, v }; } else a = { p: [...at, ...eye], t: C.t, v: null }; }
  assert.ok(n > 1000, n); assert.ok(worst < 0.1, `a jump of ${worst} m`);
});
test('the lesson says what the numbers say', () => {
  for (const x of ['384,400 km', 'Thirty Earths', '3 km/s', 'three days', 'more than half', 'only a sixth', '26 months', 'less than a hundredth']) assert.ok(lesson.includes(x), x);
  near(384400 / 12742, 30, 0.5); assert.ok(8248 / 15103 > 0.5); near(9.81 / M.g, 6, 0.1);
});
