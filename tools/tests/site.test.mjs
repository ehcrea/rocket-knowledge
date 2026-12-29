// node --test tools/tests/*.mjs   Run after tools/all.sh.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
import zlib from 'node:zlib';

const root = new URL('../../', import.meta.url), read = (f) => fs.readFileSync(new URL(f, root), 'utf8'), gz = (f) => zlib.gzipSync(fs.readFileSync(new URL(f, root))).length;
const main = read('design/project/Main.dc.html'), logic = main.match(/<script[^>]*data-dc-script[^>]*>([\s\S]*?)<\/script>/)[1];
const ctx = { console, location: { hash: '' }, DCLogic: class { constructor() { this.state = {}; } setState(p) { Object.assign(this.state, typeof p === 'function' ? p(this.state) : p); } }, setInterval() {}, clearInterval() {} };
ctx.window = ctx; vm.createContext(ctx);
for (const l of ['tr', 'nl', 'de']) vm.runInContext(read(`lang/${l}.js`), ctx);
vm.runInContext(logic + ';globalThis.K = { PHYS, ASCENT, EXERCISES, ROCKETS, LESSONS, GLOSS, DEEP, VIEWS, PEEL, TABS, Component, H3D, PICKS, SLIDES, GOALS, ORB_GOALS, NOZ_GOALS, PATH, LABS, newOrb, buildShapes, readBuild, buildHash, makeQuiz, tells, HISTORY, ERAS, TICKS, lens, momentAt, CALM, WORLD, WALL, WSORT, WSHOW, WLAND, SEE, AGENCIES, PROGS, MORE, lanes, wone, shotOf, inYear, viewsOf, parseHash, hashOf, setLang: (l) => { LANG = l; } };', ctx);
const K = ctx.K, P = K.PHYS, A = K.ASCENT, R = P.ROCKET, m0 = P.launchMass(R), q = P.flow(R.s1.T0, R.s1.isp0);
const near = (a, b, tol) => assert.ok(Math.abs(a - b) <= tol, `${a} is not within ${tol} of ${b}`);

test('the numbers in the texts follow from phys.js', () => {
  const L = JSON.stringify(K.LESSONS[0]), page = JSON.stringify(K.ROCKETS[0]), has = (t, s) => assert.ok(t.includes(s), s);
  near(m0 / 1e3, 544, 0.5); has(page, '544 t');
  near((R.s1.prop + R.s2.prop) / 1e3, 508, 0.5); near((R.s1.prop + R.s2.prop) / m0 * 100, 93, 0.5); has(page, '508 t, 93%');
  near(R.payload / m0 * 100, 1.5, 0.05); has(page, '1.5%');
  near(R.s1.T0 / P.G0 / 1e3, 775, 0.5); has(page, '775 tonnes');
  assert.equal(R.s1.T0, 7.6e6); assert.equal(R.s1.Tv, 8.2e6); has(L, '8,200 kN in place of 7,600 kN');
  near(q / 1e3, 2.7, 0.05); near(P.ve(R.s1.isp0) / 1e3, 2.8, 0.05); has(L, '2.7 tonnes'); has(L, '2.8 km per second');
  near(m0 * P.G0 / 1e6, 5.3, 0.05); has(L, '5.3 MN');
  near(100 / 3.6 / P.accel(R.s1.T0, m0), 6.7, 0.1); has(L, 'almost 7 seconds');
  near(R.s1.prop / m0, 0.735, 0.005); near(R.s1.prop / q, 150, 6); has(L, 'After two and a half minutes almost three quarters');
  near((P.RE / (P.RE + 2e5)) ** 2 * 100, 94, 0.5); has(L, '94%');
  near(8849 / P.ve(R.s1.isp0), 3, 0.3);   // the top of Everest in 3 seconds
});

test('the labels in the drawing of the lesson follow from phys.js', () => {
  const d = read('draw/push.js'), t1 = P.ROCKET.s1.T0 / 1e6, w = m0 * P.G0 / 1e6;
  for (const s of [`${t1.toFixed(1)} MN`, `${w.toFixed(1)} MN`, `${(t1 - w).toFixed(1)} MN`, `${(m0 / 1e3).toFixed(0)} t`, `${((m0 - q * 60) / 1e3).toFixed(0)} t`, `${P.twr(R.s1.T0, m0).toFixed(1)} × weight`]) assert.ok(d.includes('>' + s + '<'), s);
  for (const l of K.LESSONS) for (let i = 1; i <= l.steps.length; i++) assert.equal(read(`draw/${l.id}.js`).split(`class=\\"sc s${i}\\"`).length, 3, l.id + ' step ' + i + ', wide and upright');
});

const lesson = (id) => JSON.stringify(K.LESSONS.find((l) => l.id === id)), says = (id, ...list) => { for (const s of list) assert.ok(lesson(id).includes(s), id + ': ' + s); };
test('the numbers in the lessons on engine and nozzle follow from phys.js', () => {
  const one = q / R.s1.n, kW = P.pump(one, P.PUMP.dp, P.FUELS.kerosene.rho, P.PUMP.eta) / 1e3;
  near(one, 393, 0.5); near(one / 5, 78, 1); near(kW, 9800, 50); near(kW / 75, 130, 2); near(P.GAS.pc / 1e5 / 2.5, 50, 0.1); near(P.GAS.T - 273, 3400, 50); assert.ok(P.PUMP.dp > P.GAS.pc);
  says('engine', '393 kg', '125 bar', '9,800 kW', '130 small cars', '3,400 °C');
  const a = P.nozzle(1), e = P.nozzle(P.BELL.pad), wide = (F, isp, r) => 2 * Math.sqrt(P.throat(P.flow(F, isp)) * r / Math.PI);
  near(a.v / 1e3, 1.2, 0.05); near(e.v / 1e3, 3.0, 0.05); near(e.v / 340, 9, 0.3); near(e.T - 273, 1300, 50); assert.ok(e.p < 1e5); assert.ok(a.v / 340 > 3);
  near(wide(R.s1.T0 / R.s1.n, R.s1.isp0, P.BELL.pad), 1.0, 0.05); near(wide(R.s2.Tv, R.s2.ispv, P.BELL.space), 2.1, 0.05); near((R.s2.ispv / R.s1.ispv - 1) * 100, 14, 0.5);
  says('nozzle', '1.2 km/s', '3.0 km/s', '1,300 °C', '1.0 m wide', '2.1 m wide', '14% more push');
  for (const [r, isp] of [[P.BELL.pad, R.s1.ispv], [P.BELL.space, R.s2.ispv]]) { const part = P.ve(isp) / P.nozzle(r).push(0); assert.ok(part > 0.9 && part < 1, 'our engine is a little worse than the ideal nozzle: ' + part); }
});

const labelsOf = (id) => read(`draw/${id}.js`).replace(/\\"/g, '"').match(/data-t="[^"]*"|>[^<>{}]+</g).join('\n');
test('the lesson on the first eight minutes follows our rocket through its flight', () => {
  const A = new Function('PHYS', read('tools/game/ascent.js') + ';return ASCENT')(P), S = A.start(), at = {}, log = () => { const l = A.look(S); return { h: l.h, V: l.V, tilt: l.tilt * 180 / Math.PI, q: l.q }; }; let hard = null;
  while (!S.seen && S.t < 700) { A.pilot(S); A.step(S); const s = Math.round(S.t); if (!at[s] && Math.abs(S.t - s) < 0.006) at[s] = log(); const l = A.look(S); if (!at.long && l.h >= 57) at.long = S.t; if (!hard || l.q > hard.q) hard = { q: l.q, h: l.h, t: S.t }; }
  const mark = Object.fromEntries(S.log.map(([k, t, h, v]) => [k, { t, h, v }])), end = A.look(S), clock = (t) => `${Math.floor(t / 60)} minutes and ${Math.floor(t % 60)} seconds`;
  near(at.long, 5, 0.3); near(at[10].V * 3.6, 160, 5); near(at[60].V * 3.6, 1400, 50); near(R.s1.T0 / (m0 * P.G0), 1.4, 0.05); near(at[150].tilt, 66, 0.6);
  near(hard.q / P.G0 / 1e3, 3, 0.1); near(at[60].h / 1e3, 10, 0.6); near(at[60].q / hard.q, 1, 0.03); near(mark.fairing.h / 1e3, 110, 1); near(mark.fairing.t - mark.empty.t, 38, 8); near(S.seen - mark.empty.t, 350, 12);
  says('climb', clock(S.seen), clock(mark.empty.t), 'over by 66°', '110 km up', '1,550 km', '3 t on every'); near((Math.atan2(S.x, S.y) - S.t * A.OMP) * P.RE / 1e3, 1550, 5); near(end.h / 1e3, 200, 6); near(P.NEED / 1e3, 9.3, 0.05); near(P.round(2e5) / 1e3, 7.8, 0.02);
  const d = labelsOf('climb'); for (const x of [`${Math.floor(S.seen / 60)}:${Math.floor(S.seen % 60)}`, `${Math.floor(mark.empty.t / 60)}:${Math.floor(mark.empty.t % 60)}`, '1,550 km', '9.3 km/s']) assert.ok(d.includes(x), x);
});
test('the numbers in the three lessons on orbits follow from phys.js', () => {
  const T = (h) => P.period(P.RE + h), km = (h) => Math.round(h / 1e4) * 10;
  near(P.G0 / 2, 5, 0.1); near(8000 ** 2 / 2 / P.RE, 5, 0.05); near((P.RE / (P.RE + 4e5)) ** 2 * 100, 89, 0.5); near(P.away(2e5) / 1e3, 11, 0.05); near(P.orbit(P.ring(2e5, 9000)).high / 1e3, 6800, 50); says('fall', '89%', '6,800 km', '7.8 km/s');
  near(T(4e5) / 60, 92, 0.5); near(4e5 / P.RE / 2 * 100, 3, 0.2); near(T(7e5) / 60, 99, 0.5); near(T(7e5) / P.DAY * 360, 25, 0.5); near(T(20200e3) / 3600, 12, 0.05); near((1 - P.RE / (P.RE + 4e5)) * 50, 3, 0.1); near((1 - P.RE / (P.RE + 35786e3)) * 50, 42, 0.5);
  { const a = Math.cbrt(P.MU * (P.DAY / 2) ** 2 / 4 / Math.PI ** 2), e = 0.72, z = { e, a }; near((a * (1 + z.e) - P.RE) / 1e3, 39000, 400); // time above the equator plane on a loop with its highest point over the north
    const E = 2 * Math.atan(Math.sqrt((1 - e) / (1 + e)) * Math.tan(Math.PI / 4)), low = (E - e * Math.sin(E)) / Math.PI; assert.ok((1 - low) * 12 > 8, 'eight hours above the north'); }
  const up = P.push(P.ring(4e5), 100), o = P.orbit(up), top = P.coast(up, o.T / 2); near(km(o.high), 760, 0); near(P.round(o.high) - Math.hypot(top.vx, top.vy), 100, 2); near(P.round(o.high) / 1e3, 7.47, 0.005); near(P.round(4e5) / 1e3, 7.67, 0.005);
  near(km(P.orbit(P.push(P.ring(4e5), -100)).low), 60, 0); near(2 * P.round(4e5) * Math.sin(Math.PI / 360), 134, 0.5); near(100 / P.round(4e5) * 100, 1.3, 0.05); says('change', '760 km', '7.47 km/s', '7.67', '134 m/s', '7.7 km/s', 'about 60 km');
  for (const x of ['7.47 km/s', '7.67 km/s', '3.7 km/s', '7.7 km/s']) assert.ok(labelsOf('change').includes(x), x); near(2 * P.round(4e5) * Math.sin(14 * Math.PI / 180) / 1e3, 3.7, 0.05);
});
test('the Orbit lab: every goal can be reached with its buttons, and nothing is reached by itself', () => {
  const run = (moves) => { ctx.location.hash = '#orbit/push'; const c = new K.Component(); c.state.lab = 'push'; c.state.view = 'orbit'; c.state.orb = K.newOrb(); for (const [k, v] of moves) { if (k === 'size') c.state.orb.size = v; else if (k === 'push') c.orbPush(v); else c.orbSkip(v === 'low'); c.renderVals(); } return c.state.orb; };
  assert.ok(!K.ORB_GOALS.some(([, ok]) => ok(K.newOrb(), P.orbit(K.newOrb().base))));
  assert.ok(run([['size', 160], ['push', 1], ['skip', 'high'], ['push', 1]]).done[0]); assert.ok(run([['size', 2400], ['push', 1], ['skip', 'high'], ['size', 1460], ['push', 1]]).done[1]);
  const home = run([['size', 100], ['push', -1], ['skip', 'low']]); assert.ok(home.done[2]); assert.equal(home.over, 'home'); near(Math.hypot(home.base.x, home.base.y) - P.RE, P.AIR, 1);
  assert.ok(!run([['size', 200], ['push', -1], ['skip', 'low']]).done[2]);
  for (const size of [10, 1000, 2500]) for (const w of [1, -1]) for (let n = 1; n < 6; n++) run([['size', size], ...Array(n).fill(['push', w]), ['skip', 'high'], ['push', w], ['skip', 'low']]);
});
test('the numbers in the lessons on the rocket equation and stages follow from phys.js', () => {
  const v = P.ve(R.s1.ispv), sum = (a) => a.reduce((x, y) => x + y, 0), f = P.FUELS, all = R.s1.prop + R.s2.prop, near1 = (a, b) => near(a / 1e3, b, 0.051);
  near1(Math.sqrt(P.MU / (P.RE + 2e5)), 7.8); near1(P.NEED, 9.3); near(P.ve(R.s1.isp0) * 1e3 / m0, 5, 0.5); near(v * 1e3 / (m0 - R.s1.prop), 21, 0.5);
  near1(v * Math.log(2), 2.1); near(f.kerosene.rho / f.hydrogen.rho, 2.9, 0.1); near((R.s1.dry + R.s2.dry + R.fairing) / m0 * 100, 5, 0.5);
  const base = sum(P.speed(R)), pay = sum(P.speed({ ...R, payload: R.payload + 10 })) - base, low = sum(P.speed({ ...R, s1: { ...R.s1, dry: R.s1.dry + 10 } })) - base, up = sum(P.speed({ ...R, s2: { ...R.s2, dry: R.s2.dry + 10 } })) - base;
  near(pay / low, 17, 0.5); near(pay / up, 1, 0.001);
  says('equation', '7.8 km/s', '9.3 km/s', '5 m/s', '21 m/s', '2.1 km/s', '17 kg', '93%', '1.5%');
  const [a, b] = P.speed(R), n = [1, 2, 3].map((s) => sum(P.speed(P.build({ ...P.OURS, stages: s }))));
  near1(a, 3.9); near1(b, 7.7); near1(a + b, 11.6); near1(P.ve((R.s1.isp0 + 3 * R.s1.ispv) / 4) * Math.log(m0 / (m0 - all)), 7.9); near1(n[0], 7.9); near1(n[1] - n[0], 3.7); near(n[2] / 1e3 - n[1] / 1e3, 0.9, 0.1);
  near(R.s1.dry / R.payload, 2.75, 0.1); assert.ok((m0 - R.s1.prop - R.s1.dry) / m0 < 0.25); near((R.s1.dry + R.s1.prop) / 1e3, 422, 0.5); assert.equal(R.s2.dry + R.s2.prop, 112500);
  says('stages', '22 t', '7.9 km/s', '11.6', '422 t', '3.9 km/s', '112 t', '7.7 km/s', '3.7 km/s', '0.9');
});

test('the numbers in the lessons on fuels, materials and heat, and on the engine page, follow from phys.js', () => {
  const ex = (k) => P.ve(R.s2.ispv * P.FUELS[k].isp) / 1e3, long = (k) => 1e5 / P.FUELS[k].rho / (Math.PI * R.d ** 2 / 4);
  near(ex('kerosene'), 3.4, 0.1); near(ex('methane'), 3.5, 0.11); near(ex('hydrogen'), 4.4, 0.05); near(long('kerosene'), 6, 0.5); near(long('methane'), 8, 0.5); near(long('hydrogen'), 18, 0.5);
  says('fuels', '4.4 km/s', '3.4 km/s', '6 m of our rocket', '18 m');
  near(P.wall(P.WALL.p, R.d, P.WALL.s) * 1e3, 2.2, 0.01); near(0.1 * R.d * 1e3 / 66, 7, 0.4); const tanks = P.KT * (R.s1.prop + R.s2.prop) / P.FUELS.kerosene.rho / 1e3; near(tanks, 18, 0.5); near(tanks * P.MATS.steel, 25, 0.5); near(tanks * P.MATS.carbon, 13, 0.5);
  says('light', '2.2 mm', '7 mm', '18 t', '25 t', '13 t');
  const v = P.round(2e5); near(P.BOIL / 1e6, 2.6, 0.05); near(P.heat(v) / P.BOIL, 12, 0.5); near(P.heat(v) / 1e6, 30, 0.5); near(P.heat(2800) / 1e6, 4, 0.1); near(P.heat(v) / P.heat(2800), 8, 0.4); near(v / 2800, 3, 0.25); says('heat', '7.8 km/s', '12 litres', '2.8 km/s', '4 megajoules', 'instead of 30');
  const e = JSON.stringify(K.ROCKETS.find((x) => x.id === 'motor')); near(R.s1.T0 / R.s1.n / 1e3, 1086, 0.5); near(R.s1.T0 / R.s1.n / P.G0 / 1e3, 110, 1); for (const x of ['1,086 kN', '110 tonnes', '393 kg', '9,800 kW']) assert.ok(e.includes(x), x);
});

test('the Nozzle lab: agrees with our engine, every goal can be reached, and none at the start', () => {
  near(P.bell(P.BELL.pad, 0).F, R.s1.T0 / R.s1.n, 500); near(P.bell(P.BELL.pad, 2e5).F, R.s1.Tv / R.s1.n, 500);
  for (let r = 4; r <= 150; r++) for (const h of [0, 5e3, 2e4, 8e4]) { const b = P.bell(r, h); assert.ok(b.F > 9e5 && b.F <= P.bestBell(h).F * 1.0001, `${r} at ${h}: ${b.F}`); }
  ctx.location.hash = '#nozzle'; const c = new K.Component(); c.renderVals(); K.NOZ_GOALS.forEach(([name, ok]) => { assert.ok(!ok(c.state.nz), name); let n = 0; for (let r = 4; r <= 150; r++) for (let h = 0; h <= 80; h++) if (ok({ r, h })) n++; assert.ok(n > 0, name); });
  ctx.location.hash = '';
});

test('the front page: every step and every lab leads to a page', () => {
  for (const x of [...K.PATH, ...K.LABS]) { const h = x.find((y) => typeof y === 'string' && y[0] === '#'); assert.ok(h, x.join()); ctx.location.hash = h; const c = new K.Component(); c.renderVals(); assert.ok(K.hashOf(c.state).startsWith(h), h + ' ' + K.hashOf(c.state)); } ctx.location.hash = '';
});

test('the calculators of all lessons give sensible answers over their whole range', () => {
  for (const l of ['en', 'tr', 'nl', 'de']) { K.setLang(l); for (const D of Object.values(K.DEEP)) { assert.ok(D.title()); const mid = Object.fromEntries(D.calc.map((c) => [c[0], c[5]])); for (const x of [...D.ex(), ...D.calc.flatMap((c) => [c[2], c[3], c[5]].flatMap((v) => D.res({ ...mid, [c[0]]: v })))]) assert.ok(x && !/NaN|Infinity|undefined|\{/.test(x), x); } }
  K.setLang('en'); const N = K.DEEP.nozzle.res;
  assert.match(N({ r: 15, h: 0 })[0], /Just right/); assert.match(N({ r: 90, h: 0 })[0], /breaks away/); assert.match(N({ r: 15, h: 40 })[0], /Too narrow/);
  assert.match(K.DEEP.equation.res({ v: 3, f: 540, e: 36 })[0], /Not enough/); assert.match(K.DEEP.stages.res({ s: 79, p: 8 })[0], /11\.6/);
});

test('the builder starts with exactly our rocket, and answers every choice', () => {
  const B = P.build(P.OURS); near(B.m0, m0, 0.01);
  for (const s of ['s1', 's2']) for (const k of Object.keys(B[s])) if (R[s][k] !== undefined) near(B[s][k], R[s][k], 1e-6 * R[s][k] + 1e-9);
  near(K.buildShapes(P.OURS, B).len, R.length, 0.5);
  const say = (o) => A.verdict({ ...P.OURS, ...o }).say;
  assert.equal(say({}), 'orbit'); assert.equal(say({ n: 4 }), 'heavy'); assert.equal(say({ n: 5 }), 'slow'); assert.equal(say({ stages: 1 }), 'short'); assert.equal(say({ pay: 40 }), 'short');
  let n = 0;
  for (const stages of [1, 2, 3]) for (const low in P.FUELS) for (const up in P.FUELS) for (const mat in P.MATS) for (const pay of [0.5, 20, 100]) for (const prop of [20, 508, 2000]) for (const e of [1, 7, 33]) {
    const o = { pay, prop, n: e, stages, low, up, mat }, R = P.build(o), sh = K.buildShapes(o, R), by = P.speed(R); n++;
    assert.ok(by.length === stages && by.every((x) => x > 0) && Number.isFinite(sh.len) && R.st.every((s) => s.dry > 0), JSON.stringify(o));
    if (n % 11 === 0) { const j = A.verdict(o); assert.ok(['heavy', 'slow', 'orbit', 'short'].includes(j.say) && j.need > 7000 && j.need < 5e4, JSON.stringify(o) + j.need); } // each verdict is a set of trial flights, so every eleventh
    assert.equal(K.buildHash(K.readBuild(K.buildHash(o))), K.buildHash(o));
  }
  assert.equal(n, 3 ** 7); for (const h of ['', '1', '8-508-7-2-kerosene-kerosene-gold', '8-509-7-2-kerosene-kerosene-steel', '-1-508-7-2-kerosene-kerosene-steel', 'x-508-7-2-kerosene-kerosene-steel', '--------']) assert.equal(K.readBuild(h), null, h);
});

test('every goal of the builder can be reached, and our rocket does not reach any yet', () => {
  const make = [{ pay: 20 }, { prop: 160, n: 3, stages: 3, low: 'hydrogen', up: 'hydrogen', mat: 'carbon', pay: 8 }, { stages: 1, pay: 1, low: 'hydrogen', mat: 'carbon' }]; make[1].prop = 120;
  K.GOALS.forEach(([name, ok], i) => { const o = { ...P.OURS, ...make[i] }, j = A.verdict(o); assert.ok(K.readBuild(K.buildHash(o)), 'can be set'); assert.ok(j.say === 'orbit' && ok(o, j), name); assert.ok(!ok(P.OURS, A.verdict(P.OURS)), name); });
});

test('the tanks hold the fuel, and drawing, text and physics agree on length', () => {
  const area = Math.PI * (R.d / 2 - 0.01) ** 2, rho = [810, 1141];   // a real wall is under 1 cm (the drawings show it thicker, to be seen); kg/m3: kerosene, liquid oxygen
  for (const s of [R.s1, R.s2]) { const room = s.tank.reduce((a, [x, y], i) => a + (y - x) * area * rho[i], 0); assert.ok(room > s.prop * 1.05, `${room} against ${s.prop}`); }
  assert.ok(K.ROCKETS[0].facts.some((f) => f[1] === R.length + ' m') && K.ROCKETS[0].facts.some((f) => f[1] === R.d + ' m'));
});

test('go deeper: the calculator agrees with the lesson', () => {
  K.setLang('en');
  const D = K.DEEP.push, ex = D.ex().join(' | ');
  for (const s of ['2,748 kg/s', '2,765 m/s', '7,600 kN', '5,338 kN', '4.2 m/s', '6.7 seconds']) assert.ok(ex.includes(s), s + ' in ' + ex);
  assert.match(D.res({ q: 2.75, v: 2.75, m: 540 })[0], /lifts off/); assert.match(D.res({ q: 0.5, v: 1.5, m: 540 })[0], /stays on the pad/);
  K.setLang('de'); assert.ok(D.ex().join('').includes('9,81') && !D.ex().join('').includes('9.81')); K.setLang('en');
});

test('parts: every number has a name, a text and a place', () => {
  for (const r of K.ROCKETS) {
    assert.equal(r.list.length, r.text.length); const seen = new Set();
    for (const v of Object.values(r.views)) for (const z of v.spots) { seen.add(z[0]); assert.ok(z[0] >= 1 && z[0] <= r.list.length); }
    assert.equal(seen.size, r.list.length, 'parts without a place in any drawing');
  }
});

test('lessons: questions, words and sources are complete', () => {
  const words = new Set(K.GLOSS.map((g) => g[0]));
  for (const l of K.LESSONS) {
    assert.ok(l.steps.length >= 4 && l.questions.length >= 3 && l.sources.length >= 2 && l.eqs.length && K.DEEP[l.id]);
    for (const x of l.questions) { assert.ok(x.a[x.c] && x.why); assert.equal(new Set(x.a).size, x.a.length); }
    for (const w of l.words) assert.ok(words.has(w), w);
    for (const s of l.sources) assert.match(s[1], /^https:\/\//);
  }
  assert.equal(words.size, K.GLOSS.length);
});

test('the quiz has ten questions with four or three different answers, one of them right', () => {
  for (let i = 0; i < 200; i++) { const z = K.makeQuiz(); assert.equal(z.length, 10); for (const x of z) { assert.ok(x.a.includes(x.right)); assert.equal(new Set(x.a).size, x.a.length); } }
});

test('every page can be worked out in every language, and links lead back to the same place', () => {
  const places = ['', '#learn', '#learn/push/3', '#learn/engine/1', '#learn/nozzle/6', '#learn/equation/2', '#learn/stages/5', '#learn/climb/3', '#learn/fall/1', '#learn/orbits/4', '#learn/change/6', '#learn/fuels/4', '#learn/light/2', '#learn/heat/6', '#nozzle', '#orbit', '#orbit/push', '#build', '#build/20-1200-15-3-hydrogen-methane-steel', '#build/1-508-7-1-hydrogen-kerosene-carbon', '#history', '#agencies', ...K.AGENCIES.map((x) => '#agencies/' + x[0]), ...K.PROGS.map((x) => '#agencies/' + x[0]), '#rockets/world/falconh/starship', ...K.EXERCISES.map((x) => '#space/' + x[0]), '#space/own/20-1200-15-3-hydrogen-methane-steel', '#glossary', '#glossary/thrust', '#quiz', '#about', ...K.ROCKETS.flatMap((r) => K.viewsOf(r).map((v) => `#rockets/${r.id}/${v[0]}/5`)), ...K.HISTORY.map((h) => '#history/' + h[0])];
  for (const l of ['en', 'tr', 'nl', 'de']) { K.setLang(l); for (const h of places) { ctx.location.hash = h; const c = new K.Component(); c.renderVals(); assert.equal(K.hashOf(c.state), h); } }
  for (const h of ['#rockets', '#rockets/world', '#rockets/world/x/y', '#rockets/x/y/99', '#rockets/v2/apart/99', '#history/nothing', '#agencies/nothing', '#learn/nothing', '#learn/push/77', '#build/a-b', '#build/', '#space/nothing', '#space/own/a-b', '#<b>']) { ctx.location.hash = h; new K.Component().renderVals(); }
  ctx.location.hash = ''; K.setLang('en');
});

test('translations are complete, keep the {holes} and the numbers', () => {
  const tsv = (l) => Object.fromEntries(read(`tools/i18n/${l}.tsv`).split('\n').filter((x) => x && x[0] !== '#').map((x) => x.split('\t')));
  const en = tsv('en'), holes = (s) => (s.match(/\{\w+\}/g) || []).sort().join(), nums = (s) => (s.match(/\d[\d.,]*\d|\d/g) || []).map((x) => x.replace(/[.,]/g, '')).sort().join();
  for (const l of ['tr', 'nl', 'de']) { const d = tsv(l); for (const k in en) { assert.ok(d[k], `${l} lacks: ${en[k]}`); assert.equal(holes(d[k]), holes(en[k]), l + ': ' + d[k]); assert.equal(nums(d[k]), nums(en[k]), l + ': ' + d[k]); } }
});

test('3D model: size, triangles, numbers', () => {
  const w = {}; for (const f of ['core', 'rockets', 'classics', 'motor', 'station', 'lander']) new Function('window', read(`models/${f}.js`))(w);
  const C = w.RK3D.core(); C.add(w.RK3D.rockets); C.add(w.RK3D.classics); C.add(w.RK3D.motor); C.add(w.RK3D.station); C.add(w.RK3D.lander);
  for (const r of K.ROCKETS) {
    let M, ms = 1e9; for (let i = 0; i < 3 && ms >= 400; i++) { const t0 = performance.now(); M = C.test.model(r.id); ms = Math.min(ms, performance.now() - t0); } // best of three: other programs may be busy
    const tri = M.polys.reduce((s, x) => s + x.p.length - 2, 0);
    assert.ok(tri <= 40000, tri + ' triangles'); assert.ok(ms < 400, ms + ' ms');
    assert.equal(Object.keys(M.anch).length, r.list.length); assert.equal(M.maxPeel, { motor: 1, capsule: 2, station: 1, lander: 1 }[r.id] || K.PEEL.length - 1); assert.equal(K.H3D.peelMax(r.id), M.maxPeel);
    let lo = 1e9, hi = -1e9; for (const x of M.polys) for (const p of x.p) { assert.ok(p.every(Number.isFinite)); lo = Math.min(lo, p[1]); hi = Math.max(hi, p[1]); }
    if (r.id !== 'motor' && r.id !== 'station' && r.id !== 'lander') { const size = { reusable: [4, R.length], v2: [15.6, 14], saturn: [2.06, 110.6], soyuz: [4.55, 49.5], falcon: [3.25, 70], heavy: [3.25, 70], starship: [1.835, 124], capsule: [13, 8.42] }[r.id]; near((hi - lo) / size[0], size[1], 0.13); }
    const parts = new Set(M.polys.map((x) => x.n0)); r.list.forEach((n, i) => assert.ok(parts.has(i + 1), n));
  }
});

test('history: in order, with a picture, a source and a link that works', () => {
  const d = read('draw/history.js') + read('draw/agencies.js'), ids = K.HISTORY.map((h) => h[0]), year = K.HISTORY.map((h) => h[3]); assert.ok(ids.length >= 25); assert.equal(new Set(ids).size, ids.length); assert.deepEqual([...year], [...year].sort((a, b) => a - b));
  assert.deepEqual([...new Set(K.HISTORY.map((h) => h[1]))], [...K.ERAS.map((e) => e[0])]);
  for (const [id, , shown, y, title, text, , to, src] of K.HISTORY) {
    assert.ok(d.includes(`"${K.shotOf(id)}"`), id + ' has no picture'); assert.ok(title && text && src.length); for (const s of src) assert.match(s[1], /^https:\/\//);
    if (/^\d+$/.test(shown)) assert.equal(+shown, y); for (const m of text.matchAll(/\bOn \d+ \w+ (\d{4})/g)) assert.equal(+m[1], y, id);
    if (to) { const [kind, x] = to.split('/'); assert.ok((kind === 'learn' ? K.LESSONS : K.ROCKETS).some((q) => q.id === x), to); }
  }
  for (const c of K.CALM) assert.ok(ids.includes(c), c); for (const r of K.ROCKETS) if (r.story) { assert.ok(ids.includes(r.story.split('/')[1])); assert.ok(r.sources.length >= 2); }
});

test('read to me: every moment is recorded in every language, and no text leaves the device', () => {
  const run = (code) => vm.runInContext(code, ctx), was = run('LANG'); let size = 0;
  for (const l of ['en', 'tr', 'nl', 'de']) {
    run(`LANG = '${l}'`); const used = new Set();
    for (const h of K.HISTORY) { const L = run(`READ.clips(talk(HISTORY.find((x) => x[0] === '${h[0]}'), t), LANG)`); assert.ok(L && L.length === (h[6] ? 3 : 2), `${h[0]} is not recorded in ${l}: tools/voice.mjs`); for (const f of L) { const g = f.slice(f.indexOf('voice/')), n = fs.statSync(new URL(g, root)).size; assert.ok(n > 15e3, g); size += n; used.add(g.split('/')[2]); } }
    assert.deepEqual(fs.readdirSync(new URL(`voice/${l}/`, root)).filter((f) => !used.has(f) && f[0] !== '.'), [], 'recordings of texts that are gone');
  }
  run(`LANG = '${was}'`); console.log(`recordings ${(size / 1e6).toFixed(0)} MB`);
  const pick = (list, l) => { ctx.vs = list; return run(`READ.pick(vs, '${l}')`); }, far = { name: 'Far', lang: 'tr-TR', localService: false, default: true }, near2 = { name: 'Near', lang: 'tr-TR', localService: true };
  assert.equal(pick([far], 'tr'), null); assert.equal(pick([far, near2], 'tr'), near2); assert.equal(pick([near2], 'de'), null);
  assert.ok(read('sw.js').includes("/voice/")); assert.ok(!/elevenlabs/i.test(logic));
});

test('read to me: reads the parts in order, and stops when told to', () => {
  const run = (code) => vm.runInContext(code, ctx), T0 = ctx.setTimeout, C0 = ctx.clearTimeout; let el, ends = [];
  ctx.Audio = class { constructor() { el = this; this.log = []; } play() { this.log.push(this.src); return Promise.resolve(); } pause() { this.off = true; } }; ctx.setTimeout = (f) => { f(); return 1; }; ctx.clearTimeout = () => {}; ctx.told = (bad) => ends.push(bad);
  run('READ.el = null; READ.play(talk(HISTORY.find((x) => x[6]), t), told)'); el.onended(); el.onended(); assert.deepEqual(ends, []); el.onended(); assert.deepEqual(ends, [false]); assert.equal(new Set(el.log).size, 3);
  run('READ.play(talk(HISTORY[0], t), told); READ.stop()'); const n = el.log.length; el.onended(); assert.ok(el.off); assert.equal(el.log.length, n); assert.deepEqual(ends, [false]);
  run('READ.play(talk(HISTORY[0], t), told)'); el.onerror(); assert.deepEqual(ends, [false, true]);   // no file and no voice on the device: it says so, and Play stops
  run('READ.el = null'); delete ctx.Audio; ctx.setTimeout = T0; ctx.clearTimeout = C0;
});

test('agencies: every picture, rocket, moment and link exists, and the bars never overlap', () => {
  const box = { window: {} }; vm.runInNewContext((read('draw/history.js') + ';' + read('draw/agencies.js')).replaceAll('window.RK_DRAW', 'globalThis.RK_DRAW'), box); const D = box.RK_DRAW, css = read('design/project/Main.dc.html');
  const page = (to) => { const [a, b, c, d] = to.split('/'); assert.ok(a === 'history' ? K.HISTORY.some((h) => h[0] === b) : b === 'world' ? K.wone(c) && K.wone(d) : K.ROCKETS.some((q) => q.id === b), to); };
  const ids = [...K.AGENCIES, ...K.PROGS].map((x) => x[0]); assert.equal(new Set(ids).size, ids.length);
  for (const [id, , , , , points, rockets, moments, first, src] of K.AGENCIES) { assert.ok(points.length >= 3 && src.length); for (const q of rockets.split(' ')) assert.ok(K.wone(q), q); for (const h of moments.split(' ')) page('history/' + h); assert.equal(K.PROGS.find((p) => p[0] === first)[1], id); for (const s of src) assert.match(s[1], /^https:\/\//); }
  for (const [id, who, , from, to, , draw, text, more] of K.PROGS) { assert.ok(K.AGENCIES.some((a) => a[0] === who) && D[draw] && text, id); assert.ok(from >= 1957 && (!to || to >= from) && to <= 2026, id); if (more) page(more); }
  for (const m of K.MORE) { assert.match(m[5][1], /^https:\/\//); if (m[4]) page(m[4]); }
  for (const [k, v] of Object.entries(D)) if (k.startsWith('agencies-')) { assert.ok(K.PROGS.some((p) => p[6] === k), k + ' is never shown'); for (const i of v.matchAll(/(?:url\(#|href="#)(h[A-Z]\w*)/g)) assert.ok(D['history-tones'].includes(`id="${i[1]}"`), k + ' lacks ' + i[1]); for (const m of v.matchAll(/class="h-(\w+)"/g)) assert.ok(css.includes(`.shot .h-${m[1]}{`), m[1]); }
  for (const l of ['en', 'tr', 'nl', 'de']) for (const k of [12, 14.8]) { K.setLang(l); for (const a of K.AGENCIES) { const R = K.lanes(a[0], k).rows; for (const p of R) for (const q of R) if (p !== q && p.r === q.r) assert.ok(p.x + p.b <= q.x || q.x + q.b <= p.x, p.p[0] + ' ' + q.p[0]); } } K.setLang('en');
});

test('history: every movement has a style, every shade exists, and the calm scenes stay calm', () => {
  const box = { window: {} }; vm.runInNewContext(read('draw/history.js').replaceAll('window.RK_DRAW', 'globalThis.RK_DRAW'), box); const D = box.RK_DRAW, css = read('design/project/Main.dc.html'), all = Object.entries(D), quiet = ['glow', 'tw', 'turn', 'wave', 'float'];
  const ids = new Set(all.flatMap(([, v]) => [...v.matchAll(/ id="(\w+)"/g)].map((m) => m[1]))), world = new Set([...read('draw/world.js').matchAll(/id=\\"(\w+)\\"/g)].map((m) => m[1]));
  assert.ok(css.includes('<sc-draw name="history-tones">') && css.includes('prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important'));
  for (const [k, v] of all) {
    for (const m of v.matchAll(/(?:url\(#|href="#)(\w+)/g)) assert.ok(ids.has(m[1]) || world.has(m[1]), k + ' misses ' + m[1]);
    for (const m of v.matchAll(/class="h-(\w+)"/g)) { assert.ok(css.includes(`.shot .h-${m[1]}{`) || css.includes(`.shot .h-${m[1]},`), k + ': no style for h-' + m[1]); if (K.CALM.includes(k.slice(8)) && k !== 'history-lagari') assert.ok(quiet.includes(m[1]), k + ' should be calm'); }
  }
});
test('the V-2 is named as a weapon built by prisoners, on its page and in the history', () => {
  for (const x of [K.ROCKETS.find((r) => r.id === 'v2').intro, K.HISTORY.find((h) => h[0] === 'v2').slice(4, 6).join(' ')]) assert.match(x, /weapon[\s\S]*Prisoners/);
});

test('real rockets: sizes in facts, scale picture and drawings agree', () => {
  const fact = (id, name) => K.ROCKETS.find((r) => r.id === id).facts.find((f) => f[0] === name)[1];
  for (const [id, len] of [['v2', '14 m'], ['saturn', '111 m'], ['soyuz', '49.5 m']]) { assert.equal(fact(id, 'Length'), len); near(K.WORLD.find((w) => w[0] === id)[4], parseFloat(len), 0.5); }
  assert.equal(fact('falcon', 'Length'), '70 m'); assert.equal(K.WORLD.find((w) => w[0] === 'reusable')[4], R.length); assert.equal(fact('heavy', 'Length'), '70 m'); assert.equal(fact('starship', 'Length'), '124 m'); near(27 * 845, 22800, 100); near(22800 / 9.80665, 2300, 40); near(8240 * 9.80665, 80800, 100); near(3650 + 1600 + 100, 5000, 400); near(4 * 838.5 + 792.4, 4150, 10); near(25 * 9.80665, 245, 1);
});

test('quiz: a question never gives its own answer away, and leaves deaths and weapons out of the race for years', () => {
  assert.ok(K.tells('Boosters', 'Four boosters, each')); assert.ok(!K.tells('Fairing', 'A shell'));
  const calm = new Set(K.HISTORY.filter((h) => K.CALM.includes(h[0])).map((h) => h[4])), by = Object.fromEntries(K.HISTORY.map((h) => [h[4], h[3]]));
  for (let i = 0; i < 200; i++) { const z = K.makeQuiz(), old = z.filter((x) => x.years); assert.equal(old.length, 2); for (const x of old) { assert.ok(x.a.every((a) => !calm.has(a))); assert.equal(by[x.right], Math.min(...x.a.map((a) => by[a]))); } }
});

test('compressed sizes stay within the limits of the plan', () => {
  const kb = (...f) => f.reduce((s, x) => s + gz(x), 0) / 1024;
  const first = kb('index.html', 'app.js', 'dc-runtime.js', 'draw/reusable.js') + ['fonts/archivo-latin.woff2', 'fonts/inter-latin.woff2', 'pics/hero.webp'].reduce((s, f) => s + fs.statSync(new URL(f, root)).size, 0) / 1024;
  console.log(`first visit ${first.toFixed(0)} kB; German ${kb('lang/de.js').toFixed(0)} kB; rockets ${K.ROCKETS.map((q) => kb(`draw/${q.id}.js`).toFixed(0)).join('/')} kB; history ${kb('draw/history.js').toFixed(0)} kB; lessons ${K.LESSONS.map((l) => kb(`draw/${l.id}.js`).toFixed(0)).join('/')} kB; 3D ${kb('models/core.js', 'models/rockets.js').toFixed(0)} + ${kb('models/classics.js').toFixed(0)} kB`);
  const small = (n) => fs.statSync(new URL(`pics/${n}.webp`, root)).size / 1024, cards = [...K.LESSONS.map((l) => 'lesson-' + l.id), ...K.EXERCISES.map((x) => 'fly-' + x[0]), 'page-build', 'page-nozzle', 'page-orbit', 'page-rockets']; let all = 0; for (const n of cards) { const z = small(n); all += z; assert.ok(z < 20, `${n} ${z}`); } assert.ok(all < 250, `all pictures ${all}`); // every card has its picture
  assert.ok(first < 350); for (const l of ['tr', 'nl', 'de']) assert.ok(kb(`lang/${l}.js`) < 120); for (const f of [...K.ROCKETS.map((q) => q.id), 'history', 'agencies', 'world']) assert.ok(kb(`draw/${f}.js`) < 25, f); for (const l of K.LESSONS) assert.ok(kb(`draw/${l.id}.js`) < 35, l.id);
});

test('bare numbers in the drawings follow the language', () => {
  const T = (l, x) => { K.setLang(l); const y = ctx.RK_T(x); K.setLang('en'); return y; };
  assert.deepEqual(['en', 'tr', 'nl', 'de'].map((l) => T(l, '1.5%')), ['1.5%', '%1,5', '1,5%', '1,5 %']); assert.deepEqual(['en', 'tr', 'nl', 'de'].map((l) => T(l, '+3.7')), ['+3.7', '+3,7', '+3,7', '+3,7']); assert.equal(T('de', '93%'), '93 %'); assert.equal(T('de', '7'), '7');
});

test('the exercises: a lesson behind each, and the game stays small', () => {
  assert.equal(K.EXERCISES.length, 10); for (const x of K.EXERCISES) assert.ok(K.LESSONS.some((l) => l.id === x[3]), x[0]);
  const file = main.match(/GAME_FILE = '(game\/launch\.js)\?v=\w+'/)[1]; assert.ok(gz(file) + gz('models/core.js') + gz('models/rockets.js') < 120e3);
});

test('rockets of the world: complete, sourced, drawn, and linked to pages that exist', () => {
  const d = read('draw/world.js'), W = K.WORLD, ids = W.map((w) => w[0]); assert.ok(W.length > 50); assert.equal(new Set(ids).size, ids.length);
  for (const [id, name, land, region, h, w, kg, y0, y1, marks, page, text, src] of W) {
    assert.ok(d.includes(`"world-${id}"`), id + ' has no drawing'); assert.ok(name && text && (land || id === 'reusable'), id); assert.ok(['us', 'su', 'eu', 'as', ''].includes(region), id); assert.ok(h > 0 && w > 0 && kg >= 0, id); assert.ok(!y1 || (y1 >= y0 && y1 <= 2026), id); assert.match(marks, /^[pxr]*$/);
    if (id === 'reusable') assert.ok(!src); else { assert.ok(y0 >= 1926 && y0 <= 2026, id); assert.match(src[1], /^https:\/\//); }
    if (page) { const [a, b] = page.split('/'); assert.ok(a === 'history' ? K.HISTORY.some((q) => q[0] === b) : K.ROCKETS.some((q) => q.id === b), page); }
  }
  assert.deepEqual([...W.filter((w) => w[9].includes('x')).map((w) => w[1])].sort(), ['Falcon 1', 'Falcon 9', 'Falcon Heavy', 'Starship']);
});

test('rockets of the world: every order and every filter gives a page', () => {
  for (let i = 0; i < K.WSORT.length; i++) for (let j = 0; j < K.WSHOW.length; j++) for (let k = 0; k < K.WLAND.length; k++) { ctx.location.hash = '#rockets/world'; const c = new K.Component(); Object.assign(c.state, { view: 'world', wsort: K.WSORT[i][0], wshow: K.WSHOW[j][0], wland: K.WLAND[k][0] }); const v = c.renderVals(); assert.ok(v.W && !JSON.stringify(v.W).includes('undefined')); }
});

test('timeline: the field shows the rockets of that year, and only those', () => {
  const at = (y) => K.inYear(y).map((w) => w.id);
  assert.equal(at(1232).length, 0); assert.ok(at(1969).includes('saturn') && !at(1969).includes('falcon9')); assert.ok(!at(1981).includes('saturn')); assert.ok(at(2026).includes('starship') && !at(2026).includes('shuttle') && !at(2026).includes('reusable'));
});
test('timeline: one bar for every moment and year, in order, and the lens keeps that order', () => {
  const m = K.TICKS.filter((z) => z.m >= 0).map((z) => z.m); assert.deepEqual([...m], [...K.HISTORY.map((_, i) => i)]);
  for (let y = 1900; y <= K.HISTORY.at(-1)[3]; y++) assert.ok(K.TICKS.some((z) => z.y === y), y + ' has no bar');
  for (const z of K.TICKS) { assert.equal(z.n, K.inYear(z.y).length); if (z.m >= 0) assert.equal(z.y, K.HISTORY[z.m][3]); }
  for (let i = 1; i < K.TICKS.length; i++) assert.ok(K.TICKS[i].x > K.TICKS[i - 1].x && K.TICKS[i].y >= K.TICKS[i - 1].y);
  for (const W of [290, 1150]) for (const c of [0, 3, W * 0.4, W]) for (const k of [2.6, 4.5]) {
    const X = K.TICKS.map((z) => K.lens(z.x * W, c, Math.max(110, W * 0.2), k, W)); let before = -1e-6; for (const [x, g] of X) { assert.ok(x >= before && x >= 0 && x <= W && g > 0); before = x; }
    assert.ok(Math.abs(K.lens(c, c, 110, k, W)[0] - c) < 1e-9);
  }
});
test('the game page opens on Lift off, and every "Why?" in a flight has its lesson', () => {
  ctx.location.hash = '#space'; const s = K.parseHash(); assert.equal(s.view, 'fly'); assert.equal(s.ex, 'lift'); ctx.location.hash = '';
  const src = read('tools/game/launch.js'), i = src.indexOf('NOTES = {'), body = src.slice(i, src.indexOf('\n  };', i)), found = [...body.matchAll(/, '(\w+)', (\d)\]/g)];
  assert.ok(found.length >= 30); for (const [, id, n] of found) { const L = K.LESSONS.find((l) => l.id === id); assert.ok(L && L.steps[n - 1], id + ' ' + n); }
  for (const [ex] of K.EXERCISES) assert.match(body, new RegExp(`\\n    ${ex}: \\[`));
});
test('the page leaves the timeline and the game alone when it draws itself again', () => {
  const r = read('dc-runtime.js'), skip = r.indexOf("indexOf('rk-') === 0) continue"), patch = r.indexOf('patchAttrs(a, b);', r.indexOf('function patchChildren')); assert.ok(skip > 0 && skip < patch); // or the arrow keys stop working
});
