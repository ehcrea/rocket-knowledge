// The way back: the capsule that comes home and the first stage that lands on its ship. node --test tools/tests/*.mjs
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs';
const read = (f) => fs.readFileSync(new URL('../' + f, import.meta.url), 'utf8'), main = read('../design/project/Main.dc.html');
const [P, A, L] = new Function(`const t = (x) => x, tf = (s, v) => s.replace(/\\{(\\w+)\\}/g, (_, k) => v[k]), nf = (v, d) => Number(v).toFixed(d || 0);` + read('phys.js') + read('game/ascent.js') + read('game/back.js') + read('game/moon.js') + read('game/launch.js') + ';return [PHYS, ASCENT, LAUNCH]')();
const B = L.back, near = (a, b, tol) => assert.ok(Math.abs(a - b) <= tol, `${a} is not within ${tol} of ${b}`);
// fly(S, pilot, see): to the end; see is called before every step
const fly = (S, pilot, see) => { const t0 = S.t; while (S.phase !== 'end' && S.t - t0 < 9000) { const l = A.look(S); if (see) see(S, l); pilot(S, l); B.step(S); } return S; };
const tell = (S) => { const [a, b] = L.verdict(['home', 'landed'].includes(S.end) ? 'ok' : S.end, S, A.look(S)); assert.ok(a && b && !/NaN|undefined|Infinity|\{/.test(a + b), S.end + ': ' + b); };
const lesson = (id) => { const i = main.indexOf(`{ id: '${id}', group: '`); return main.slice(i, main.indexOf('sources:', i)); }, says = (id, ...xs) => { for (const x of xs) assert.ok(lesson(id).includes(x), `${id} does not say ${x}`); };

test('"Show me" brings the capsule home, and the numbers in the lesson are those of this flight', () => {
  let on = 0, off = 0, air = 0, v0 = 0, v1 = 0, hot = 0, open = 0, vIn = 0;
  const S = fly(B.home(), B.pilot, (s, l) => { if (s.on && !on) { on = s.t; v0 = l.v || Math.hypot(s.vx, s.vy); } if (on && !s.on && !off) { off = s.t; v1 = Math.hypot(s.vx, s.vy); } if (!air && l.h < 122e3) { air = s.t; vIn = l.V; } if (s.open && !open) open = l.V; });
  assert.equal(S.end, 'home'); tell(S); near(off - on, 101, 1); near((air - on) / 60, 31, 1.6); near(vIn / 1e3, 7.5, 0.05); near(open * 3.6, 435, 8); near(S.gmax, 2.6, 0.06);
  near(P.round(4e5) / 1e3, 7.7, 0.05); assert.ok(103 / P.round(4e5) > 0.01 && 103 / P.round(4e5) < 0.015); says('home', '7.7 km/s', '101 seconds', '103 m/s', '31 minutes', '2.6 times', '7.7 times', '435 km/h', '29 km/h');
});
test('the capsule: every way to fail is noticed and explained, and small mistakes are forgiven', () => {
  const with_ = (o) => (S, l) => { if (o.early && S.k && !S.open && l.h < o.early) return B.act.chute(S); B.pilot(S); if (o.never && S.open) S.open = 0; if (o.keep && S.drops.length === 0 && l.h < 3e5) S.k = 0; };
  const torn = fly(B.home(), with_({ early: 40e3 })); assert.equal(torn.end, 'torn'); tell(torn);
  const module = fly(B.home(), (S, l) => { if (S.k === 0 && l.peri < 50e3 && !S.on) { S.cmd.turn = 0; return; } B.pilot(S); if (S.k) S.k = 0; }); assert.equal(module.end, 'module'); tell(module);
  const splash = fly(B.home(), (S) => { if (!S.k || A.look(S).h > 20e3) B.pilot(S); else S.cmd.turn = 0; }); assert.equal(splash.end, 'splash'); tell(splash);
  tell(Object.assign(B.home(), { end: 'stuck' }));
});
test('"Show me" lands the first stage on its ship, and the numbers in the lesson are those of this flight', () => {
  const sw = []; let was = false; const S = fly(B.land(), B.pilot, (s, l) => { if (s.on !== was) { was = s.on; sw.push([s.t, l.h, l.V]); } });
  assert.equal(S.end, 'landed'); tell(S); assert.equal(sw.length, 3, 'engines: on, off, on'); near(sw[0][1] / 1e3, 65, 0.6); near(sw[0][2] / 1e3, 2.2, 0.05); near(sw[1][2], 1050, 25); near(sw[1][1] / 1e3, 43, 1); near(sw[1][0] - sw[0][0], 29, 1); near(sw[2][2], 254, 8);
  near(P.ROCKET.s1.T0 / 7 * 0.4 / 1e3, 434, 1); near((P.ROCKET.s1.dry + S.prop[0]) * P.G0 / 1e3, 303, 3); near(B.KEEP / P.ROCKET.s1.prop, 0.08, 0.002); says('land', '32 tonnes', '8%', '65 km', '2.2 km/s', '1,000 to 250 m/s', '10 km/h', '582 km', '114 km');
});
test('the first stage: every way to fail is noticed and explained', () => {
  const none = fly(B.land(), (S) => { S.cmd.turn = 0; }); assert.equal(none.end, 'hot'); tell(none);
  const late = fly(B.land(), (S, l) => { const h = B.high(l); B.pilot(S); if (!h && S.on && l.h > 700) S.on = false; }); assert.equal(late.end, 'crash'); tell(late);
  const soon = fly(B.land(), (S, l) => { B.pilot(S); if (S.did && !B.high(l) && l.h < 9000 && !S.on) S.on = true; }); assert.ok(['early', 'beside', 'crash'].includes(soon.end), soon.end); tell(soon);
  const beside = fly(B.land(), (S, l) => { S.help = false; B.pilot(S); S.cmd.turn = 0; }); assert.ok(beside.end !== 'landed'); tell(beside);
  for (const end of ['early', 'beside']) tell(Object.assign(none, { end, miss: -80 }));
});
test('the way back is the same at 30, 60 and 144 pictures a second, and at faster time', () => {
  for (const make of [B.home, B.land]) {
    const run = (fps, w) => { const S = make(); let n = 0; while (S.phase !== 'end' && n++ < 2e6) A.advance(S, 1 / fps, w, (s) => { if (s.phase !== 'end' && !s.far) B.pilot(s); else if (s.phase !== 'end') B.pilot(s); }); return [S.end, S.miss, S.prop[0]]; };
    const a = run(30, make === B.home ? 10 : 1); for (const [f, w] of make === B.home ? [[60, 10], [144, 10]] : [[60, 1], [144, 1], [60, 4]]) { const b = run(f, w); assert.equal(b[0], a[0]); near(b[2], a[2], 60); }
  }
});
