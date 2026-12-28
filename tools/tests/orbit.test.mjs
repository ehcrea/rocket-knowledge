// The orbit formulas of phys.js against other ways to work out the same thing.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';

const read = (f) => fs.readFileSync(new URL('../../' + f, import.meta.url), 'utf8');
const P = new Function(read('tools/phys.js') + ';return PHYS')(), near = (a, b, tol, m) => assert.ok(Math.abs(a - b) <= tol, `${m || ''} ${a} is not within ${tol} of ${b}`);
const small = (s, T, dt = 1) => { // many small steps (Runge-Kutta), knowing nothing about ellipses
  const f = (q) => { const g = -P.MU / Math.hypot(q[0], q[1]) ** 3; return [q[2], q[3], g * q[0], g * q[1]]; }, add = (q, k, h) => q.map((x, i) => x + k[i] * h); let q = [s.x, s.y, s.vx, s.vy];
  for (let n = Math.round(T / dt); n > 0; n--) { const a = f(q), b = f(add(q, a, dt / 2)), c = f(add(q, b, dt / 2)), d = f(add(q, c, dt)); q = q.map((x, i) => x + dt / 6 * (a[i] + 2 * b[i] + 2 * c[i] + d[i])); }
  return q;
};
const starts = [P.ring(4e5), P.ring(2e5, 9000), P.ring(2e5, 7000), P.ring(2e5, P.away(2e5)), P.ring(2e5, 12500), { x: 7e6, y: 2e6, vx: 3000, vy: -7500 }];

test('coast: the same place as after many small steps, on every kind of path', () => {
  for (const s of starts) for (const T of [60, 1500, 5000]) { const a = P.coast(s, T), b = small(s, T); near(Math.hypot(a.x - b[0], a.y - b[1]), 0, 5); near(Math.hypot(a.vx - b[2], a.vy - b[3]), 0, 0.01); }
});

test('coast: energy and shape stay the same, and after one turn it is back', () => {
  for (const s of starts) { const o = P.orbit(s); let q = s; for (let i = 0; i < 400; i++) q = P.coast(q, 37); const z = P.orbit(q); near(z.low, o.low, 1); near(z.e, o.e, 1e-7); if (Number.isFinite(o.T)) { const b = P.coast(s, o.T); near(Math.hypot(b.x - s.x, b.y - s.y), 0, 1); } }
});

test('orbit: known orbits come out right', () => {
  near(P.period(P.RE + 4e5) / 60, 92.4, 0.1); near(P.round(35786e3), 3075, 2); near(P.period(P.RE + 35786e3), P.DAY, 30); near(P.period(P.RE + 20200e3) / 3600, 12, 0.05);
  const h = P.hop(2e5, 35786e3), a = P.push(P.ring(2e5), h.first), top = P.coast(a, h.t), b = P.orbit(P.push(top, h.second)); near(P.orbit(a).high, 35786e3, 10); near(b.low, 35786e3, 10); near(b.high, 35786e3, 10);
  assert.equal(P.orbit(P.ring(2e5, P.away(2e5) + 1)).high, Infinity); near(P.orbit(P.ring(2e5, 9000)).dir, 0, 1e-6); near(Math.abs(P.orbit(P.ring(2e5, 7000)).dir), Math.PI, 1e-6);
});

test('the air: close to the standard atmosphere of the launch', () => {
  const A = new Function('PHYS', read('tools/game/ascent.js') + ';return ASCENT')(P); for (let h = 0; h <= 30000; h += 1000) near(P.dense(h) / A.air(h).rho, 1, 0.1, h);
});
