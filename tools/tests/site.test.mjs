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
vm.runInContext(logic + ';globalThis.K = { PHYS, ROCKETS, LESSONS, GLOSS, DEEP, VIEWS, PEEL, TABS, Component, H3D, makeQuiz, parseHash, hashOf, setLang: (l) => { LANG = l; } };', ctx);
const K = ctx.K, P = K.PHYS, R = P.ROCKET, m0 = P.launchMass(R), q = P.flow(R.s1.T0, R.s1.isp0);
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
  for (let i = 1; i <= K.LESSONS[0].steps.length; i++) assert.equal(d.split(`class=\\"sc s${i}\\"`).length, 3, 'step ' + i + ', wide and upright');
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
  const places = ['', '#learn', '#learn/push/3', '#history', '#space', '#glossary', '#glossary/thrust', '#quiz', '#about', ...K.VIEWS.map((v) => `#rockets/reusable/${v[0]}/5`)];
  for (const l of ['en', 'tr', 'nl', 'de']) { K.setLang(l); for (const h of places) { ctx.location.hash = h; const c = new K.Component(); c.renderVals(); assert.equal(K.hashOf(c.state), h); } }
  for (const h of ['#rockets', '#rockets/x/y/99', '#learn/nothing', '#learn/push/77', '#<b>']) { ctx.location.hash = h; new K.Component().renderVals(); }
  ctx.location.hash = ''; K.setLang('en');
});

test('translations are complete, keep the {holes} and the numbers', () => {
  const tsv = (l) => Object.fromEntries(read(`tools/i18n/${l}.tsv`).split('\n').filter((x) => x && x[0] !== '#').map((x) => x.split('\t')));
  const en = tsv('en'), holes = (s) => (s.match(/\{\w+\}/g) || []).sort().join(), nums = (s) => (s.match(/\d[\d.,]*\d|\d/g) || []).map((x) => x.replace(/[.,]/g, '')).sort().join();
  for (const l of ['tr', 'nl', 'de']) { const d = tsv(l); for (const k in en) { assert.ok(d[k], `${l} lacks: ${en[k]}`); assert.equal(holes(d[k]), holes(en[k]), l + ': ' + d[k]); assert.equal(nums(d[k]), nums(en[k]), l + ': ' + d[k]); } }
});

test('3D model: size, triangles, numbers', () => {
  const w = {}; for (const f of ['core', 'rockets']) new Function('window', read(`models/${f}.js`))(w);
  const C = w.RK3D.core(); C.add(w.RK3D.rockets);
  for (const r of K.ROCKETS) {
    const t0 = performance.now(), M = C.test.model(r.id), ms = performance.now() - t0, tri = M.polys.reduce((s, x) => s + x.p.length - 2, 0);
    assert.ok(tri <= 40000, tri + ' triangles'); assert.ok(ms < 400, ms + ' ms');
    assert.equal(Object.keys(M.anch).length, r.list.length); assert.equal(M.maxPeel, K.PEEL.length - 1); assert.equal(K.H3D.peelMax(r.id), M.maxPeel);
    let lo = 1e9, hi = -1e9; for (const x of M.polys) for (const p of x.p) { assert.ok(p.every(Number.isFinite)); lo = Math.min(lo, p[1]); hi = Math.max(hi, p[1]); }
    near((hi - lo) / 4, R.length, 0.01);
    const parts = new Set(M.polys.map((x) => x.n0)); r.list.forEach((n, i) => assert.ok(parts.has(i + 1), n));
  }
});

test('compressed sizes stay within the limits of the plan', () => {
  const kb = (...f) => f.reduce((s, x) => s + gz(x), 0) / 1024;
  const first = kb('index.html', 'app.js', 'dc-runtime.js', 'draw/reusable.js') + ['fonts/archivo-latin.woff2', 'fonts/inter-latin.woff2'].reduce((s, f) => s + fs.statSync(new URL(f, root)).size, 0) / 1024;
  console.log(`first visit ${first.toFixed(0)} kB; German ${kb('lang/de.js').toFixed(0)} kB; rocket ${kb('draw/reusable.js').toFixed(0)} kB; lesson ${kb('draw/push.js').toFixed(0)} kB; 3D ${kb('models/core.js', 'models/rockets.js').toFixed(0)} kB`);
  assert.ok(first < 350); for (const l of ['tr', 'nl', 'de']) assert.ok(kb(`lang/${l}.js`) < 120); assert.ok(kb('draw/reusable.js') < 25); assert.ok(kb('draw/push.js') < 35);
});
