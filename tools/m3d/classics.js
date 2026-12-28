// The real rockets in 3D: V-2, Saturn V, Soyuz, Falcon 9, Falcon Heavy and Starship, and our own crew capsule. In metres: z up from the end of the nozzles, x and y across. The same metres and part numbers as tools/drawings/*.py.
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
    const tank = (z0, z1, r, n, co, o, map) => { // liquid with round ends, inside the skin
      const h = r * 0.28; skin([[z0, 0], [z0 + h * 0.3, r * 0.7], [z0 + h, r], [z1 - h, r], [z1 - h * 0.3, r * 0.7], [z1, 0]], Object.assign({ n, co, ci: co, tag: 3, cut: false, skin: false, ref: (map || ((p) => p))([0, 0, (z0 + z1) / 2]) }, o), map || null, 32); // seen from its middle, the flat ends face outward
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
  function falcon() {
    const k = 3.25, S = shop(k, { 7: 0, 6: 12, 5: 14, 4: 14, 3: 21, 2: 25 }), { A, turned, rod, rbox, pipe, skin, tank, bell, seam, move } = S;
    const R = 1.83, DK = '#33424E', up = (d) => [0, d * k, 0];
    // first stage: nine engines, their frame, two tanks, the ring on top
    for (let i = 0; i < 9; i++) { const a = i / 8 * TAU, r = i < 8 ? 1.35 : 0; bell(r * Math.cos(a), r * Math.sin(a), 0, 2.6, 0.46, i < 8 ? 14 : 15, STEEL); }
    skin([[2, R], [4.1, R]], { n: 17, co: BLACK, sm: 'frame' }); turned(O, 2, [[2.05, 0], [2.05, R - 0.04]], { n: 17, co: '#59646B', mt: MATTE }, 40);
    for (let i = 0; i < 8; i++) { const P = spin((i + 0.5) / 8 * TAU); rbox([0.6, -0.04, 2.1], [R - 0.08, 0.04, 3.9], 0.01, { n: 17, co: STEEL, mt: METAL }, '', 1, P); }
    skin([[4.1, R], [18.5, R]], { n: 11, co: WHITE, sm: 'hull' }); skin([[18.5, R], [41, R]], { n: 10, co: WHITE, sm: 'hull' }); for (const z of [8, 12, 18.5, 24, 29.5, 35]) seam(z, R);
    tank(4.6, 18.4, 1.68, 11, FUEL); tank(18.7, 40.5, 1.68, 10, LOX); rod(O, 2, 3, 19, 0.2, { n: 12, co: STEEL, mt: METAL }, 16);
    const bottle = (r, a, z, o) => { const [x, y] = at(r, a, 0); turned([x, y, 0], 2, steps(-1, 1, 10).map((u) => [z + u * 0.8, 0.38 * Math.sqrt(Math.max(0, 1 - Math.pow(Math.abs(u), 3)))]), Object.assign({ n: 13, co: '#3A4650' }, o), 16); };
    for (const z of [34.6, 36.9]) for (let i = 0; i < 4; i++) bottle(1.15, (i + 0.5) / 4 * TAU, z);
    skin([[41, R], [47.7, R]], { n: 7, co: DK, sm: 'ring' }); seam(41, R, '#5C6B75');
    for (let i = 0; i < 4; i++) {
      const P = spin(i / 4 * TAU), Q = spin((i + 0.5) / 4 * TAU), rows = [[1.75, 0.75, 0.5], [4, 0.66, 0.42], [7.4, 0.42, 0.28], [11.2, 0.16, 0.12]].map(([z, w, d]) => [[R * 0.93, -w - 0.1], [R + d * 0.8, -w], [R + d, 0], [R + d * 0.8, w], [R * 0.93, w + 0.1]].map(([r, t]) => P([r, t, z])));
      for (let m = 1; m < 4; m++) for (let j = 1; j < 5; j++) A([rows[m - 1][j - 1], rows[m - 1][j], rows[m][j], rows[m][j - 1]], { n: 16, co: DK, nl: true, ref: P([R - 1, 0, 6]) });
      A(rows[0], { n: 16, co: BLACK, ref: P([R, 0, 5]) }); A(rows[3], { n: 16, co: BLACK, ref: P([R, 0, 5]) });
      const o = { n: 8, co: '#8E9CA5', mt: METAL }; for (const u of steps(-0.75, 0.75, 5)) rbox([R + 0.03, u - 0.03, 44], [R + 0.26, u + 0.03, 46], 0.02, o, '', 1, Q); for (const u of steps(44, 46, 6)) rbox([R + 0.03, -0.78, u - 0.03], [R + 0.26, 0.78, u + 0.03], 0.02, o, '', 1, Q); rbox([R - 0.05, -0.22, 46], [R + 0.3, 0.22, 46.25], 0.03, o, '', 1, Q);
      rbox([R - 0.05, -0.24, 46.5], [R + 0.12, 0.24, 47.1], 0.04, { n: 9, co: WHITE }, '', 1, P);
    }
    const D = spin(0.32 * TAU); rbox([R - 0.04, -0.13, 4.3], [R + 0.11, 0.13, 40.8], 0.04, { n: 0, co: '#D5D8D4', tag: 1 }, '', 1, D);
    // second stage
    turned(O, 2, [[46.4, 0.24], [45.6, 0.6], [44.6, 1.08], [43.4, 1.4], [43.4, 1.45], [44.6, 1.14], [45.6, 0.66], [46.4, 0.3]], { n: 6, co: STEEL, mt: METAL }, 36); rod(O, 2, 46.3, 47.5, 0.42, { n: 6, co: '#8E9CA5', mt: METAL }, 20); rod([0.55, 0, 0], 2, 46.4, 47.4, 0.2, { n: 6, co: '#7F8C94', mt: METAL }, 14);
    skin([[47.7, R], [51.5, R]], { n: 5, co: WHITE, sm: 'h2' }); skin([[51.5, R], [56.9, R]], { n: 4, co: WHITE, sm: 'h2' }); seam(51.5, R, null, { ex: up(14) }); tank(47.9, 51.4, 1.68, 5, FUEL); tank(51.7, 56.5, 1.68, 4, LOX); for (let i = 0; i < 2; i++) bottle(1, i * Math.PI + 0.3, 55, { ex: up(14) });
    turned(O, 2, [[56.9, 1.4], [58.1, 0.9], [58.15, 0]], { n: 3, co: STEEL, mt: METAL }, 32);
    for (let i = 0; i < 16; i++) { const z = 58.3 + i * 0.42; rbox([-1.6, -1.4, z], [1.6, 1.4, z + 0.28], 0.04, { n: 2, co: i % 2 ? GOLD : '#C7CFD3' }); }
    for (const [x, y] of [[1.45, 1.25], [-1.45, 1.25], [1.45, -1.25], [-1.45, -1.25]]) rod([x, y, 0], 2, 58.1, 65.1, 0.07, { n: 2, co: '#59666F', mt: METAL }, 8);
    const SEAM = EYE + TAU / 4, cone = [[56.9, R], [58.1, 2.6], [61, 2.6], [64, 2.6], [66, 2.5], [67.6, 2.1], [69, 1.3], [69.7, 0.6], [70, 0]];
    for (let i = 1; i < cone.length; i++) for (let j = 0; j < 36; j++) { const a = j / 36 * TAU, b = (j + 1) / 36 * TAU, m = (a + b) / 2, [z0, r0] = cone[i - 1], [z1, r1] = cone[i], d = Math.cos(m - SEAM) > 0 ? 1 : -1, q = [at(r0, a, z0), at(r0, b, z0), at(r1, b, z1)]; if (r1) q.push(at(r1, a, z1)); A(q, { n: 1, co: WHITE, ci: '#BFC6C8', nl: true, sm: 'fair', cut: true, skin: true, ref: [0, 0, z0 - 1.5], tag: facing(m) ? 1 : 2, ex: move(d * Math.cos(SEAM) * 5, d * Math.sin(SEAM) * 5, 25) }); }
    const M = S.done({ 1: e(2.6, 65.4), 2: e(1.7, 61.5), 3: e(1.2, 57.5, 0.9), 4: e(R, 54.4), 5: e(R, 49.8), 6: e(1, 44.9, 0.5), 7: e(R, 42.4, -0.6), 8: at(R + 0.3, TAU / 8, 45), 9: at(R + 0.15, 0, 46.8), 10: e(R, 28), 11: e(R, 14), 12: e(0.2, 9), 13: e(1.5, 36), 14: at(1.8, TAU / 8, 0.6), 15: e(0.3, 0.1, -0.5), 16: at(2.3, 0, 5.4), 17: e(R, 3.2, 0.2) },
      VIEW(k, 70, { inner: { 2: 1, 3: 1, 6: 1, 12: 3, 13: 3 }, loose: [2, 3, 6], up: [0, 13 * k, 0] }));
    M.anch[1][1] = move(-Math.cos(SEAM) * 5, -Math.sin(SEAM) * 5, 25); Object.assign(M.tag, { 1: 2, 4: 3, 5: 3, 7: 2, 10: 3, 11: 3 }); return M;
  }

  // Three first stages of the Falcon 9 side by side. The outer ones move aside when it is spread apart.
  function heavy() {
    const k = 3.25, S = shop(k, { 4: 14, 3: 16, 2: 26, 1: 28 }), { A, turned, rod, rbox, skin, tank, bell, move } = S, R = 1.83, DK = '#33424E', PA = EYE + TAU / 4, GAP = 3.92;
    const stage = (s) => {
      const X = Math.cos(PA) * GAP * s, Y = Math.sin(PA) * GAP * s, ex = s ? move(Math.cos(PA) * 9 * s, Math.sin(PA) * 9 * s, 0) : [0, 0, 0], here = ([x, y, z]) => [x + X, y + Y, z], q = (o) => Object.assign({ ex }, o), body = s ? 6 : 5, turn = (a) => (p) => here(spin(a)(p));
      for (let i = 0; i < 9; i++) { const a = i / 8 * TAU, r = i < 8 ? 1.35 : 0; bell(X + r * Math.cos(a), Y + r * Math.sin(a), 0, 2.6, 0.46, 12, STEEL, { ex }); }
      skin([[2, R], [4.1, R]], q({ n: body, co: BLACK, sm: 'a' + s }), here, 28); turned([X, Y, 0], 2, [[2.05, 0], [2.05, R - 0.04]], q({ n: body, co: '#59646B', mt: MATTE }), 28);
      skin([[4.1, R], [41, R]], q({ n: body, co: WHITE, sm: 'b' + s }), here, 32); skin([[41, R], [47.7, R]], q({ n: body, co: DK, sm: 'c' + s }), here, 32);
      tank(4.6, 18.4, 1.68, 11, FUEL, { ex }, here); tank(18.7, 40.5, 1.68, 10, LOX, { ex }, here);
      if (s) skin([[47.7, R], [49, 1.72], [50.4, 1.35], [51.6, 0.8], [52.3, 0.3], [52.5, 0]], q({ n: 7, co: WHITE, sm: 'd' + s }), here, 32);
      for (let i = 0; i < 4; i++) {
        const P = turn(PA + (i + 0.5) / 4 * TAU), Q = turn(PA + (i + 0.5) / 4 * TAU), rows = [[1.75, 0.75, 0.5], [4, 0.66, 0.42], [11.2, 0.16, 0.12]].map(([z, w, d]) => [[R * 0.93, -w - 0.1], [R + d, 0], [R * 0.93, w + 0.1]].map(([r, t]) => P([r, t, z])));
        for (let m = 1; m < 3; m++) for (let j = 1; j < 3; j++) A([rows[m - 1][j - 1], rows[m - 1][j], rows[m][j], rows[m][j - 1]], q({ n: 13, co: '#46525C', nl: true, ref: P([R - 1, 0, 6]) }));
        A(rows[0], q({ n: 13, co: BLACK, ref: P([R, 0, 5]) }));
        for (const u of steps(-0.75, 0.75, 4)) rbox([R + 0.03, u - 0.03, 44], [R + 0.26, u + 0.03, 46], 0.02, q({ n: 9, co: '#8E9CA5', mt: METAL }), '', 1, Q); for (const u of steps(44, 46, 4)) rbox([R + 0.03, -0.78, u - 0.03], [R + 0.26, 0.78, u + 0.03], 0.02, q({ n: 9, co: '#8E9CA5', mt: METAL }), '', 1, Q);
      }
    };
    for (const s of [-1, 0, 1]) stage(s);
    for (const s of [-1, 1]) for (const z of [3, 46.9]) for (const t of [-0.7, 0.7]) rbox([R - 0.1, t - 0.12, z - 0.15], [GAP - R + 0.1, t + 0.12, z + 0.15], 0.03, { n: 8, co: ORANGE, ex: move(Math.cos(PA) * 4 * s, Math.sin(PA) * 4 * s, 0) }, '', 1, spin(s > 0 ? PA : PA + Math.PI));
    turned(O, 2, [[46.4, 0.24], [45.6, 0.6], [44.6, 1.08], [43.4, 1.4], [43.4, 1.45], [44.6, 1.14], [45.6, 0.66], [46.4, 0.3]], { n: 4, co: STEEL, mt: METAL }, 32); rod(O, 2, 46.3, 47.5, 0.42, { n: 4, co: '#8E9CA5', mt: METAL }, 18);
    skin([[47.7, R], [56.9, R]], { n: 3, co: WHITE, sm: 'h2' }); tank(47.9, 51.4, 1.68, 3, FUEL); tank(51.7, 56.5, 1.68, 3, LOX); turned(O, 2, [[56.9, 1.4], [58.1, 0.9], [58.15, 0]], { n: 3, co: STEEL, mt: METAL }, 28);
    for (let i = 0; i < 16; i++) { const z = 58.3 + i * 0.42; rbox([-1.6, -1.4, z], [1.6, 1.4, z + 0.28], 0.04, { n: 2, co: i % 2 ? GOLD : '#C7CFD3' }); }
    skin([[56.9, R], [58.1, 2.6], [64, 2.6], [66, 2.5], [67.6, 2.1], [69, 1.3], [69.7, 0.6], [70, 0]], { n: 1, co: WHITE, ci: '#BFC6C8', sm: 'fair' }, null, 36);
    const on = (s, r, z, d) => { const p = e(r, z, d); return [p[0] + Math.cos(PA) * GAP * s, p[1] + Math.sin(PA) * GAP * s, z]; };
    return S.done({ 1: e(2.6, 65.4), 2: e(1.7, 61.5), 3: e(R, 53), 4: e(1, 44.9, 0.5), 5: e(R, 30), 6: on(1, R, 30), 7: on(1, 1.4, 50.2), 8: on(0.5, 0.4, 46.9), 9: on(1, R + 0.2, 45), 10: on(-1, R, 26), 11: on(-1, R, 12), 12: on(1, 1.5, 0.6), 13: on(-1, R + 0.4, 5) }, VIEW(k, 70, { inner: { 2: 1, 4: 1 }, loose: [2, 4], up: [0, 13 * k, 0] }));
  }

  // The lower part with its ring, and the ship. One side of the ship is covered with tiles.
  function starship() {
    const k = 1.835, Z = 72, up = { 11: 7 }; for (const n of [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) up[n] = 17;
    const S = shop(k, up), { A, turned, rod, rbox, skin, tank, bell } = S, R = 4.5, DK = '#33424E', METH = '#C9A7E8', BELLY = EYE + 1.15, HULL = '#BCC5CA';
    const prism = (F, w, P, o) => { const c = P([F.reduce((a, p) => a + p[0], 0) / F.length, 0, F.reduce((a, p) => a + p[1], 0) / F.length]); for (const s of [1, -1]) A(F.map(([r, z]) => P([r, s * w, z])), Object.assign({ ref: c }, o)); F.forEach((a, i) => { const b = F[(i + 1) % F.length]; A([P([a[0], w, a[1]]), P([a[0], -w, a[1]]), P([b[0], -w, b[1]]), P([b[0], w, b[1]])], Object.assign({ ref: c }, o)); }); };
    for (let i = 0; i < 20; i++) { const a = i / 20 * TAU; bell(3.62 * Math.cos(a), 3.62 * Math.sin(a), 0, 3, 0.55, 17, STEEL); }
    for (let i = 0; i < 10; i++) { const a = (i + 0.5) / 10 * TAU; bell(2.3 * Math.cos(a), 2.3 * Math.sin(a), 0, 3, 0.55, 18, STEEL); } for (let i = 0; i < 3; i++) { const a = i / 3 * TAU; bell(0.8 * Math.cos(a), 0.8 * Math.sin(a), 0, 3, 0.55, 18, STEEL); }
    skin([[1.2, R], [4, R]], { n: 16, co: '#7F8C94', sm: 'sk' }, null, 48); turned(O, 2, [[3, 0], [3, R - 0.1]], { n: 16, co: '#59646B', mt: MATTE }, 40);
    skin([[4, R], [41, R]], { n: 16, co: HULL, sm: 'hull' }, null, 48); skin([[41, R], [66, R]], { n: 14, co: HULL, sm: 'hull' }, null, 48); for (let z = 8.5; z < 65; z += 4.5) S.seam(z, R, '#8E9CA5');
    tank(5, 40.8, 4.2, 16, LOX); tank(41.3, 65.4, 4.2, 14, METH); rod(O, 2, 3.6, 42, 0.55, { n: 15, co: '#D9C2F0', mt: METAL }, 18);
    for (let i = 0; i < 16; i++) for (const s of [-1, 1]) { const a = i / 16 * TAU, b = a + s * TAU / 32, p = at(R - 0.12, a, 66.2), q = at(R - 0.12, b, 71.7); S.pipe([p, q], 0.14, { n: 11, co: STEEL, mt: METAL }, 0.02, 8, true); }
    for (const [z0, z1] of [[66, 66.5], [71.4, 72]]) turned(O, 2, [[z0, R - 0.3], [z0, R], [z1, R], [z1, R - 0.3]], { n: 11, co: DK, mt: METAL }, 48); turned(O, 2, [[66, 0], [66.05, R - 0.3]], { n: 11, co: '#59666F', mt: METAL }, 40);
    for (let i = 0; i < 3; i++) { const P = spin(EYE + 0.5 + i / 3 * TAU), o = { n: 12, co: '#59666F', mt: METAL }; for (const u of steps(-2, 2, 7)) rbox([R, u - 0.05, 61.4], [R + 3, u + 0.05, 62.7], 0.02, o, '', 1, P); for (const u of steps(R + 0.1, R + 3, 5)) rbox([u - 0.05, -2, 61.4], [u + 0.05, 2, 62.7], 0.02, o, '', 1, P); }
    for (const a of [EYE + 1.55, EYE + 1.55 + Math.PI]) rbox([R - 0.1, -0.45, 58.7], [R + 0.7, 0.45, 59.7], 0.05, { n: 13, co: ORANGE }, '', 1, spin(a));
    // the ship
    for (let i = 0; i < 3; i++) { const a = (i + 0.5) / 3 * TAU, b = i / 3 * TAU; bell(2.75 * Math.cos(a), 2.75 * Math.sin(a), Z + 0.1, 3.6, 1.15, 10, STEEL); bell(0.95 * Math.cos(b), 0.95 * Math.sin(b), Z + 0.3, 3, 0.6, 10, STEEL); }
    const line = [[0, R], [5, R], [20, R], [32, R], [35, R], [40, 4.2], [44.5, 3.35], [48.3, 2.15], [51, 0.95], [52, 0]], zone = [7, 7, 6, 3, 3, 3, 1, 1, 1];
    for (let i = 1; i < line.length; i++) for (let j = 0; j < 48; j++) { const a = j / 48 * TAU, b = (j + 1) / 48 * TAU, m = (a + b) / 2, [z0, r0] = line[i - 1], [z1, r1] = line[i], tile = Math.cos(m - BELLY) > 0.02, q = [at(r0, a, Z + z0), at(r0, b, Z + z0), at(r1, b, Z + z1)]; if (r1) q.push(at(r1, a, Z + z1)); A(q, { n: tile ? 9 : zone[i - 1], co: tile ? '#2A343C' : HULL, ci: '#C9CFCF', nl: true, sm: tile ? 'tile' : 'ship', cut: true, skin: true, ref: [0, 0, Z + z0 - 0.5], tag: facing(m) ? 1 : 2 }); }
    turned(O, 2, [[Z + 4.2, 0], [Z + 4.25, R - 0.1]], { n: 7, co: '#59646B', mt: MATTE }, 40); tank(Z + 5.2, Z + 19.8, 4.2, 7, LOX); tank(Z + 20.2, Z + 31.4, 4.2, 6, METH);
    for (let i = 0; i < 9; i++) rbox([-2.6, -2.6, Z + 33.2 + i * 0.8], [2.6, 2.6, Z + 33.7 + i * 0.8], 0.05, { n: 3, co: i % 2 ? GOLD : '#C7CFD3' });
    turned(O, 2, steps(-1, 1, 12).map((u) => [Z + 46.6 + u * 1.6, 1.4 * Math.sqrt(1 - u * u)]), { n: 5, co: LOX }, 24);
    { const P = spin(BELLY + Math.PI - 0.35); rbox([R - 0.05, -2.8, Z + 32.6], [R + 0.05, 2.8, Z + 33.7], 0.03, { n: 4, co: '#59666F' }, '', 1, P); }
    for (const s of [-1, 1]) { const P = spin(BELLY + s * 1.5), o = { n: 8, co: '#38434C' }; prism([[R - 0.2, 1], [R + 3, 1.6], [R + 3, 8], [R - 0.2, 14]], 0.25, (p) => { const q = P(p); return [q[0], q[1], q[2] + Z]; }, o); prism([[3.9, 37.5], [6.2, 38.5], [5.6, 42.5], [3.2, 44.6]], 0.2, (p) => { const q = P(p); return [q[0], q[1], q[2] + Z]; }, Object.assign({}, o, { n: 2 })); }
    const T = (r, a, z) => at(r, a, z);
    return S.done({ 1: T(1.9, EYE - 0.3, Z + 48.6), 2: T(5.4, BELLY - 1.5, Z + 41), 3: T(4.4, EYE - 0.5, Z + 37), 4: T(R + 0.1, BELLY + Math.PI - 0.35, Z + 33.2), 5: T(1.4, EYE, Z + 46.6), 6: T(R, EYE - 0.6, Z + 27), 7: T(R, EYE - 0.6, Z + 16), 8: T(R + 2, BELLY - 1.5, Z + 6), 9: T(R, BELLY - 0.5, Z + 22), 10: T(3.2, EYE, Z + 0.6), 11: T(R, EYE, 69), 12: T(R + 2, EYE + 0.5, 62.7), 13: T(R + 0.6, EYE + 1.55, 59.2), 14: T(R, EYE, 52), 15: T(0.55, EYE, 24), 16: T(R, EYE, 20), 17: T(4, EYE, 0.6), 18: T(1, EYE, 0.1) }, VIEW(k, 124, { inner: { 5: 1, 15: 3 }, loose: [5], up: [0, 14 * k, 0] }));
  }

  // Our own capsule with its service module: the outline of the exercise "Come home". Its solar panels are open.
  function capsule() {
    const k = 13, up = { 10: 1.6, 16: 0.5 }; for (const n of [3, 4, 5, 6, 7, 8, 9, 2, 1]) up[n] = 3; up[2] = 4.6; up[1] = 5.4;
    const S = shop(k, up), { A, turned, rod, rbox, pipe, skin, tank, bell } = S, Z = 5, side = (z) => 1.88 - (z - Z - 0.75) * 1.03 / 2.15;
    bell(0, 0, 0, 1.75, 0.62, 15, BRONZE);
    skin([[1.1, 1.8], [1.9, 1.8]], { n: 11, co: WHITE, sm: 'm' }); skin([[1.9, 1.8], [2.4, 1.8]], { n: 11, co: '#2B4356', sm: 'm' }); skin([[2.4, 1.8], [4.75, 1.8]], { n: 11, co: WHITE, sm: 'm' });
    turned(O, 2, [[1.12, 0.3], [1.12, 1.78]], { n: 11, co: '#8E9CA5', ci: '#8E9CA5', mt: METAL }, 40); turned(O, 2, [[4.72, 1.78], [4.72, 0]], { n: 11, co: '#8E9CA5', ci: '#8E9CA5', mt: METAL }, 40);
    const ball = (r, a, z, h, w, o) => { const [x, y] = at(r, a, 0); turned([x, y, 0], 2, steps(-1, 1, 12).map((u) => [z + u * h, w * Math.sqrt(1 - u * u)]), o, 24); };
    for (let i = 0; i < 4; i++) ball(1.08, (i + 0.5) / 4 * TAU, 2.45, 0.72, 0.5, { n: 12, co: FUEL }); for (let i = 0; i < 4; i++) ball(1.08, (i + 0.5) / 4 * TAU, 3.95, 0.45, 0.45, { n: 13, co: i % 2 ? '#4F9BD0' : LOX });
    const PA = EYE + TAU / 4; // the panels stand out to both sides of the eye
    for (const s of [0, Math.PI]) { const P = spin(PA + s); rod([0, 0, 0], 2, 0, 0.001, 0.001, { n: 14, co: STEEL }, 6); rbox([1.75, -0.06, 2.94], [7.95, 0.06, 3.06], 0.01, { n: 14, co: STEEL, mt: METAL }, '', 1, P); for (let i = 0; i < 3; i++) { rbox([2.1 + i * 2, -0.04, 2], [3.98 + i * 2, 0.04, 4], 0.01, { n: 14, co: PANEL }, '', 1, P); for (const u of [2.5, 3, 3.5]) for (const f of [-1, 1]) rbox([2.12 + i * 2, f * 0.045 - 0.006, u - 0.012], [3.96 + i * 2, f * 0.045 + 0.006, u + 0.012], 0.001, { n: 14, co: '#A9C7E0' }, '', 1, P); for (const u of [0.63, 1.26]) for (const f of [-1, 1]) rbox([2.1 + i * 2 + u - 0.012, f * 0.045 - 0.006, 2.02], [2.1 + i * 2 + u + 0.012, f * 0.045 + 0.006, 3.98], 0.001, { n: 14, co: '#A9C7E0' }, '', 1, P); } }
    for (let i = 0; i < 6; i++) { const [x, y] = at(1.35, (i + 0.5) / 6 * TAU, 0); rod([x, y, 0], 2, 4.65, 5.3, 0.09, { n: 16, co: GOLD, mt: METAL }, 10); }
    // the shield, then the outer shell, the cabin and what is in it
    turned(O, 2, [[Z + 0.6, 0], [Z + 0.6, 1.86], [Z + 0.6, 1.9], [Z + 0.42, 1.8], [Z + 0.22, 1.4], [Z + 0.06, 0.8], [Z, 0]].reverse(), { n: 10, co: '#7A4A36', mt: MATTE }, 48);
    skin([[Z + 0.6, 1.9], [Z + 0.75, 1.88], [Z + 1.5, side(Z + 1.5)], [Z + 2.2, side(Z + 2.2)], [Z + 2.9, 0.85], [Z + 3.28, 0.8]], { n: 9, co: WHITE, sm: 'cone' }, null, 48);
    for (const z of [Z + 1.45, Z + 2.2]) turned(O, 2, [[z - 0.012, side(z)], [z - 0.012, side(z) + 0.012], [z + 0.012, side(z) + 0.012], [z + 0.012, side(z)]], { n: 0, co: '#B7BDBD', tag: 1, ex: [0, 3 * k, 0] }, 48);
    skin([[5.85, 0], [5.87, 1.3], [6, 1.5], [6.15, 1.5], [7.62, 0.72], [7.64, 0.45], [8.28, 0.45]], { n: 3, co: '#DDE5E8', ci: '#8FA9B8', sm: 'cabin' }, null, 40);
    // on the slope: windows, a hatch, thrusters. q turns around the axis, u along the slope
    const patch = (q, w0, w1, z0, z1, d, o) => { const p = (dq, z, f) => at(side(z) + f, q + dq, z), a = [p(-w0, z0, d), p(w0, z0, d), p(w1, z1, d), p(-w1, z1, d)]; A(a, Object.assign({ ref: [0, 0, 5] }, o)); };
    for (const d of [-0.75, 0.75, 2.3, 3.7]) { patch(EYE + d, 0.21, 0.23, Z + 1.55, Z + 2.17, 0.015, { n: 6, co: '#59666F', skin: true, cut: true, tag: 2 }); patch(EYE + d, 0.17, 0.18, Z + 1.62, Z + 2.1, 0.03, { n: 6, co: '#16242F', tag: 2, skin: true, cut: true }); }
    patch(EYE, 0.3, 0.32, Z + 0.95, Z + 2.05, 0.015, { n: 7, co: '#59666F', skin: true, cut: true, tag: 1 }); patch(EYE, 0.275, 0.295, Z + 1, Z + 2, 0.03, { n: 7, co: '#E3E1D8', skin: true, cut: true, tag: 1 }); patch(EYE, 0.06, 0.06, Z + 1.45, Z + 1.52, 0.045, { n: 7, co: '#59666F', skin: true, cut: true, tag: 1 });
    for (let i = 0; i < 4; i++) for (const d of [-0.07, 0.07]) { const q = EYE + (i + 0.5) / 4 * TAU + d, z = Z + 1.05; pipe([at(side(z) - 0.12, q, z - 0.02), at(side(z) + 0.05, q, z + 0.02)], 0.075, { n: 8, co: INK, mt: METAL }, 0.02, 12, true); }
    for (let i = 0; i < 4; i++) { // the crew lies side by side, backs to the shield
      const x = -0.84 + i * 0.56, P = ([r, t, z]) => at(1, EYE, 0).map((c, j) => j === 2 ? z : (j ? Math.sin(EYE) : Math.cos(EYE)) * r + (j ? Math.cos(EYE) : -Math.sin(EYE)) * (t + x)), h = Math.abs(x) > 0.5 ? 0.74 : 1;
      rbox([-0.5 * h, -0.22, 6.02], [0.62 * h, 0.22, 6.12], 0.03, { n: 4, co: '#3A4650' }, '', 1, P); rbox([0.05 * h, -0.17, 6.12], [0.42 * h, 0.17, 6.34], 0.06, { n: 4, co: ORANGE }, '', 1, P); rbox([-0.42 * h, -0.15, 6.12], [0.05 * h, 0.15, 6.28], 0.05, { n: 4, co: ORANGE }, '', 1, P);
      const c = P([0.56 * h, 0, 0]); turned([c[0], c[1], 0], 2, steps(-1, 1, 8).map((u) => [6.27 + u * 0.13, 0.13 * Math.sqrt(1 - u * u)]), { n: 4, co: WHITE }, 14); }
    { const P = spin(EYE); rbox([-0.25, -0.5, 7.1], [0.25, 0.5, 7.18], 0.03, { n: 5, co: '#16242F' }, '', 1, P); for (const y of [-0.24, 0.24]) rbox([-0.18, y - 0.2, 7.08], [0.18, y + 0.2, 7.1], 0.005, { n: 5, co: '#7FD0F0' }, '', 1, P); for (const y of [-0.45, 0.45]) rod([Math.cos(EYE + TAU / 4) * y, Math.sin(EYE + TAU / 4) * y, 0], 2, 7.18, 7.6, 0.025, { n: 5, co: STEEL }, 8); }
    for (let i = 0; i < 6; i++) { const [x, y] = at(0.62, (i + 0.5) / 6 * TAU, 0); rod([x, y, 0], 2, 7.76, 8.2, 0.13, { n: 2, co: i % 2 ? ORANGE : '#F1EFE8' }, 16); }
    turned(O, 2, [[8.28, 0.38], [8.42, 0.38], [8.42, 0.56], [8.28, 0.56]], { n: 1, co: '#59666F', mt: METAL }, 36); turned(O, 2, [[8.28, 0.8], [8.3, 0.8], [8.3, 0.4], [8.32, 0.37], [8.36, 0]], { n: 1, co: '#C9CFD2', ci: '#C9CFD2', mt: METAL }, 36);
    const M = S.done({ 1: e(0.5, 8.42), 2: e(0.7, 8), 3: e(1.2, 6.7, 0.35), 4: e(0.4, 6.3), 5: e(0.2, 7.12, 0.6), 6: e(1.5, 6.87, 0.75), 7: e(1.62, 6.3), 8: at(1.8, EYE - TAU / 8, 6.05), 9: e(1.7, 6, 0.55), 10: e(1.8, 5.35, -0.3), 11: e(1.8, 3.1), 12: e(1.5, 2.45, -0.25), 13: e(1.5, 3.95, 0.3), 14: at(5, PA, 3), 15: e(0.5, 0.4), 16: e(1.4, 4.9, 0.35) },
      VIEW(k, 8.4, { maxPeel: 2, inner: { 2: 1, 3: 1, 4: 1, 5: 1, 12: 1, 13: 1 }, loose: [], fw: 190, fh: 150, up: [0, 2.2 * k, 0], sp: 0.55, home: { yaw: -0.8, pitch: 0.16 }, narrow: { yaw: -0.8, pitch: 0.16, fw: 180, fh: 150 } }));
    Object.assign(M.tag, { 3: 2, 6: 2, 7: 1, 9: 2, 11: 2 }); return M;
  }
  return { v2, saturn, soyuz, falcon, heavy, starship, capsule };
};
