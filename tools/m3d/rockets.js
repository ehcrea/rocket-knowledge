// Whole rockets in 3D. In metres: z up from the end of the nozzles, x and y across. The same metres as the drawings and phys.js.
(window.RK3D = window.RK3D || {}).rockets = (K) => {
  const { yard, METAL, MATTE, steps } = K, TAU = 2 * Math.PI;
  const WHITE = '#F1EFE8', NAVY = '#2B4356', DARK = '#3A4650', STEEL = '#A9B4BA', BRONZE = '#A98262', ORANGE = '#E07B2A', LOX = '#A9D3E6', FUEL = '#E3A95B', HE = '#8FB59A', GOLD = '#D9B25A', INK = '#16242F';

  // Our own reusable rocket. Peel: 1 opens the side that faces the eye, 2 takes the skin off, 3 the fuel and the oxygen.
  function reusable() {
    const k = 4, R = 2.2;
    const lift = (z) => [0, 0, z], EX = { 1: lift(24), 2: lift(24), 3: lift(15), 4: lift(12), 5: lift(12), 6: lift(12), 7: lift(12), 8: lift(12), 9: lift(4), 10: lift(4), 11: lift(4) };
    const S = yard(0, k, EX), { A, turned, rod, rbox, pipe } = S, put = (n, dz) => [0, dz * k, 0];
    const at = (r, a, z) => [r * Math.cos(a), r * Math.sin(a), z], O = [0, 0, 0];
    // a sleeve of skin with an inside; it is what opens
    const skin = (z0, z1, n, co, r0, r1, more) => {
      const r = r0 || R, q = r1 || r, sg = 40, sm = 'k' + n + z0;
      for (let j = 0; j < sg; j++) { const a = j / sg * TAU, b = (j + 1) / sg * TAU; A([at(r, a, z0), at(r, b, z0), at(q, b, z1), at(q, a, z1)], Object.assign({ n, co, ci: '#C9CFCF', nl: true, sm, cut: true, skin: true, ref: [0, 0, (z0 + z1) / 2] }, more)); }
    };
    const dome = (z, h, n, co, o) => { for (const s of [1]) turned(O, 2, steps(0, 1, 6).map((u) => [z + h * Math.cos(u * Math.PI / 2) * -1, (R - 0.12) * Math.sin(u * Math.PI / 2)]).map(([a, r]) => [a, Math.max(r, 0)]), Object.assign({ n, co, ci: co }, o), 32); };
    const seam = (z, co, ex) => turned(O, 2, [[z - 0.05, R], [z - 0.05, R + 0.025], [z + 0.05, R + 0.025], [z + 0.05, R]], { n: 0, co: co || '#B7BDBD', tag: 1, ex }, 40);
    // an engine: the inside of the bell first, going down, then the outside going up
    const engine = (x, y, z, s, n, co, bell) => {
      const p = (a, r) => [z + a * s, r * s];
      turned([x, y, 0], 2, [p(1.45, 0.12), p(1.2, 0.17), p(0.8, 0.35), p(0.4, 0.46), p(0, 0.53), p(0, 0.56), p(0.4, 0.5), p(0.8, 0.39), p(1.2, 0.22), p(1.5, 0.16)], { n: bell, co, mt: METAL }, 26);
      rod([x, y, 0], 2, z + 1.5 * s, z + 2.1 * s, 0.3 * s, { n, co: STEEL, mt: METAL }, 18);
      rod([x + 0.4 * s, y, 0], 2, z + 1.45 * s, z + 2 * s, 0.13 * s, { n, co: '#7F8C94', mt: METAL }, 12);
      for (const h of [0.35, 0.75]) turned([x, y, 0], 2, [p(h, 0.5 - h * 0.13), p(h, 0.55 - h * 0.13), p(h + 0.05, 0.55 - h * 0.13), p(h + 0.05, 0.5 - h * 0.13)], { n: bell, co: '#7C5D45', mt: METAL }, 26);
    };
    // ---- first stage
    engine(0, 0, 0, 1, 18, BRONZE, 19);
    for (let i = 0; i < 6; i++) { const a = i / 6 * TAU; engine(1.42 * Math.cos(a), 1.42 * Math.sin(a), 0, 1, 18, BRONZE, 19); }
    turned(O, 2, [[1.36, R - 0.02], [1.5, R - 0.02]], { n: 21, co: '#6B4A3A', mt: MATTE }, 40);
    skin(1.5, 4, 17, NAVY);
    turned(O, 2, [[2.5, 1.95], [2.7, 1.95]], { n: 17, co: '#8E9CA5', mt: METAL }, 32);
    for (let i = 0; i < 12; i++) { const a = i / 12 * TAU, b = (i + 1) / 12 * TAU; pipe([at(i % 2 ? 1.9 : 1.1, a, 2.7), at(i % 2 ? 1.1 : 1.9, b, 3.95)], 0.07, { n: 17, co: STEEL, mt: METAL }, 0.1, 6, true); }
    skin(4, 14.4, 13, WHITE); skin(14.4, 29.3, 12, WHITE); skin(29.3, 30.3, 12, ORANGE, R + 0.012); skin(30.3, 31.6, 12, WHITE);
    for (const z of [8.4, 14.4, 19.6, 24.8]) seam(z);
    const liquid = (z0, z1, n, co) => turned(O, 2, [[z0, 2.02], [z1, 2.02]], { n, co, tag: 3 }, 36);
    liquid(4.9, 13.9, 13, FUEL); liquid(15, 30, 12, LOX);
    dome(14.75, 0.8, 14, '#C3CCD0'); dome(4.75, 0.7, 0, '#C3CCD0'); turned(O, 2, [[30.6, R - 0.12], [31, 1.7], [31.2, 0.9], [31.25, 0]], { n: 0, co: '#C3CCD0' }, 32);
    rod(O, 2, 2.75, 15.4, 0.26, { n: 15, co: STEEL, mt: METAL }, 20);
    for (const z of [5.9, 8, 10.1, 12.2, 17, 19.4, 21.8, 24.2]) turned(O, 2, [[z, R - 0.1], [z, R - 0.42], [z + 0.1, R - 0.42], [z + 0.1, R - 0.1]], { n: 23, co: '#8E9CA5', mt: METAL }, 36);
    const bottle = (x, y, z, h, r, n, ex) => turned([x, y, 0], 2, steps(-1, 1, 10).map((u) => [z + u * h, r * Math.sqrt(Math.max(0, 1 - Math.pow(Math.abs(u), 3)))]), { n, co: HE, ex }, 18);
    for (const z of [26.6, 28.9]) for (let i = 0; i < 4; i++) { const a = (i + 0.5) / 4 * TAU; bottle(1.2 * Math.cos(a), 1.2 * Math.sin(a), z, 0.95, 0.46, 16); }
    // legs at 0, 90, 180 and 270 degrees; the grid fins stand between them
    for (let i = 0; i < 4; i++) {
      const a = i / 4 * TAU, c = Math.cos(a), s = Math.sin(a), P = (r, t, z) => [r * c - t * s, r * s + t * c, z];
      const rows = [[1.75, 0.8, 0.62], [4, 0.72, 0.5], [7.4, 0.48, 0.32], [10.8, 0.18, 0.14]].map(([z, w, d]) => [[R * 0.93, -w - 0.12], [R + d * 0.8, -w], [R + d, 0], [R + d * 0.8, w], [R * 0.93, w + 0.12]].map(([r, t]) => P(r, t, z)));
      for (let m = 1; m < rows.length; m++) for (let j = 1; j < 5; j++) A([rows[m - 1][j - 1], rows[m - 1][j], rows[m][j], rows[m][j - 1]], { n: 20, co: NAVY, nl: true, ref: P(R - 1, 0, 6) });
      A(rows[0], { n: 20, co: DARK, ref: P(R, 0, 5) }); A(rows[3], { n: 20, co: DARK, ref: P(R, 0, 5) });
    }
    skin(31.6, 37, 9, NAVY);
    for (let i = 0; i < 4; i++) {
      const a = (i + 0.5) / 4 * TAU, c = Math.cos(a), s = Math.sin(a), P = ([r, t, z]) => [r * c - t * s, r * s + t * c, z], o = { n: 10, co: '#7F8C94', mt: METAL }, bx = (lo, hi) => rbox(lo, hi, 0.03, o, '', 1, P);
      for (const u of steps(-1.1, 1.1, 6)) bx([R + 0.03, u - 0.04, 33.2], [R + 0.3, u + 0.04, 35.4]);
      for (const u of steps(33.2, 35.4, 6)) bx([R + 0.03, -1.1, u - 0.04], [R + 0.3, 1.1, u + 0.04]);
      bx([R - 0.1, -0.3, 35.4], [R + 0.4, 0.3, 35.75]);
      const b = i / 4 * TAU, Q = ([r, t, z]) => [r * Math.cos(b) - t * Math.sin(b), r * Math.sin(b) + t * Math.cos(b), z]; rbox([R - 0.1, -0.27, 36], [R + 0.14, 0.27, 36.55], 0.05, { n: 11, co: WHITE }, '', 1, Q);
      for (const t of [-0.12, 0.12]) rbox([R + 0.12, t - 0.06, 36.2], [R + 0.17, t + 0.06, 36.35], 0.01, { n: 11, co: INK }, '', 1, Q);
    }
    // ---- second stage
    engine(0, 0, 33, 1.9, 7, STEEL, 8);
    skin(37, 40.6, 6, WHITE); skin(40.6, 45.4, 5, WHITE); seam(40.6, null, put(0, 12));
    liquid(37.7, 40.2, 6, FUEL); liquid(41.1, 44.4, 5, LOX); dome(40.95, 0.7, 0, '#C3CCD0', { ex: put(0, 12) }); dome(37.6, 0.5, 0, '#C3CCD0', { ex: put(0, 12) });
    turned(O, 2, [[44.7, R - 0.12], [45, 1.6], [45.1, 0]], { n: 0, co: '#C3CCD0', ex: put(0, 12) }, 32); rod(O, 2, 36.9, 41.4, 0.16, { n: 0, co: STEEL, mt: METAL, ex: put(0, 12) }, 16);
    for (let i = 0; i < 4; i++) { const a = (i + 0.5) / 4 * TAU; bottle(1.3 * Math.cos(a), 1.3 * Math.sin(a), 43.5, 0.7, 0.4, 16, put(16, 12)); }
    skin(45.4, 46.2, 4, NAVY);
    for (let i = 0; i < 6; i++) { const a = (i + 0.5) / 6 * TAU, P = ([r, t, z]) => [r * Math.cos(a) - t * Math.sin(a), r * Math.sin(a) + t * Math.cos(a), z]; rbox([1.5, -0.4, 45.5], [2, 0.4, 46.05], 0.06, { n: 4, co: '#6FBF7C' }, '', 1, P); }
    // the cable duct runs along both stages, clear of the legs
    const da = 0.32 * TAU, D = ([r, t, z]) => [r * Math.cos(da) - t * Math.sin(da), r * Math.sin(da) + t * Math.cos(da), z];
    rbox([R - 0.05, -0.16, 4.2], [R + 0.14, 0.16, 31.4], 0.05, { n: 22, co: '#D5D8D4', tag: 2 }, '', 1, D); rbox([R - 0.05, -0.16, 37.2], [R + 0.14, 0.16, 45.2], 0.05, { n: 22, co: '#D5D8D4', tag: 2, ex: put(22, 12) }, '', 1, D);
    // ---- payload and fairing
    turned(O, 2, [[46.2, 1.6], [47.35, 0.95]], { n: 3, co: STEEL, mt: METAL }, 32);
    rbox([-1.1, -1.1, 47.4], [1.1, 1.1, 51.5], 0.1, { n: 2, co: GOLD, mt: METAL });
    for (const s of [1, -1]) for (let j = 0; j < 3; j++) { rbox([-1, s * (1.28 + j * 0.14) - 0.04, 47.7], [1, s * (1.28 + j * 0.14) + 0.04, 51.2], 0.02, { n: 2, co: '#2F5F8F' }); }
    turned(O, 2, [[52.15, 0], [52.2, 0.5], [52.6, 1], [52.7, 1], [52.3, 0.5], [52.2, 0]], { n: 2, co: WHITE }, 24); rod(O, 2, 51.5, 52.2, 0.12, { n: 2, co: STEEL }, 10);
    const cone = [[46.2, R], [47.2, 2.55], [50, 2.55], [52, 2.55], [53.4, 2.44], [54.6, 2.14], [55.6, 1.66], [56.4, 1.02], [56.85, 0.46], [57, 0]], F = 40, SEAM = 0.72 + TAU / 4;
    for (let i = 1; i < cone.length; i++) for (let j = 0; j < F; j++) {
      const a = j / F * TAU, b = (j + 1) / F * TAU, m = (a + b) / 2, [z0, r0] = cone[i - 1], [z1, r1] = cone[i], side = Math.cos(m - SEAM) > 0 ? 1 : -1; // two half shells, which fold away to either side
      const out = [side * Math.cos(SEAM) * 5, side * Math.sin(SEAM) * 5];
      A([at(r0, a, z0), at(r0, b, z0), at(r1, b, z1), at(r1, a, z1)], { n: 1, co: WHITE, ci: '#BFC6C8', nl: true, sm: 'fair', cut: true, skin: true, ref: [0, 0, z0 - 2], ex: [out[1] * k, 21 * k, out[0] * k] });
    }
    // what opens: a third of the skin on the side that faces the eye; then all of it
    const EYE = 0.72, open = (x, y) => Math.cos(Math.atan2(y, x) - EYE) > Math.cos(TAU / 6.2);
    S.cut(1, (x, y) => open(x, y)); S.cut(2, () => true);
    const e = (r, z, d) => { const a = EYE + (d || 0); return [r * Math.cos(a), r * Math.sin(a), z]; };
    const M = S.done({ 1: e(2.5, 53), 2: e(1.5, 49.6), 3: e(1.4, 46.7, 0.9), 4: e(2.2, 45.8, -0.5), 5: e(2.2, 43), 6: e(2.2, 38.9), 7: e(0.5, 36.5), 8: e(1, 33.8, 0.6), 9: e(2.2, 32.2, -0.7), 10: e(2.5, 34.3), 11: at(2.35, 0, 36.3), 12: e(2.2, 22), 13: e(2.2, 11.4), 14: e(1.9, 14.55, 0.5), 15: e(0.3, 7), 16: e(1.6, 27.8, 0.15), 17: e(2.2, 3), 18: e(1.75, 1.75, -0.45), 19: e(1.9, 0.5, 0.35), 20: at(2.75, 0, 5.4), 21: e(2.1, 1.42, 1), 22: at(2.35, da, 25), 23: e(1.8, 19.4, -0.6) },
      { maxPeel: 3, inner: { 2: 1, 3: 1, 7: 1, 8: 1, 14: 1, 15: 3, 16: 3, 23: 3 }, loose: [2, 3, 7, 8], T: [0, 28.5 * k, 0], up: [0, 11 * k, 0], D: 900, fw: 96, fh: 246, sp: 0.42, home: { yaw: -0.8, pitch: 0.16 }, narrow: { yaw: -0.8, pitch: 0.16, fw: 60, fh: 246 } });
    M.anch[1][1] = [-Math.sin(SEAM) * 5 * k, 21 * k, -Math.cos(SEAM) * 5 * k]; // the number of the fairing moves with its left half
    Object.assign(M.tag, { 1: 2, 5: 3, 6: 3, 9: 2, 12: 3, 13: 3, 22: 2 }); // from this peel step on nothing of the part is left; until then it keeps its number
    return M;
  }
  return { reusable };
};
