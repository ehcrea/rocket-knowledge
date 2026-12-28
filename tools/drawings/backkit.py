"""The way back, for the lessons "Coming home" and "Landing a booster". The numbers (B) are read from the exercises' own flights, tools/game/back.js."""
from orbitkit import *

B = json.loads(subprocess.run(['node', '-e', '''const fs = require('fs'), rd = (f) => fs.readFileSync(process.argv[1] + '/tools/' + f, 'utf8');
const [P, A, K] = new Function(rd('phys.js') + rd('game/ascent.js') + rd('game/back.js') + ';return [PHYS, ASCENT, BACK]')(), km = (S, o) => (K.place(S) - o) * P.RE / 1e3;
const trip = (lean, dip) => { const keep = K.CAP.ld, S = K.home(), way = []; K.CAP.ld = lean ? keep : 0; const r = {}; let n = 0, o = 0;
  while (S.phase !== 'end') { const L = A.look(S); if (A.coasting(S) && L.peri < 60e3) { const d = Math.min(5, Math.max(0.2, (L.h - 135e3) / 400)); A.kepler(S, d); S.t += d; S.ang = S.hold + Math.atan2(S.x, S.y); S.up0 = undefined; if (!S.k && L.h < 3e5) K.act.drop(S); continue; }
    if (S.k && !r.in && L.h < 122e3) { r.in = S.t - S.t0; r.vin = L.V; o = K.place(S); } if (r.in && n++ % 600 === 0) way.push([km(S, o), L.h / 1e3, L.V, S.brake]); const was = S.on, op = S.open; K.pilot(S); if (S.on && !was && !r.on) r.on = S.t; if (was && !S.on) r.burn = S.t - r.on; if (S.open && !op) { r.open = L.V; r.hopen = L.h / 1e3; } K.step(S); }
  K.CAP.ld = keep; const L = A.look(S); return { ...r, g: S.gmax, T: K.temp(S.hotmax), v: L.V, dv: 310 * P.G0 * Math.log(S.m0 / (S.m0 - S.st[0].prop + S.prop[0])), way, total: S.t - S.t0 }; };
const fall = (burn) => { const S = K.land(), way = [], r = { at: {} }; let n = 0; while (S.phase !== 'end' && S.t < 900) { const L = A.look(S); if (n++ % 120 === 0) way.push([K.place(S) * P.RE / 1e3, L.h / 1e3, L.V, S.on ? 1 : 0, S.t - S.t0]); const was = S.on, f = S.prop[0]; if (burn) K.pilot(S); if (S.on !== was) (r.sw = r.sw || []).push([S.on, L.h, L.V, f, S.t - S.t0]); K.step(S); } const L = A.look(S); way.push([K.place(S) * P.RE / 1e3, 0, L.V, 0, S.t - S.t0]); return { ...r, way, hot: S.hotmax, hit: S.hit, left: S.prop[0], used: S.used, g: S.gmax }; };
const e = K.early(), q = { x: e.stage.x, y: e.stage.y, vx: e.stage.vx, vy: e.stage.vy, t: e.stage.t }, up = []; let top = 0; for (const T of e.stage.log) up.push(T); const arc = []; { const S = A.start(); let n = 0; while (S.prop[0] > K.KEEP) { if (n++ % 300 === 0) { const L = A.look(S); arc.push([K.place(S) * P.RE / 1e3, L.h / 1e3]); } A.pilot(S); A.step(S); } }
while (true) { const h = Math.hypot(q.x, q.y) - P.RE; top = Math.max(top, h); arc.push([(Math.atan2(q.x, q.y) - A.OMP * q.t) * P.RE / 1e3, h / 1e3]); if (h < 75e3 && h < top - 1000) break; A.kepler(q, 4); q.t += 4; }
const R = P.ROCKET, S = K.land(), one = R.s1.T0 / R.s1.n;
console.log(JSON.stringify({ lean: trip(1), plain: trip(0), down: fall(1), free: fall(0), cut: { h: e.cut.h / 1e3, v: e.cut.V, t: e.stage.t }, top: top / 1e3, arc, keep: K.KEEP, full: R.s1.prop, dry: R.s1.dry, site: S.site * P.RE / 1e3, one, least: K.LAND.least * one, chute: K.CAP.chute, v4: P.round(4e5) }));''', ROOT], capture_output=True, text=True, check=True).stdout)



def pod(x, y, k, turn=0, module=False, fire=0, glow=False):
    """Our capsule, nose up at turn 0 (degrees clockwise); k points per metre, x and y the middle of its base."""
    o = ''
    if fire:
        o += flame(0, 5.1 * k, .9 * k, fire * k)
    if module:
        o += path(f'M{f(-.35 * k)} {f(4.1 * k)} L{f(-.75 * k)} {f(5.1 * k)} H{f(.75 * k)} L{f(.35 * k)} {f(4.1 * k)} Z', '#A98262') + ''.join(rect(a * k, 1.6 * k, 5.2 * k, 1.5 * k, '#3D6FA8', PAPER, 1) + path(' '.join(f'M{f((a + j * 1.3) * k)} {f(1.6 * k)} v{f(1.5 * k)}' for j in (1, 2, 3)), stroke=PAPER, w=.8) for a in (-7.2, 2)) + rect(-1.8 * k, .3 * k, 3.6 * k, 3.8 * k, '#D9DDDB', INK, W, 3) + rect(-1.8 * k, 1 * k, 3.6 * k, .6 * k, NAVY, None)
    o += path(f'M{f(-1.9 * k)} {f(-.6 * k)} L{f(-.85 * k)} {f(-2.9 * k)} L{f(-.8 * k)} {f(-3.3 * k)} H{f(.8 * k)} L{f(.85 * k)} {f(-2.9 * k)} L{f(1.9 * k)} {f(-.6 * k)} Z', WHITE) + path(f'M{f(-1.9 * k)} {f(-.6 * k)} Q{f(-1.8 * k)} {f(-.2 * k)} 0 0 Q{f(1.8 * k)} {f(-.2 * k)} {f(1.9 * k)} {f(-.6 * k)} Z', '#FF9A5A' if glow else '#7A4A36')
    o += ''.join(rect(a * k, -1.95 * k, .5 * k, .6 * k, NAVY, None, 0, 2) for a in (-.75, .25))
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(turn)})">{o}</g>'


def canopy(x, y, r, c=ORANGE):
    """A parachute seen from the side: x, y the middle of its rim."""
    o = path(f'M{f(x - r)} {f(y)} A{f(r)} {f(r * .8)} 0 0 1 {f(x + r)} {f(y)} Z', PAPER)
    return o + path(f'M{f(x - r)} {f(y)} Q{f(x - r * .8)} {f(y - r * .7)} {f(x)} {f(y - r * .8)} Q{f(x - r * .45)} {f(y - r * .55)} {f(x - r * .42)} {f(y)} Z M{f(x + r)} {f(y)} Q{f(x + r * .8)} {f(y - r * .7)} {f(x)} {f(y - r * .8)} Q{f(x + r * .45)} {f(y - r * .55)} {f(x + r * .42)} {f(y)} Z', c, w=1)


def chutes(x, y, r, lines, k):
    """Three parachutes with a capsule below; x, y the middle of the capsule's base."""
    top = y - 3.3 * k
    o = ''
    for a, b in ((-1.02, 0), (1.02, 0), (0, -.35)):
        X, Y = x + a * r, top - lines + b * r
        o += path(' '.join(f'M{f(X + j * r)} {f(Y)} L{f(x)} {f(top)}' for j in (-1, -.42, .42, 1)), stroke='#C9D2DA', w=1) + canopy(X, Y, r)
    return o + pod(x, y, k)


def stage(x, y, s, turn=0, legs=0, fire=0, p='st', fins=False):
    """Our first stage, nose up at turn 0; s points per metre, x and y the end of its nozzles. legs: 0 folded, 1 out."""
    o = flame(0, 0, 1.6 * s, fire * s) if fire else ''
    if legs:
        for d in (-1, 1):
            o += path(f'M{f(d * 2 * s)} {f(-2 * s)} L{f(d * 10.4 * s)} {f(1.1 * s)} M{f(d * 2 * s)} {f(-8.4 * s)} L{f(d * 10.4 * s)} {f(1.1 * s)} M{f(d * 9.2 * s)} {f(1.2 * s)} H{f(d * 11.6 * s)}', stroke='#8FA3B0', w=max(2, .62 * s), extra='stroke-linecap="round"')
    o += part(0, 0, s, p, second=False, nose=False)
    if fins:
        o += ''.join(rect((2.2 if d > 0 else -4.6) * s, -36.2 * s, 2.4 * s, 1.3 * s, '#7F8C94', INK, 1) for d in (-1, 1))
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(turn)})">{o}</g>'


def night(p, w, h, seed, c0=NIGHT, c1=NIGHT2):
    return bg(p, c0, c1, w, h) + stars(26, w, h, seed)


if __name__ == '__main__':
    print({k: v for k, v in B.items() if k not in ('lean', 'plain', 'down', 'free', 'arc')})
    for k in ('lean', 'plain', 'down', 'free'):
        print(k, {a: b for a, b in B[k].items() if a != 'way'}, len(B[k]['way']), B[k]['way'][::12])
