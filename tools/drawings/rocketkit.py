"""Shared pieces for the real rockets: shapes turned from an outline, tanks, engines, numbered spots, checks and publishing.

An outline is a list of (metre above the nozzle ends, radius in metres). The 3D models in tools/m3d use the same metres.
"""
import math

from kit import *


def curve(pts, n=8):
    """A smooth line through the points (Catmull-Rom), as a longer list of points."""
    out = []
    for i in range(len(pts) - 1):
        p = [pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(len(pts) - 1, i + 2)]]
        for k in range(n):
            u = k / n
            out.append(tuple(.5 * (2 * p[1][a] + (p[2][a] - p[0][a]) * u + (2 * p[0][a] - 5 * p[1][a] + 4 * p[2][a] - p[3][a]) * u * u + (3 * p[1][a] - p[0][a] - 3 * p[2][a] + p[3][a]) * u ** 3) for a in (0, 1)))
    return out + [pts[-1]]


class Body(Side):
    """A rocket lying down, nose to the right. y0 is its centre line."""

    def turned(self, pts, fill, stroke=INK, w=W, y=0, extra=''):
        X, Y = self.X, self.Y
        up = [(X(m), Y(y + r)) for m, r in pts]
        lo = [(X(m), Y(y - r)) for m, r in reversed(pts)]
        return path('M' + ' L'.join(f'{f(a)} {f(b)}' for a, b in up + lo) + ' Z', fill, stroke, w, extra)

    def flat(self, pts, fill, stroke=INK, w=W, extra=''):
        """A shape given by (metre along, metre up)."""
        return path('M' + ' L'.join(f'{f(self.X(m))} {f(self.Y(y))}' for m, y in pts) + ' Z', fill, stroke, w, extra)

    def seams(self, ms, r, stroke='#8E999E', w=.7):
        r = r if callable(r) else (lambda m, q=r: q)
        return path(' '.join(f'M{f(self.X(m))} {f(self.Y(r(m)))} V{f(self.Y(-r(m)))}' for m in ms), stroke=stroke, w=w, extra='opacity=".75"')

    def tank(self, a, b, r, fill, y=0, bow=.35, level=.93, bow1=None):
        """A tank with curved ends, filled up to level; bow: how far the lower end bulges, in metres (negative: inward)."""
        X, Y = self.X, self.Y
        b1 = bow if bow1 is None else bow1
        t, bo, mid = f(Y(y + r)), f(Y(y - r)), f(Y(y))
        end = lambda m, q: f'Q{f(X(m + 2 * q))} {mid} '
        m = a + (b - a) * level
        o = path(f'M{f(X(a))} {t} H{f(X(b))} {end(b, b1)}{f(X(b))} {bo} H{f(X(a))} {end(a, -bow)}{f(X(a))} {t} Z', '#E9EEF0', None)
        o += path(f'M{f(X(a))} {t} H{f(X(m))} V{bo} H{f(X(a))} {end(a, -bow)}{f(X(a))} {t} Z', self.g(fill), None) if level < 1 else path(f'M{f(X(a))} {t} H{f(X(b))} {end(b, b1)}{f(X(b))} {bo} H{f(X(a))} {end(a, -bow)}{f(X(a))} {t} Z', self.g(fill), None)
        return o + path(f'M{f(X(a))} {t} H{f(X(b))} {end(b, b1)}{f(X(b))} {bo} H{f(X(a))} {end(a, -bow)}{f(X(a))} {t} Z', w=1.8)

    def motor(self, a, L, r, y=0, cut=False, fill='bz', chamber=.42):
        """An engine: nozzle end at metre a with radius r, L metres long with its chamber."""
        n = L * (1 - chamber)
        o = self.bell(a, a + n, r * .3, r, self.g(fill), y, 1.1)
        if cut:
            o += self.flat([(a, y + r * .78), (a + n * .55, y + r * .5), (a + n, y + r * .16), (a + n, y - r * .16), (a + n * .55, y - r * .5), (a, y - r * .78)], '#F6C27A', None)
        o += rect(self.X(a + n), self.Y(y + r * .42), L * chamber * self.s, r * .84 * self.s, self.g('mt'), sw=1.1, rx=2.5)
        if cut:
            o += rect(self.X(a + n) + 2, self.Y(y + r * .24), L * chamber * self.s * .7, r * .48 * self.s, '#F08A3C', None, rx=2)
        return o


def person(x, y, h, color='#F08A3C'):
    """A standing person, h units tall, feet at y."""
    k = h / 25.4
    return circ(x, y - 22.6 * k, 2.8 * k, '#F0D2B4', None) + path(f'M{f(x - 3.4 * k)} {f(y)} L{f(x - 2.9 * k)} {f(y - 14 * k)} Q{f(x - 4 * k)} {f(y - 19 * k)} {f(x)} {f(y - 19.4 * k)} Q{f(x + 4 * k)} {f(y - 19 * k)} {f(x + 2.9 * k)} {f(y - 14 * k)} L{f(x + 3.4 * k)} {f(y)} H{f(x + .8 * k)} L{f(x)} {f(y - 12 * k)} L{f(x - .8 * k)} {f(y)} Z', color, None)


def plan_grid(p, h=440, w=1000):
    return '<defs>' + shade(p + 'bg', [(0, '#101F36'), (1, '#22344F')]) + '</defs>' + rect(0, 0, w, h, f'url(#{p}bg)', None) + path(''.join(f'M{x} 0 V{h} ' for x in range(50, w, 50)) + ''.join(f'M0 {y} H{w} ' for y in range(40, h, 50)), stroke='#FFFFFF', w=.6, extra='opacity=".06"')


def hall(p, floor=262):
    """A museum hall, seen from the side."""
    b = '<defs>' + shade(p + 'wl', [(0, '#1B2940'), (.7, '#33435E'), (1, '#41526D')]) + shade(p + 'fl', [(0, '#59606C'), (1, '#2C333F')]) + '</defs>' + rect(0, 0, 1000, floor, f'url(#{p}wl)', None)
    b += path(''.join(f'M{x} 0 V{floor} ' for x in range(60, 1000, 176)), stroke='#101B2C', w=5, extra='opacity=".5"') + path(f'M0 26 H1000 M0 40 H1000 ' + ''.join(f'M{x} 26 L{x + 44} 40 L{x + 88} 26 ' for x in range(-28, 1000, 88)), stroke='#101B2C', w=2, extra='opacity=".55"')
    for x in range(148, 1000, 176):
        b += path(f'M{x} 40 L{x - 66} {floor} H{x + 66} Z', '#FFF3D0', None, extra='opacity=".06"') + rect(x - 9, 40, 18, 5, '#FFE9B8', None)
    return b + rect(0, floor, 1000, 340 - floor, f'url(#{p}fl)', None) + path(f'M0 {floor} H1000', stroke='#8A93A1', w=1.5)


def space(p, n=90, seed=3):
    b = '<defs>' + shade(p + 'sp', [(0, '#050B18'), (.7, '#0E2140'), (1, '#1C3F6B')]) + f'<radialGradient id="{p}ea" cx=".5" cy="0" r="1"><stop offset="0" stop-color="#7FC4EA"/><stop offset=".12" stop-color="#3F86BC"/><stop offset="1" stop-color="#123A66"/></radialGradient></defs>'
    b += rect(0, 0, 1000, 340, f'url(#{p}sp)', None) + stars(n, 1000, 270, seed) + path('M-20 334 Q500 246 1020 334 V360 H-20 Z', f'url(#{p}ea)', '#BFE6FA', 2.5)
    return b


class Sheets:
    """The drawings of one rocket with their numbered spots."""

    def __init__(self, rid):
        self.id, self.views, self.spots = rid, {}, {}

    def spot(self, v, n, box, at, to=None):
        """box: [x, y, w, h] of the part; at: where its number stands; to: the point a leader line runs to."""
        self.spots.setdefault(v, []).append([n, *[round(b, 1) for b in box], *[round(b, 1) for b in at]] + ([round(b, 1) for b in to] if to else []))

    def svg(self, v, h, body, w=1000):
        lines = ''.join(path(f'M{f(z[5])} {f(z[6])} L{f(z[7])} {f(z[8])}', stroke='#F3F0E8', w=1.6) + circ(z[7], z[8], 2.6, '#F3F0E8', INK, .8) for z in self.spots[v] if len(z) > 7)
        self.views[v] = dict(w=w, h=h, svg=f'<svg class="rk-dr" viewBox="0 0 {w} {h}" aria-hidden="true">{body}<g class="lead">{lines}</g></svg>')

    def check(self, parts):
        bad = []
        for v, zs in self.spots.items():
            w, h = self.views[v]['w'], self.views[v]['h']
            for i, z in enumerate(zs):
                n, x, y, bw, bh, bx, by = z[:7]
                if not (14 <= bx <= w - 14 and 14 <= by <= h - 14):
                    bad.append(f'{v} {n}: number outside the picture ({bx}, {by})')
                if x < -4 or y < 0 or x + bw > w + 1 or y + bh > h:
                    bad.append(f'{v} {n}: box outside the picture {z[1:5]}')
                px, py = z[7:9] if len(z) > 7 else (bx, by)
                if not (x - 1 <= px <= x + bw + 1 and y - 1 <= py <= y + bh + 1):
                    bad.append(f'{v} {n}: points beside its part')
                for q in zs[i + 1:]:
                    d = math.hypot(q[5] - bx, q[6] - by)
                    if d < 30:
                        bad.append(f'{v} {n} and {q[0]}: numbers {d:.0f} apart')
        seen = {z[0] for zs in self.spots.values() for z in zs}
        bad += [f'part {n} is in no drawing' for n in parts if n not in seen]
        assert not bad, self.id + '\n' + '\n'.join(bad)

    def publish(self, T, **about):
        """draw/<id>.js and the entry in the design file. T: {number: (name, text)}"""
        self.check(T)
        size = publish(self.id, {f'{self.id}-{v}': d['svg'] for v, d in self.views.items()})
        entry = {'id': self.id, **about, 'list': [T[n][0] for n in sorted(T)], 'text': [T[n][1] for n in sorted(T)],
                 'views': {v: {'w': d['w'], 'h': d['h'], 'spots': self.spots[v]} for v, d in self.views.items()}}
        install('R:' + self.id, js(entry) + ',')
        print(f'{self.id}: {len(T)} parts, drawings {size:,} bytes')
