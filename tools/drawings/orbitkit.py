"""Earth, orbits and things that move along them, for the lessons on orbits. The numbers (O) come from phys.js and the launch's own flight."""
import math

from lessonkit import *

O = json.loads(subprocess.run(['node', '-e', '''const fs = require('fs'), rd = (f) => fs.readFileSync(process.argv[1] + '/tools/' + f, 'utf8'), P = new Function(rd('phys.js') + ';return PHYS')(), A = new Function('PHYS', rd('game/ascent.js') + ';return ASCENT')(P);
const S = A.start(), way = [], marks = {}; let n = 0;
while (S.t < 700 && !S.seen) { const L = A.look(S); if (n % 300 === 0 && S.phase !== 'pad') way.push([S.t, L.h / 1e3, (Math.atan2(S.x, S.y) - S.t * A.OMP) * P.RE / 1e3, L.tilt * 180 / Math.PI, L.q, L.V, 0]); if (S.phase !== 'pad') n++; A.pilot(S); A.step(S); }
const L = A.look(S); way.push([S.t, L.h / 1e3, (Math.atan2(S.x, S.y) - S.t * A.OMP) * P.RE / 1e3, 90, 0, L.V, 0]); for (const [k, t, h, v] of S.log) marks[k] = [t, h / 1e3, v];
const up = P.orbit(P.push(P.ring(4e5), 100)), top = P.coast(P.push(P.ring(4e5), 100), up.T / 2), dn = P.orbit(P.push(P.ring(4e5), -100));
console.log(JSON.stringify({ way, marks, qmax: S.qmax, v2: P.round(2e5), v4: P.round(4e5), vgeo: P.round(35786e3), away: P.away(2e5), g4: (P.RE / (P.RE + 4e5)) ** 2, high: up.high / 1e3, vtop: Math.hypot(top.vx, top.vy), vhigh: P.round(up.high), low: dn.low / 1e3, need: P.NEED }));''', ROOT], capture_output=True, text=True, check=True).stdout)
RE = 6371
SKY, GEOC, LOWC, MIDC, EGG = '#7FC4FF', '#F5B04A', '#7BD88F', '#C9A7E8', '#FF9A8A'
LAND = ('M-.62 -.55 C-.4 -.8 -.1 -.74 -.08 -.52 C-.05 -.36 -.24 -.3 -.3 -.12 C-.36 0 -.55 -.06 -.66 -.2 C-.76 -.32 -.74 -.46 -.62 -.55 Z', 'M-.34 .08 C-.12 0 .06 .14 0 .34 C-.06 .54 -.16 .74 -.28 .78 C-.36 .6 -.46 .3 -.34 .08 Z',
        'M.18 -.62 C.4 -.8 .7 -.6 .82 -.34 C.7 -.18 .52 -.3 .42 -.2 C.3 -.12 .14 -.3 .18 -.62 Z', 'M.36 -.04 C.6 -.12 .8 .02 .7 .24 C.62 .46 .5 .56 .42 .4 C.36 .24 .24 .06 .36 -.04 Z')


def earth(cx, cy, r, p, glow=.03):
    return (f'<defs><radialGradient id="{p}e" cx=".36" cy=".32" r=".8"><stop offset="0" stop-color="#7DBBE6"/><stop offset=".55" stop-color="#3F7FB5"/><stop offset="1" stop-color="#173A60"/></radialGradient><clipPath id="{p}c"><circle r="1"/></clipPath></defs>'
            + circ(cx, cy, r * (1 + glow), '#9CD2FF', None, extra='opacity=".28"') + circ(cx, cy, r, f'url(#{p}e)', None)
            + f'<g transform="translate({f(cx)} {f(cy)}) scale({f(r)})" clip-path="url(#{p}c)" fill="#6FA36A" opacity=".85">' + ''.join(f'<path d="{d}"/>' for d in LAND) + '</g>')


def spot(cx, cy, a, e, rot, M):
    """The place on an orbit M turns after its lowest point. a: half the long side; rot: direction of the lowest point, degrees clockwise from up. Moves clockwise."""
    m, E = M * 2 * math.pi, M * 2 * math.pi
    for _ in range(40):
        E -= (E - e * math.sin(E) - m) / (1 - e * math.cos(E))
    q, u, w = math.radians(rot), a * (math.cos(E) - e), a * math.sqrt(1 - e * e) * math.sin(E)
    return cx + u * math.sin(q) + w * math.cos(q), cy - u * math.cos(q) + w * math.sin(q)


def ring(cx, cy, a, e=0, rot=0, c=UP, w=3, extra=''):
    q = math.radians(rot)
    x, y = cx - a * e * math.sin(q), cy + a * e * math.cos(q)
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(a * math.sqrt(1 - e * e))}" ry="{f(a)}" transform="rotate({f(rot)} {f(x)} {f(y)})" fill="none" stroke="{c}" stroke-width="{f(w)}"{" " + extra if extra else ""}/>'


def arc(cx, cy, a, e, rot, M0, M1, c=UP, w=3, extra='', n=40):
    pts = [spot(cx, cy, a, e, rot, M0 + (M1 - M0) * i / n) for i in range(n + 1)]
    return path('M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in pts), stroke=c, w=w, extra=extra)


DASH = 'stroke-dasharray="7 7"'


class Motion:
    """Collects the movement of one lesson: every mover follows its orbit as the real one would, fast below and slow above."""

    def __init__(self, name):
        self.name, self.css, self.n = name, [], 0

    def mover(self, icon, cx, cy, a, e=0, rot=0, dur=8, rest=.12, M0=0, M1=1, n=36, how='linear infinite'):
        self.n += 1
        k = f'{self.name}{self.n}'
        steps = ''.join(f'{f(100 * i / n)}%{{transform:translate({f(x)}px,{f(y)}px)}}' for i in range(n + 1) for x, y in [spot(cx, cy, a, e, rot, M0 + (M1 - M0) * i / n)])
        self.css.append(f'@@keyframes {k}{{{steps}}}~ .{k}{{animation:{k} {f(dur)}s {how}}}')
        x, y = spot(cx, cy, a, e, rot, rest)
        return f'<g class="{k}" style="transform:translate({f(x)}px,{f(y)}px)">{icon}</g>'

    def rule(self, s):
        self.css.append(s)


def sat(k=1, c=PAPER):
    return f'<g transform="scale({k})">' + rect(-19, -5, 12, 10, '#4C86BF', PAPER, 1) + rect(7, -5, 12, 10, '#4C86BF', PAPER, 1) + rect(-6, -7, 12, 14, c, INK, 1.2, 2) + '</g>'


def dot(c=PAPER, r=8):
    return circ(0, 0, r, c, INK, 1.8)


def station(k=1):
    return f'<g transform="scale({k})">' + path('M-34 0 H34', stroke=STEEL, w=4) + ''.join(rect(x, y, 9, 20, '#C58A3A', INK, 1) for x in (-34, -22, 13, 25) for y in (-23, 3)) + rect(-10, -7, 20, 14, PAPER, INK, 1.4, 4) + '</g>'


def capsule(k=1):
    return f'<g transform="scale({k})">' + path('M-9 9 L-5 -8 H5 L9 9 Z', PAPER, INK, 1.4) + rect(-9, 9, 18, 9, STEEL, INK, 1.2) + '</g>'


def tick(x0, y0, x1, y1, c=PAPER):
    return path(f'M{f(x0)} {f(y0)} L{f(x1)} {f(y1)}', stroke=c, w=2) + circ(x0, y0, 3.5, c, None)


def dart(x, y, deg, n, c, w=9):
    """An arrow n long that starts at x, y and points deg clockwise from up."""
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(deg)})">{arrow(0, 0, -n, c, w)}</g>'


def km(v):
    return f'{v:,.0f} km'


def clock(t):
    return f'{int(t // 60)}:{int(t % 60):02d}'
