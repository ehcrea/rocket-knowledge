// One engine of our first stage in 3D. In metres: z up from the end of the nozzle, x and y across. The same metres and part numbers as tools/drawings/motor.py.
(window.RK3D = window.RK3D || {}).motor = (K) => {
  const { yard, METAL, steps } = K, TAU = 2 * Math.PI, EYE = 0.72, O = [0, 0, 0], k = 104;
  const STEEL = '#A9B4BA', BRONZE = '#B9784F', LOX = '#A9D3E6', FUEL = '#E3A95B', DARK = '#4F5C66', HOT = '#F08A3C';
  const at = (r, a, z) => [r * Math.cos(a), r * Math.sin(a), z], facing = (a) => Math.cos(a - EYE) > Math.cos(TAU / 6.2), e = (r, z, d) => at(r, EYE + (d || 0), z);
  const WALL = [[0, 0.52], [0.15, 0.495], [0.3, 0.46], [0.45, 0.41], [0.6, 0.35], [0.75, 0.285], [0.9, 0.22], [1.0, 0.176], [1.07, 0.15], [1.15, 0.134], [1.24, 0.16], [1.3, 0.19], [1.36, 0.21], [1.75, 0.21]];
  function motor() {
    // how far each part moves when the engine is spread apart: along the pumps' side, then up
    const SA = EYE + TAU / 4, side = (d, z) => [d * Math.cos(SA), d * Math.sin(SA), z];
    const EX = { 1: [0, 0, 1.0], 2: [0, 0, 1.0], 11: [0, 0, 0.62], 12: [0, 0, 0.4], 13: [0, 0, 0.16], 3: side(0.5, 0.75), 4: side(0.6, 0.75), 6: side(0.55, 0.4), 5: side(0.55, 0.12), 7: side(0.55, -0.12), 8: side(1.0, 0.05), 9: side(0.55, -0.4), 10: side(0.3, 0.35) };
    const S = yard(0, k, EX), { A, turned, rod } = S, pipe = (p, r, o, R, sg) => S.pipe(p, r, o, R, sg, true), mt = METAL, P = (r, d, z) => at(r, SA + (d || 0), z), px = P(0.66, 0, 0);
    // a sleeve whose front half opens
    const sleeve = (pts, n, co, ci, dr, sm) => { for (let i = 1; i < pts.length; i++) for (let j = 0; j < 44; j++) { const a = j / 44 * TAU, b = (j + 1) / 44 * TAU, [z0, r0] = pts[i - 1], [z1, r1] = pts[i]; A([at(r0 + dr, a, z0), at(r0 + dr, b, z0), at(r1 + dr, b, z1), at(r1 + dr, a, z1)], { n, co, ci, mt, nl: true, sm, cut: true, skin: true, ref: [0, 0, (z0 + z1) / 2], tag: facing((a + b) / 2) ? 1 : 0 }); } };
    const some = (a, b) => WALL.filter(([z]) => z >= a && z <= b);
    sleeve(some(0, 1.07), 16, BRONZE, '#7A4A32', 0.034, 'n'); sleeve(some(1.07, 1.24), 14, '#C98A5E', '#D9622E', 0.034, 'n'); sleeve(some(1.24, 1.75), 13, BRONZE, '#D9622E', 0.034, 'n');
    // the channels in the wall, seen where it is cut open
    const EDGE = TAU / 6.2; for (const s of [1, -1]) for (let i = 1; i < WALL.length; i++) { const a = EYE + s * EDGE, [z0, r0] = WALL[i - 1], [z1, r1] = WALL[i]; A([at(r0 + 0.004, a, z0), at(r0 + 0.03, a, z0), at(r1 + 0.03, a, z1), at(r1 + 0.004, a, z1)], { n: 15, co: FUEL, ci: FUEL, nl: true }); }
    for (let i = 0; i < 40; i++) { const a = EYE + EDGE + (i + 0.5) / 40 * (TAU - 2 * EDGE), q = some(0.06, 1.7).map(([z, r]) => at(r + 0.002, a, z)); pipe(q, 0.006, { n: 15, co: '#D9A05C', mt }, 0.02, 4, true); }
    const ring = (z, r, t, n, co) => turned(O, 2, [[z - t, r], [z - t * 0.6, r + t], [z + t * 0.6, r + t], [z + t, r], [z - t, r]], { n, co, mt }, 44);
    ring(0.12, 0.545, 0.04, 16, STEEL); ring(1.37, 0.24, 0.03, 13, STEEL); ring(1.74, 0.24, 0.03, 13, STEEL);
    // injector, dome, joint
    turned(O, 2, [[1.745, 0], [1.745, 0.205], [1.79, 0.205], [1.79, 0]], { n: 12, co: DARK, mt }, 36); for (const [r, m] of [[0.05, 6], [0.1, 12], [0.155, 18]]) for (let i = 0; i < m; i++) { const [x, y] = at(r, i / m * TAU, 0); rod([x, y, 0], 2, 1.725, 1.747, 0.009, { n: 12, co: '#DDE4E7', mt }, 6); }
    turned(O, 2, [[1.79, 0.245], [1.83, 0.245], [1.88, 0.19], [1.92, 0.1], [1.93, 0]], { n: 11, co: '#8FB4C6', mt }, 36);
    rod(O, 2, 1.92, 2.0, 0.09, { n: 1, co: STEEL, mt }, 20); turned(O, 2, steps(-1, 1, 10).map((u) => [2.03 + u * 0.06, 0.062 * Math.sqrt(1 - u * u)]), { n: 1, co: '#E4EAED', mt }, 20); rod(O, 2, 2.06, 2.13, 0.13, { n: 1, co: STEEL, mt }, 24);
    for (const d of [-TAU * 0.3, TAU * 0.44]) { const a = EYE + d; pipe([at(0.24, a, 1.36), at(0.36, a, 1.74)], 0.022, { n: 2, co: '#E4EAED', mt }, 0.02, 10); pipe([at(0.33, a, 1.65), at(0.46, a, 2.1)], 0.042, { n: 2, co: DARK, mt }, 0.02, 12); }
    // pumps and turbine on one shaft
    const drum = (z0, z1, r, n, co) => turned([px[0], px[1], 0], 2, [[z0, 0], [z0, r * 0.8], [z0 + 0.03, r], [z1 - 0.03, r], [z1, r * 0.8], [z1, 0]], { n, co, mt }, 30);
    drum(1.52, 1.76, 0.17, 6, '#9FC0CF'); drum(1.25, 1.49, 0.17, 5, '#D2A66C'); drum(0.9, 1.16, 0.155, 7, '#8D6D52'); rod([px[0], px[1], 0], 2, 1.14, 1.54, 0.07, { n: 5, co: STEEL, mt }, 18);
    for (let i = 0; i < 10; i++) for (const [z, n] of [[1.765, 6], [1.17, 7]]) { const a = i / 10 * TAU; rod([px[0] + 0.11 * Math.cos(a), px[1] + 0.11 * Math.sin(a), 0], 2, z - 0.02, z + 0.012, 0.012, { n, co: '#E4EAED', mt }, 6); }
    pipe([P(0.86, 0, 2.18), P(0.86, 0, 1.9), P(0.86, 0, 1.64), P(0.74, 0, 1.64)], 0.066, { n: 4, co: '#A9C6D2', mt }, 0.08, 16); for (let i = 0; i < 4; i++) { const c = P(0.86, 0, 0); turned([c[0], c[1], 0], 2, [[1.86 + i * 0.045, 0.064], [1.88 + i * 0.045, 0.084], [1.9 + i * 0.045, 0.064]], { n: 4, co: '#D5DEE2', mt }, 18); }
    pipe([P(0.44, 0.35, 2.18), P(0.44, 0.35, 1.62), P(0.5, 0.2, 1.4), P(0.6, 0, 1.4)], 0.045, { n: 3, co: '#C99A5E', mt }, 0.08, 14);
    // high pressure: to the dome, and to the ring near the end of the nozzle
    pipe([P(0.56, 0, 1.68), P(0.38, 0, 1.68), P(0.3, 0, 1.84), P(0.14, 0, 1.86)], 0.036, { n: 11, co: '#A9C6D2', mt }, 0.06, 12); pipe([P(0.56, -0.05, 1.34), P(0.5, -0.12, 1.2), P(0.5, -0.12, 0.8), P(0.585, -0.12, 0.3), P(0.56, -0.12, 0.13)], 0.03, { n: 16, co: '#C99A5E', mt }, 0.08, 12);
    for (const [c, r] of [[P(0.4, 0, 1.68), 0.062], [P(0.5, -0.12, 0.98), 0.055]]) { turned([c[0], c[1], 0], 2, steps(-1, 1, 8).map((u) => [c[2] + u * r, r * Math.sqrt(1 - u * u)]), { n: 10, co: '#2B4356', mt }, 18); const q = at(1, EYE, 0); pipe([c, [c[0] + q[0] * 0.13, c[1] + q[1] * 0.13, c[2]]], 0.028, { n: 10, co: '#E4EAED', mt }, 0.02, 10); }
    const g = P(0.93, 0, 0); turned([g[0], g[1], 0], 2, [[1.1, 0], [1.12, 0.055], [1.16, 0.068], [1.3, 0.068], [1.34, 0.05], [1.35, 0]], { n: 8, co: HOT, mt }, 20); pipe([P(0.93, 0, 1.13), P(0.93, 0, 1.02), P(0.78, 0, 1.02)], 0.034, { n: 8, co: '#B98A5E', mt }, 0.05, 12);
    pipe([P(0.7, 0, 0.94), P(0.72, 0, 0.8), P(0.8, 0, 0.6), P(0.8, 0, 0.08)], 0.055, { n: 9, co: '#8E9CA5', mt }, 0.08, 16, true);
    const M = S.done({ 1: e(0.12, 2.09), 2: at(0.44, EYE - TAU * 0.3, 1.95), 3: P(0.44, 0.35, 2.02), 4: P(0.92, 0, 1.97), 5: at(0.72, SA - 0.2, 1.37), 6: at(0.72, SA - 0.2, 1.64), 7: at(0.72, SA - 0.2, 1.02), 8: P(0.98, 0, 1.24), 9: P(0.84, 0, 0.4), 10: P(0.4, -0.15, 1.68), 11: e(0.2, 1.87), 12: e(0.2, 1.76), 13: e(0.25, 1.52), 14: e(0.17, 1.15), 15: at(0.42, EYE - EDGE, 0.5), 16: e(0.5, 0.25) },
      { maxPeel: 1, T: [0.24 * Math.sin(SA) * k, 1.09 * k, 0.24 * Math.cos(SA) * k], up: [0.2 * Math.sin(SA) * k, 0.25 * k, 0.2 * Math.cos(SA) * k], D: 900, fw: 190, fh: 252, sp: 0.42, home: { yaw: -0.8, pitch: 0.16 }, narrow: { yaw: -0.8, pitch: 0.16, fw: 172, fh: 252 }, inner: { 12: 1, 15: 1 }, loose: [12] });
    M.tag = {}; return M;
  }
  return { motor };
};
