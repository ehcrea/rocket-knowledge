// The real rockets in 3D: V-2, Saturn V and Soyuz. In metres: z up from the end of the nozzles, x and y across. The same metres and part numbers as tools/drawings/*.py.
(window.RK3D = window.RK3D || {}).classics = (K) => {
  const { yard, METAL, MATTE, steps } = K, TAU = 2 * Math.PI, EYE = 0.72, O = [0, 0, 0];
  const WHITE = '#F1EFE8', BLACK = '#2A3640', STEEL = '#A9B4BA', BRONZE = '#A98262', LOX = '#A9D3E6', FUEL = '#E3A95B', HYD = '#C9A8E8', GOLD = '#D9B25A', INK = '#16242F', ORANGE = '#E07B2A', DOME = '#C3CCD0', PANEL = '#2F5F8F';
  const at = (r, a, z) => [r * Math.cos(a), r * Math.sin(a), z], facing = (a) => Math.cos(a - EYE) > Math.cos(TAU / 6.2);
  const spin = (a) => ([r, t, z]) => [r * Math.cos(a) - t * Math.sin(a), r * Math.sin(a) + t * Math.cos(a), z];

  // k: how large the model is made, so that every rocket fills the picture; spread: how many metres each part moves up
  function shop(k, spread) {
    const EX = {}; for (const n in spread) EX[n] = [0, 0, spread[n]];
    const S = yard(0, k, EX), { A, turned, rod } = S;
    const move = (x, y, z) => [y * k, z * k, x * k];
    // a sleeve that opens: pts are [z, r]; map puts it somewhere else (a leaning booster); inner sleeves (liquids) pass their own tag
    const skin = (pts, o, map, sg) => {
      const m = map || ((p) => p), N = sg || 40;
      for (let i = 1; i < pts.length; i++) for (let j = 0; j < N; j++) {
        const a = j / N * TAU, b = (j + 1) / N * TAU, [z0, r0] = pts[i - 1], [z1, r1] = pts[i], q = [at(r0, a, z0)]; if (r0 > 0.001) q.push(at(r0, b, z0)); if (r1 > 0.001) q.push(at(r1, b, z1)); q.push(at(r1, a, z1));
        const c = m([0, 0, 0]), p = m([10, 0, 0]), turn = Math.atan2(p[1] - c[1], p[0] - c[0]);
        A(q.map(m), Object.assign({ ci: '#C9CFCF', nl: true, sm: 's' + o.n + '_' + (o.sm || pts[0][0]), cut: true, skin: true, ref: m([0, 0, (z0 + z1) / 2]), tag: facing((a + b) / 2 + turn) ? 1 : 2 }, o));
      }
    };
    const tank = (z0, z1, r, n, co, o) => { // liquid with round ends, inside the skin
      const h = r * 0.28; skin([[z0, 0], [z0 + h * 0.3, r * 0.7], [z0 + h, r], [z1 - h, r], [z1 - h * 0.3, r * 0.7], [z1, 0]], Object.assign({ n, co, ci: co, tag: 3, cut: false, skin: false, ref: [0, 0, (z0 + z1) / 2] }, o), null, 32); // seen from its middle, the flat ends face outward
    };
    const bell = (x, y, z, L, r, n, co, o) => {
      const p = (u, v) => [z + u * L, v * r];
      turned([x, y, 0], 2, [p(0.58, 0.22), p(0.46, 0.36), p(0.25, 0.72), p(0, 0.95), p(0, 1), p(0.25, 0.78), p(0.46, 0.42), p(0.6, 0.28)], Object.assign({ n, co, mt: METAL }, o), r * k > 3 ? 26 : 16);
      rod([x, y, 0], 2, z + 0.58 * L, z + L, r * 0.45, Object.assign({ n, co: STEEL, mt: METAL }, o), 14);
    };
    const seam = (z, r, co, o) => turned(O, 2, [[z - 0.06, r], [z - 0.06, r + 0.02], [z + 0.06, r + 0.02], [z + 0.06, r]], Object.assign({ n: 0, co: co || '#B7BDBD', tag: 1 }, o), 40);
    return Object.assign(S, { skin, tank, bell, seam, move });
  }
  const VIEW = (k, top, more) => Object.assign({ maxPeel: 3, T: [0, top / 2 * k, 0], up: [0, top * 0.2 * k, 0], D: 900, fw: 96, fh: 246, sp: 0.42, home: { yaw: -0.8, pitch: 0.16 }, narrow: { yaw: -0.8, pitch: 0.16, fw: 60, fh: 246 } }, more);
  const e = (r, z, d) => at(r, EYE + (d || 0), z);

  function v2() {
    const k = 15.6, S = shop(k, { 1: 7, 2: 5, 3: 3.4, 4: 1.7 }), { A, turned, rod, rbox, pipe, skin, tank, bell } = S;
    const LINE = [[0.35, 0.62], [1.6, 0.68], [3.2, 0.755], [4.9, 0.82], [6.6, 0.825], [8.2, 0.81], [9.8, 0.74], [10.4, 0.68], [11.2, 0.59], [11.8, 0.5], [12.5, 0.36], [13.5, 0.13], [14, 0]];
    const GREEN = '#8C987F', part = (a, b) => LINE.filter(([z]) => z >= a && z <= b);
    skin(part(0, 10.4), { n: 5, co: GREEN, ci: '#5A6450', sm: 'hull' }); skin(part(10.4, 11.8), { n: 2, co: '#9AA58C', sm: 'hull2' }); turned(O, 2, part(11.8, 14), { n: 1, co: '#7B4A3A' }, 40);
    for (let i = 1; i < 6; i++) S.seam([0, 2, 3.4, 4.5, 7.4, 10.4][i], [0, 0.7, 0.765, 0.81, 0.82, 0.68][i], '#5A6450');
    for (const z of [2, 4.5, 7.55, 10.3]) turned(O, 2, [[z, 0.66], [z, 0.6], [z + 0.06, 0.6], [z + 0.06, 0.66]], { n: 0, co: '#8E9CA5', mt: METAL }, 32);
    for (let i = 0; i < 4; i++) {
      const P = spin(i / 4 * TAU), F = [[0.8, 4.1], [1.05, 3], [1.56, 1.7], [1.78, 1.1], [1.78, 0], [0.8, 0], [0.6, 0.35], [0.66, 1.6], [0.74, 3.2]], w = (r) => 0.1 - 0.04 * (r - 0.6);
      for (const s of [1, -1]) A(F.map(([r, z]) => P([r, s * w(r), z])), { n: 11, co: '#7F8B73', ref: P([1, 0, 1]) });
      for (let j = 0; j < 5; j++) { const [a, b] = [F[j], F[j + 1]]; A([P([a[0], w(a[0]), a[1]]), P([a[0], -w(a[0]), a[1]]), P([b[0], -w(b[0]), b[1]]), P([b[0], w(b[0]), b[1]])], { n: 11, co: '#96A189', ref: P([1, 0, 1.4]) }); }
      rbox([1.32, -0.05, -0.12], [1.76, 0.05, 0.02], 0.02, { n: 12, co: '#3F4839' }, '', 1, P);
      rbox([0.2, -0.03, -0.06], [0.42, 0.03, 0.24], 0.01, { n: 13, co: '#23282D' }, '', 1, P);
      const b = P([0.42, 0.42, 0]); turned([b[0], b[1], 0], 2, steps(-1, 1, 8).map((u) => [4.02 + u * 0.24, 0.17 * Math.sqrt(1 - u * u)]), { n: 0, co: '#C7CFD3' }, 14);
      const g = P([0.27, 0.27, 0]); turned([g[0], g[1], 0], 2, steps(-1, 1, 8).map((u) => [11.05 + u * 0.17, 0.17 * Math.sqrt(1 - u * u)]), { n: 2, co: STEEL, mt: METAL }, 14);
    }
    // the engine: the inside of the wall first, then the outside
    turned(O, 2, [[1.9, 0.38], [1.5, 0.2], [1.25, 0.14], [0.8, 0.24], [0.3, 0.33], [0.3, 0.38], [0.8, 0.29], [1.25, 0.19]], { n: 10, co: BRONZE, mt: METAL }, 32);
    turned(O, 2, [[1.25, 0.19], [1.5, 0.26], [1.9, 0.45]], { n: 9, co: '#C08A58', mt: METAL }, 32); turned(O, 2, [[1.9, 0.45], [2.3, 0.49], [2.62, 0.38], [2.72, 0]], { n: 8, co: BRONZE, mt: METAL }, 32);
    for (const [r, m] of [[0.31, 10], [0.14, 5]]) for (let i = 0; i < m; i++) { const [x, y] = at(r, i / m * TAU, 0); rod([x, y, 0], 2, 2.55, 2.8, 0.05, { n: 8, co: STEEL, mt: METAL }, 10); }
    for (let i = 0; i < 6; i++) pipe([at(0.4, i / 6 * TAU, 0.45), at(0.62, i / 6 * TAU, 1.2), at(0.5, i / 6 * TAU, 2.6), at(0.12, i / 6 * TAU, 3.1)], 0.025, { n: 0, co: '#8E9CA5', mt: METAL }, 0.1, 6, true);
    rbox([-0.4, -0.22, 3.05], [0.4, 0.22, 3.45], 0.08, { n: 7, co: STEEL, mt: METAL }); rod([0, 0, 3.25], 0, -0.52, 0.52, 0.17, { n: 7, co: '#7F8C94', mt: METAL }, 18);
    tank(4.72, 7.4, 0.71, 4, LOX); tank(7.72, 10.2, 0.65, 3, FUEL); rod(O, 2, 3.45, 7.85, 0.07, { n: 6, co: STEEL, mt: METAL }, 14);
    const M = S.done({ 1: e(0.4, 12.4), 2: e(0.62, 11), 3: e(0.66, 9), 4: e(0.72, 6), 5: e(0.83, 7.4, -0.7), 6: e(0.1, 4.3), 7: e(0.42, 3.25, -0.4), 8: e(0.46, 2.35, 0.4), 9: e(0.35, 1.7, -0.3), 10: e(0.36, 0.6, 0.3), 11: at(1.3, 0, 1.6), 12: at(1.6, 0, -0.05), 13: at(0.36, TAU / 4, 0.02) },
      VIEW(k, 14, { inner: { 3: 1, 4: 1, 6: 1, 7: 1, 8: 1, 9: 1 }, loose: [3, 4], up: [0, 3.6 * k, 0], sp: 0.45 }));
    Object.assign(M.tag, { 5: 2, 3: 3, 4: 3 }); delete M.tag[2]; return M;
  }

  function saturn() {
    const k = 2.06, S = shop(k, { 14: 9, 13: 18, 12: 18, 11: 18, 10: 27, 9: 36, 8: 36, 7: 36, 6: 44, 5: 52, 4: 56, 3: 66, 2: 72, 1: 80 }), { A, turned, rod, rbox, pipe, skin, tank, bell, seam, move } = S;
    const R = 5.05, r3 = 3.3, rs = 1.95, up = (n, d) => [0, d * k, 0];
    bell(0, 0, 0, 5.6, 1.8, 21, BRONZE);
    for (let i = 0; i < 4; i++) {
      const a = (i + 0.5) / 4 * TAU, P = spin(a), [x, y] = P([4.62, 0, 0]); bell(x, y, 0, 5.6, 1.8, 21, BRONZE);
      // the cover over the engine: half a cone that ends in the wall
      const H = 12, ring = (z, r, w) => steps(-1, 1, H).map((u) => { const t = u * TAU / 4; return P([R * 0.86 + (r - R * 0.86) * Math.cos(t), w * Math.sin(t), z]); }), lo = ring(1.8, 6.75, 2.5), hi = ring(9.6, R - 0.1, 0.5);
      for (let j = 1; j < lo.length; j++) A([lo[j - 1], lo[j], hi[j], hi[j - 1]], { n: 23, co: '#E3E1D8', ci: '#8E9CA5', nl: true, sm: 'cov' + i, ref: P([3, 0, 5]) });
      const F = [[6, 5.6], [9.4, 4.2], [9.4, 3], [6, 2.4]];
      for (const s of [1, -1]) A(F.map(([r, z]) => P([r, s * 0.12, z])), { n: 22, co: '#C3C8C8', ref: P([7, 0, 4]) });
      for (let j = 0; j < 3; j++) A([P([F[j][0], 0.12, F[j][1]]), P([F[j][0], -0.12, F[j][1]]), P([F[j + 1][0], -0.12, F[j + 1][1]]), P([F[j + 1][0], 0.12, F[j + 1][1]])], { n: 22, co: '#DDDDD6', ref: P([7, 0, 4]) });
    }
    turned(O, 2, [[4, 0], [4, R - 0.1]], { n: 20, co: '#4B5560', mt: MATTE }, 40);
    skin([[3.4, R], [9.6, R]], { n: 20, co: WHITE });
    for (let i = 0; i < 12; i++) { const a = i / 12 * TAU, b = (i + 1) / 12 * TAU; pipe([at(i % 2 ? 4.7 : 2.4, a, 5.8), at(i % 2 ? 2.4 : 4.7, b, 9.4)], 0.16, { n: 20, co: STEEL, mt: METAL }, 0.2, 6, true); }
    // black and white quarters, which made it easy to see on film whether the rocket was turning
    const patch = (z0, z1, n, from) => { for (let q = 0; q < 4; q++) for (let j = 0; j < 10; j++) { const a = (q + j / 10) * TAU / 4, b = (q + (j + 1) / 10) * TAU / 4; A([at(R, a, z0), at(R, b, z0), at(R, b, z1), at(R, a, z1)], { n, co: q % 2 === from ? '#1D2831' : WHITE, ci: '#C9CFCF', nl: true, sm: 'p' + n + z0 + q, cut: true, skin: true, ref: [0, 0, z0], tag: facing((a + b) / 2) ? 1 : 2 }); } };
    patch(9.6, 18.6, 17, 0); skin([[18.6, R], [22.7, R]], { n: 16, co: '#D9D9D2' }); for (let i = 0; i < 40; i++) { const P = spin(i / 40 * TAU); if (i % 2) rbox([R, -0.16, 18.8], [R + 0.09, 0.16, 22.5], 0.02, { n: 16, co: '#AEB4B4', tag: facing(i / 40 * TAU) ? 1 : 2 }, '', 1, P); }
    skin([[22.7, R], [38.9, R]], { n: 15, co: WHITE }); skin([[38.9, R], [42.1, R]], { n: 15, co: '#1D2831', sm: 'top' }); for (const z of [27, 31, 35]) seam(z, R);
    tank(10, 18.4, 4.8, 17, FUEL); tank(23, 38.8, 4.8, 15, LOX);
    rod(O, 2, 5.6, 23.6, 0.3, { n: 18, co: STEEL, mt: METAL }, 12); for (let i = 0; i < 4; i++) { const [x, y] = at(3, (i + 0.5) / 4 * TAU, 0), [u, v] = at(4.4, (i + 0.5) / 4 * TAU, 0); pipe([[u, v, 5.6], [x, y, 8.4], [x, y, 24]], 0.3, { n: 18, co: STEEL, mt: METAL }, 0.5, 10); }
    for (const z of [11.6, 13.8, 16, 25.4, 28.4, 31.4, 34.4]) turned(O, 2, [[z, R - 0.12], [z, R - 0.9], [z + 0.2, R - 0.9], [z + 0.2, R - 0.12]], { n: 19, co: '#8E9CA5', mt: METAL }, 36);
    // second stage
    skin([[42.1, R], [47.7, R]], { n: 14, co: BLACK }); for (let i = 0; i < 8; i++) rbox([R, -0.22, 42.6], [R + 0.35, 0.22, 45.4], 0.1, { n: 14, co: WHITE, tag: facing(i / 8 * TAU) ? 1 : 2 }, '', 1, spin(i / 8 * TAU));
    bell(0, 0, 44.4, 3.5, 1, 13, STEEL); for (let i = 0; i < 4; i++) { const [x, y] = at(2.67, (i + 0.5) / 4 * TAU, 0); bell(x, y, 44.4, 3.5, 1, 13, STEEL); }
    skin([[47.7, R], [52, R]], { n: 12, co: WHITE }); skin([[52, R], [67, R]], { n: 11, co: WHITE }); seam(52, R, null, { ex: up(0, 18) }); seam(59.5, R, null, { ex: up(0, 18) });
    tank(48.2, 53.2, 4.8, 12, LOX); tank(53.3, 66, 4.8, 11, HYD);
    // third stage
    skin([[67, R], [72.7, r3]], { n: 10, co: BLACK }); bell(0, 0, 69.3, 3.9, 1, 9, STEEL);
    skin([[72.7, r3], [74.3, r3]], { n: 8, co: '#1D2831', sm: 'low' }); skin([[74.3, r3], [76.7, r3]], { n: 8, co: WHITE }); skin([[76.7, r3], [84.9, r3]], { n: 7, co: WHITE }); seam(76.7, r3, null, { ex: up(0, 36) });
    tank(73.6, 76.9, 3.08, 8, LOX); tank(77, 84, 3.08, 7, HYD);
    turned(O, 2, [[84.9, r3 - 0.25], [84.9, r3], [85.8, r3], [85.8, r3 - 0.25], [84.9, r3 - 0.25]], { n: 6, co: '#33505F' }, 40); for (let i = 0; i < 12; i++) rbox([r3 - 0.75, -0.42, 84.95], [r3 - 0.27, 0.42, 85.7], 0.06, { n: 6, co: '#6FBF7C' }, '', 1, spin(i / 12 * TAU));
    // spacecraft: four panels that swing out, the lander, the service module, the cabin and the tower
    for (let q = 0; q < 4; q++) for (let j = 0; j < 9; j++) { const a = (q + j / 9) * TAU / 4, b = (q + (j + 1) / 9) * TAU / 4, m = (q + 0.5) * TAU / 4; A([at(r3, a, 85.8), at(r3, b, 85.8), at(rs, b, 94.3), at(rs, a, 94.3)], { n: 5, co: WHITE, ci: '#BFC6C8', nl: true, sm: 'sla' + q, cut: true, skin: true, ref: [0, 0, 88], tag: facing((a + b) / 2) ? 1 : 2, ex: move(Math.cos(m) * 7, Math.sin(m) * 7, 52) }); }
    rbox([-1.5, -1.5, 87.3], [1.5, 1.5, 89.2], 0.35, { n: 4, co: GOLD, mt: METAL }); rbox([-1.05, -1.2, 89.2], [1.05, 1.2, 91.2], 0.5, { n: 4, co: '#D5D8D4' }); for (let i = 0; i < 4; i++) { const P = spin(i / 4 * TAU); pipe([P([1.4, 0, 89]), P([2.5, 0, 88]), P([2.1, 0, 86.4])], 0.09, { n: 4, co: GOLD, mt: METAL }, 0.1, 8); const f = P([2.1, 0, 0]); rod([f[0], f[1], 0], 2, 86.2, 86.35, 0.42, { n: 4, co: GOLD, mt: METAL }, 14); }
    bell(0, 0, 91.6, 3, 1.15, 3, STEEL); turned(O, 2, [[94.3, 0], [94.3, rs], [98.3, rs], [98.3, 0]], { n: 3, co: '#C7CFD3', mt: METAL }, 36); for (let i = 0; i < 4; i++) { const P = spin((i + 0.5) / 4 * TAU); rbox([rs, -0.32, 96.6], [rs + 0.12, 0.32, 97.2], 0.03, { n: 3, co: '#7F8C94' }, '', 1, P); }
    turned(O, 2, [[98.3, 0], [98.3, rs], [98.7, rs], [101.3, 0.55], [101.5, 0.5], [101.5, 0]], { n: 2, co: WHITE }, 36);
    for (let i = 0; i < 4; i++) { const p = (r, j, z) => at(r, (j + 0.5) / 4 * TAU, z), o = { n: 1, co: '#C9CDCA' }; pipe([p(0.75, i, 101.2), p(0.42, i, 104.6)], 0.05, o, 0.1, 6); for (let z = 0; z < 3; z++) pipe([p(0.75 - z * 0.11, i, 101.2 + z * 1.13), p(0.64 - z * 0.11, i + 1, 102.33 + z * 1.13)], 0.035, o, 0.1, 6); }
    turned(O, 2, [[104.6, 0], [104.6, 0.5], [105.2, 0.33], [109.6, 0.33], [110.6, 0]], { n: 1, co: WHITE }, 24);
    const M = S.done({ 1: e(0.4, 107), 2: e(1.5, 99.6), 3: e(1.95, 96.4), 4: e(1.6, 88.4), 5: e(2.7, 90.2, -0.9), 6: e(3.3, 85.35, 0.5), 7: e(3.3, 81), 8: e(3.3, 75.4), 9: e(0.8, 71.2), 10: e(4.3, 70, -0.8), 11: e(5, 60), 12: e(5, 50.4), 13: e(3.4, 45.6, 0.3), 14: e(5.1, 44.6, -0.85), 15: e(5, 31), 16: e(5, 20.7, 0.5), 17: e(5, 14), 18: e(0.4, 20.8), 19: e(4.2, 28.5, -0.7), 20: e(4.8, 7.6, -0.75), 21: at(6.3, TAU / 8, 0.7), 22: at(8.6, TAU * 3 / 8, 4), 23: e(6, 4.6) },
      VIEW(k, 110.6, { inner: { 4: 1, 9: 1, 13: 1, 18: 1, 19: 3 }, loose: [4, 9, 13], up: [0, 40 * k, 0], sp: 0.72 }));
    Object.assign(M.tag, { 5: 2, 7: 3, 8: 3, 11: 3, 12: 3, 15: 3, 17: 3, 10: 2, 14: 2, 16: 2 }); delete M.tag[20]; return M;
  }

  function soyuz() {
    const k = 4.55, S = shop(k, { 10: 3, 9: 9, 8: 9, 7: 9, 5: 18, 4: 21, 3: 24, 2: 18, 1: 30, 6: 18 }), { A, turned, rod, rbox, pipe, skin, tank, bell, seam, move } = S;
    const GREY = '#B4BFB8', B0 = 2.62, LEAN = 3 * Math.PI / 180;
    const quad = (x, y, d, z, L, r, n, o) => { for (const a of [1, -1]) for (const b of [1, -1]) bell(x + a * d, y + b * d, z, L, r, n, BRONZE, o); };
    quad(0, 0, 0.4, 0, 1.75, 0.36, 13); for (let i = 0; i < 4; i++) { const [x, y] = at(0.95, i / 4 * TAU, 0); bell(x, y, 0.2, 1.2, 0.16, 18, BRONZE); }
    skin([[1.6, 1.03], [13, 1.03]], { n: 12, co: GREY }); skin([[13, 1.03], [18.4, 1.47], [20.4, 1.47], [26.6, 1.33]], { n: 11, co: GREY }); turned(O, 2, [[1.65, 0], [1.65, 1]], { n: 0, co: '#4F5C56' }, 32); turned(O, 2, [[26.4, 1.3], [26.7, 0.8], [26.75, 0]], { n: 0, co: DOME }, 32);
    skin([[2.6, 0], [2.8, 0.93], [12.4, 0.93], [12.6, 0]], { n: 12, co: FUEL, ci: FUEL, tag: 3, cut: false, skin: false, ref: [0, 0, 7.5] }, null, 30); skin([[13.4, 0], [13.6, 1], [18.4, 1.37], [20.4, 1.37], [25.7, 1.24], [25.9, 0]], { n: 11, co: LOX, ci: LOX, tag: 3, cut: false, skin: false, ref: [0, 0, 19.5] }, null, 32);
    for (const z of [5.5, 9]) seam(z, 1.03, '#7E9088'); seam(20.4, 1.47, '#7E9088');
    for (let i = 0; i < 4; i++) {
      const a = i / 4 * TAU, c = Math.cos(a), s = Math.sin(a), ex = move(c * 6, s * 6, -1);
      // a booster leans inward, so that its point meets the core
      const L = ([r, t, z]) => { const q = B0 + r * Math.cos(LEAN) - z * Math.sin(LEAN), h = z * Math.cos(LEAN) + r * Math.sin(LEAN); return [q * c - t * s, q * s + t * c, h]; };
      skin([[1.5, 1.34], [8.3, 1.2]], { n: 16, co: GREY, ex, sm: 'b' + i }, L, 32); skin([[8.3, 1.2], [15, 0.72], [18.9, 0.3], [19.6, 0]], { n: 15, co: GREY, ex, sm: 'c' + i }, L, 32);
      skin([[2.4, 0], [2.6, 1.2], [8, 1.1], [8.2, 0]], { n: 16, co: FUEL, ci: FUEL, tag: 3, cut: false, skin: false, ex, sm: 'f' + i, ref: L([0, 0, 5]) }, L, 26); skin([[8.8, 0], [9, 1.05], [15, 0.63], [18.3, 0.28], [18.4, 0]], { n: 15, co: LOX, ci: LOX, tag: 3, cut: false, skin: false, ex, sm: 'o' + i, ref: L([0, 0, 12]) }, L, 26);
      const cap = steps(0, 1, 24).slice(0, 24).map((u) => L(at(1.3, u * TAU, 1.55))); A(cap, { n: 14, co: '#4F5C56', ref: L([0, 0, 4]), ex });
      quad(B0 * c, B0 * s, 0.46, 0, 1.75, 0.36, 17, { ex }); for (const t of [0.6, -0.6]) { const x = (B0 + 0.98) * c - t * s, y = (B0 + 0.98) * s + t * c; bell(x, y, 0.2, 1.2, 0.16, 18, BRONZE, { ex }); }
      const F = [[1.2, 3.4], [2.45, 1.9], [2.45, 0.9], [1.25, 0.9]]; for (const w of [0.06, -0.06]) A(F.map(([r, z]) => L([r, w, z])), { n: 19, co: '#93A39B', ref: L([1.8, 0, 1.6]), ex });
      for (let j = 0; j < 3; j++) A([L([F[j][0], 0.06, F[j][1]]), L([F[j][0], -0.06, F[j][1]]), L([F[j + 1][0], -0.06, F[j + 1][1]]), L([F[j + 1][0], 0.06, F[j + 1][1]])], { n: 19, co: '#B4BFB8', ref: L([1.8, 0, 1.6]), ex });
      const P = spin(a); rbox([1.4, -0.16, 19.3], [1.78, 0.16, 19.75], 0.05, { n: 20, co: STEEL, mt: METAL }, '', 1, P);
      // folded grid fins on the fairing, between the boosters
      const G = spin(a + TAU / 8), o = { n: 6, co: '#59666F', mt: METAL }; for (const u of steps(-0.55, 0.55, 4)) rbox([1.5, u - 0.03, 35.7], [1.64, u + 0.03, 37.9], 0.01, o, '', 1, G); for (const u of steps(35.7, 37.9, 5)) rbox([1.5, -0.55, u - 0.03], [1.64, 0.55, u + 0.03], 0.01, o, '', 1, G);
    }
    for (let i = 0; i < 16; i++) { const a = i / 16 * TAU, b = (i + 1) / 16 * TAU; pipe([at(1.3, a, 26.6), at(1.3, b, 27.9)], 0.045, { n: 10, co: '#D3DAD3', mt: METAL }, 0.1, 6); pipe([at(1.3, b, 26.6), at(1.3, a, 27.9)], 0.045, { n: 10, co: '#D3DAD3', mt: METAL }, 0.1, 6); }
    quad(0, 0, 0.45, 26.8, 1.5, 0.3, 9);
    skin([[27.9, 1.33], [31.4, 1.33]], { n: 8, co: GREY }); skin([[31.4, 1.33], [34.4, 1.33]], { n: 7, co: GREY }); tank(28.6, 31.1, 1.22, 8, LOX); tank(31.7, 33.6, 1.22, 7, FUEL); seam(31.4, 1.33, '#7E9088', { ex: [0, 9 * k, 0] }); turned(O, 2, [[28, 0], [28, 1.3]], { n: 9, co: '#4F5C56' }, 32);
    // the spacecraft
    bell(0, 0, 34.6, 0.7, 0.4, 5, STEEL); turned(O, 2, [[35.2, 0], [35.2, 1.25], [35.8, 1.2], [36.4, 1.08], [37.4, 1.05], [37.4, 0]], { n: 5, co: '#8E9CA5' }, 32); for (const s of [0, 1]) rbox([1.1, -0.62, 35.5], [1.24, 0.62, 37.3], 0.02, { n: 5, co: PANEL }, '', 1, spin(EYE + 0.5 + s * TAU / 2));
    turned(O, 2, [[37.4, 1.05], [38, 1.06], [38.9, 0.82], [39.4, 0.42], [39.5, 0.4]], { n: 4, co: '#D5D8D4' }, 32); turned(O, 2, steps(-1, 1, 12).map((u) => [40.7 + u * 1.2, 1.12 * Math.sqrt(Math.max(0, 1 - Math.pow(Math.abs(u), 2.4)))]), { n: 3, co: '#8FB59A' }, 28);
    const SEAM = EYE + TAU / 4, cone = [[34.4, 1.33], [35.4, 1.5], [40.2, 1.5], [42, 1.18], [43.4, 0.5]];
    for (let i = 1; i < cone.length; i++) for (let j = 0; j < 36; j++) { const a = j / 36 * TAU, b = (j + 1) / 36 * TAU, m = (a + b) / 2, [z0, r0] = cone[i - 1], [z1, r1] = cone[i], d = Math.cos(m - SEAM) > 0 ? 1 : -1; A([at(r0, a, z0), at(r0, b, z0), at(r1, b, z1), at(r1, a, z1)], { n: 2, co: WHITE, ci: '#BFC6C8', nl: true, sm: 'fair', cut: true, skin: true, ref: [0, 0, z0 - 1], tag: facing(m) ? 1 : 2, ex: move(d * Math.cos(SEAM) * 3.4, d * Math.sin(SEAM) * 3.4, 18) }); }
    turned(O, 2, [[43.4, 0], [43.4, 0.5], [44.6, 0.24], [48.6, 0.24], [49, 0.34], [49.5, 0]], { n: 1, co: WHITE }, 20); for (let i = 0; i < 8; i++) { const P = spin(i / 8 * TAU); pipe([P([0.24, 0, 45.3]), P([0.52, 0, 44.6])], 0.08, { n: 1, co: STEEL, mt: METAL }, 0.05, 8); }
    const M = S.done({ 1: e(0.3, 46.8), 2: e(1.5, 39.6, 0.9), 3: e(1, 40.8), 4: e(0.95, 38.3), 5: e(1.1, 36.3), 6: at(1.6, TAU / 8, 36.8), 7: e(1.3, 32.6), 8: e(1.3, 29.9), 9: e(0.7, 27.4, 0.7), 10: e(1.3, 27.2, -0.6), 11: e(1.4, 22.4), 12: e(1, 7.4), 13: e(0.5, 0.7), 14: at(3.2, -0.2, 9.6), 15: at(2.6, 0.2, 13), 16: at(3.5, 0.2, 5), 17: at(3, 0, 0.5), 18: at(3.7, 0.12, 0.5), 19: at(4.6, 0, 1.7), 20: at(1.7, 0, 19.5) },
      VIEW(k, 49.5, { inner: { 3: 1, 4: 1, 5: 1, 15: 1, 16: 1, 12: 1, 13: 1 }, loose: [3, 4, 5, 12, 13], fw: 104, up: [0, 15 * k, 0], sp: 0.6 }));
    for (const n of [14, 15, 16, 17, 18, 19]) M.anch[n][1] = move(6, 0, -1);
    M.anch[2][1] = move(-Math.cos(SEAM) * 3.4, -Math.sin(SEAM) * 3.4, 18);
    Object.assign(M.tag, { 2: 2, 7: 3, 8: 3, 11: 3, 12: 3, 15: 3, 16: 3, 14: 3 }); return M;
  }
  return { v2, saturn, soyuz };
};
