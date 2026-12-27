"""Shared drawing helpers: a rocket lying on its side (nose to the right), colours, shades, and writing into the design file.

Places along the rocket are in metres above the nozzle ends, so the drawing, the 3D model and phys.js share one scale.
"""
import json
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
MAIN = os.path.join(ROOT, 'design', 'project', 'Main.dc.html')
INK, PAPER, ORANGE, RUST = '#0B2233', '#F3F0E8', '#E07B2A', '#B8441A'
WHITE, NAVY, STEEL, DARK = '#F1EFE8', '#22384A', '#A9B4BA', '#3A4650'
LOX, FUEL, HELIUM = '#A9D3E6', '#E3A95B', '#8FB59A'
W = 1.4  # line width


def f(v):
    return ('%.1f' % v).rstrip('0').rstrip('.') if '.' in '%.1f' % v else '%.1f' % v


def path(d, fill='none', stroke=INK, w=W, extra=''):
    st = f' stroke="{stroke}" stroke-width="{f(w)}"' if stroke else ''
    return f'<path d="{d}" fill="{fill}"{st}{" " + extra if extra else ""}/>'


def rect(x, y, w, h, fill, stroke=INK, sw=W, rx=0, extra=''):
    st = f' stroke="{stroke}" stroke-width="{f(sw)}"' if stroke else ''
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}"{f" rx={chr(34)}{f(rx)}{chr(34)}" if rx else ""} fill="{fill}"{st}{" " + extra if extra else ""}/>'


def circ(x, y, r, fill, stroke=INK, sw=W, extra=''):
    st = f' stroke="{stroke}" stroke-width="{f(sw)}"' if stroke else ''
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{st}{" " + extra if extra else ""}/>'


def text(x, y, s, size=15, fill=INK, anchor='start', weight=600, extra=''):
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{f(size)}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{" " + extra if extra else ""}>{s}</text>'


def shade(i, stops, x2=0, y2=1, x1=0, y1=0):
    return (f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'
            + ''.join(f'<stop offset="{o}" stop-color="{c}"{f" stop-opacity={chr(34)}{a[0]}{chr(34)}" if a else ""}/>' for o, c, *a in stops) + '</linearGradient>')


def defs(p):
    """Shades for one drawing; p keeps the names of two drawings on one page apart."""
    return ('<defs>'
            + shade(p + 'wh', [(0, '#CFD2CF'), (.18, '#FFFFFF'), (.45, '#EFEDE6'), (.8, '#B9BDBD'), (1, '#8F989C')])
            + shade(p + 'nv', [(0, '#1B2E3D'), (.2, '#4C6679'), (.5, '#2B4356'), (1, '#0E1D29')])
            + shade(p + 'or', [(0, '#C96A20'), (.2, '#F5A25A'), (.5, '#E07B2A'), (1, '#8E4413')])
            + shade(p + 'mt', [(0, '#7F8C94'), (.22, '#E4EAED'), (.5, '#A9B4BA'), (1, '#59666F')])
            + shade(p + 'bz', [(0, '#5F4A3A'), (.25, '#C9A27E'), (.5, '#8D6D52'), (1, '#3B2C22')])
            + shade(p + 'lx', [(0, '#8FC2DA'), (.3, '#CDE7F2'), (1, '#7FB3CC')])
            + shade(p + 'fu', [(0, '#D08F3C'), (.3, '#F2C688'), (1, '#BE7E30')])
            + '</defs>')


class Side:
    """Our rocket lying down: s units per metre, metre 0 at x0, centre line at y0."""
    R, RF = 2.2, 2.55  # body and fairing radius, metres

    def __init__(self, s, x0, y0, p):
        self.s, self.x0, self.y0, self.p = s, x0, y0, p

    def X(self, m):
        return self.x0 + m * self.s

    def Y(self, r):
        return self.y0 - r * self.s

    def g(self, name):
        return f'url(#{self.p}{name})'

    def tube(self, a, b, fill, r=None, r2=None, stroke=INK):
        r = r or self.R
        r2 = r2 or r
        X, Y = self.X, self.Y
        return path(f'M{f(X(a))} {f(Y(r))} L{f(X(b))} {f(Y(r2))} V{f(Y(-r2))} L{f(X(a))} {f(Y(-r))} Z', fill, stroke)

    def bell(self, a, b, r0, r1, fill, y=0, w=W):
        """An engine nozzle: wide end at a (radius r1), throat at b (radius r0), centre y metres above the centre line."""
        X, Y, k = self.X, self.Y, (b - a) * .45
        return path(f'M{f(X(a))} {f(Y(y + r1))} C{f(X(a + k * 1.3))} {f(Y(y + r1 * .93))} {f(X(b - k * .5))} {f(Y(y + r0 * 1.7))} {f(X(b))} {f(Y(y + r0))} '
                    f'V{f(Y(y - r0))} C{f(X(b - k * .5))} {f(Y(y - r0 * 1.7))} {f(X(a + k * 1.3))} {f(Y(y - r1 * .93))} {f(X(a))} {f(Y(y - r1))} Z', fill, w=w)

    def fairing_d(self, off=0, half=0):
        """Outline of the nose cone, from metre 46 to 57; half: 1 upper shell, -1 lower shell."""
        X, Y, r, q = self.X, self.Y, self.R, self.RF
        up = f'M{f(X(46.2 + off))} {f(Y(r))} L{f(X(47.2 + off))} {f(Y(q))} H{f(X(52 + off))} C{f(X(54.6 + off))} {f(Y(q))} {f(X(56.4 + off))} {f(Y(q * .52))} {f(X(57 + off))} {f(Y(0))}'
        if half == 0:
            return up + f' C{f(X(56.4 + off))} {f(Y(-q * .52))} {f(X(54.6 + off))} {f(Y(-q))} {f(X(52 + off))} {f(Y(-q))} H{f(X(47.2 + off))} L{f(X(46.2 + off))} {f(Y(-r))} Z'
        s = up + f' H{f(X(46.2 + off))} Z'
        return s

    def leg(self, sgn):
        """A folded landing leg on the upper (1) or lower (-1) edge."""
        X, Y, r = self.X, self.Y, self.R
        return path(f'M{f(X(1.7))} {f(Y(sgn * r))} L{f(X(2.1))} {f(Y(sgn * (r + .62)))} L{f(X(4))} {f(Y(sgn * (r + .5)))} L{f(X(10.6))} {f(Y(sgn * (r + .16)))} L{f(X(11))} {f(Y(sgn * r))} Z', self.g('nv'))

    def fin(self, sgn):
        X, Y, r = self.X, self.Y, self.R
        a, b = X(33.4), X(35.6)
        y0, y1 = Y(sgn * r), Y(sgn * (r + .34))
        return rect(a, min(y0, y1), b - a, abs(y1 - y0), DARK) + rect(b, min(y0, y1) - 1, self.s * .35, abs(y1 - y0) + 2, STEEL)

    def lattice(self, m0, m1, r0, r1, n=6):
        """A grid fin seen flat on."""
        X, Y = self.X, self.Y
        x0, x1, y0, y1 = X(m0), X(m1), Y(r1), Y(r0)
        o = rect(x0, y0, x1 - x0, y1 - y0, '#5C6B75')
        for i in range(1, n):
            u = i / n
            o += path(f'M{f(x0 + (x1 - x0) * u)} {f(y0)} V{f(y1)} M{f(x0)} {f(y0 + (y1 - y0) * u)} H{f(x1)}', w=.8, stroke='#1B2A36')
        return o

    def outside(self, legs=True, nose=True, first=True, second=True, flame=False):
        """The whole rocket from the side."""
        X, Y, g, r = self.X, self.Y, self.g, self.R
        o = ''
        if first:
            for y in (-1.45, 1.45, -.72, .72, 0):
                o += self.bell(0, 1.5, .22, .56, g('bz'), y, 1.1)
            o += self.tube(1.4, 4, g('nv'))
            o += self.tube(4, 31.6, g('wh'))
            for m in (6.2, 8.4, 10.6, 12.8, 14.4, 17, 19.6, 22.2, 24.8, 27.4, 30):  # weld lines
                o += path(f'M{f(X(m))} {f(Y(r))} V{f(Y(-r))}', w=.6 if m != 14.4 else 1.2, stroke='#8E999E', extra='opacity=".7"')
            o += rect(X(4.2), Y(.16), X(31.4) - X(4.2), .32 * self.s, '#C9CDCA', '#7E8A90', .8, 1)  # cable duct
            o += self.tube(29.3, 30.3, g('or'))
            o += self.tube(31.6, 37, g('nv'))
            o += self.lattice(33.2, 35.4, .85, 2.4) + self.lattice(33.2, 35.4, -2.4, -.85)  # two of the four fins, half turned away; the legs stand between them
            for y in (0,):  # gas thruster
                o += rect(X(36), Y(y + .22), .55 * self.s, .44 * self.s, PAPER, sw=.9) + circ(X(36.27), Y(y), .11 * self.s, INK, None)
            if legs:
                o += self.leg(1) + self.leg(-1)
                o += path(f'M{f(X(1.8))} {f(Y(.78))} L{f(X(4))} {f(Y(.7))} L{f(X(10.8))} {f(Y(.2))} V{f(Y(-.2))} L{f(X(4))} {f(Y(-.7))} L{f(X(1.8))} {f(Y(-.78))} Z', '#1A2D3C')
                o += path(f'M{f(X(2.4))} {f(Y(0))} H{f(X(9.6))}', stroke='#5E7686', w=1)
        if second:
            o += self.tube(37, 45.4, g('wh'))
            for m in (38.8, 40.6, 42.2, 43.8):
                o += path(f'M{f(X(m))} {f(Y(r))} V{f(Y(-r))}', w=.6 if m != 40.6 else 1.2, stroke='#8E999E', extra='opacity=".7"')
            o += rect(X(37.2), Y(.16), X(45.2) - X(37.2), .32 * self.s, '#C9CDCA', '#7E8A90', .8, 1)
            o += self.tube(45.4, 46.2, g('nv'))
        if nose:
            o += path(self.fairing_d(), g('wh'))
            o += path(f'M{f(X(46.4))} {f(Y(0))} H{f(X(57))}', w=.9, stroke='#7E8A90')
            o += path(f'M{f(X(47.2))} {f(Y(self.RF))} V{f(Y(-self.RF))} M{f(X(52))} {f(Y(self.RF))} V{f(Y(-self.RF))}', w=.6, stroke='#8E999E')
        return o

    def satellite(self, m):
        """The payload: a satellite 6 m long with folded solar panels, starting at metre m."""
        X, Y, s = self.X, self.Y, self.s
        o = rect(X(m), Y(1.15), 4.1 * s, 2.3 * s, '#D9B25A', rx=2)
        for i in range(1, 6):
            o += path(f'M{f(X(m + i * .68))} {f(Y(1.15))} V{f(Y(-1.15))}', w=.6, stroke='#8A6A25')
        for sg in (1, -1):
            o += rect(X(m + .3), Y(1.78) if sg > 0 else Y(-1.28), 3.5 * s, .5 * s, '#2F5F8F')
            for i in range(1, 7):
                o += path(f'M{f(X(m + .3 + i * .5))} {f(Y(sg * 1.28))} V{f(Y(sg * 1.78))}', w=.6, stroke='#A9C7E0')
        o += path(f'M{f(X(m + 4.1))} {f(Y(.35))} L{f(X(m + 4.6))} {f(Y(.35))} M{f(X(m + 4.1))} {f(Y(-.35))} L{f(X(m + 4.6))} {f(Y(-.35))}', stroke=STEEL, w=2)
        o += path(f'M{f(X(m + 5.3))} {f(Y(.95))} Q{f(X(m + 4.1))} {f(Y(0))} {f(X(m + 5.3))} {f(Y(-.95))} Z', PAPER)
        return o


def stars(n, w, h, seed=7, lo=.4, hi=1.3):
    o, v = '', seed
    for _ in range(n):
        v = v * 16807 % 2147483647
        x = v % 10000 / 10000 * w
        v = v * 16807 % 2147483647
        y = v % 10000 / 10000 * h
        v = v * 16807 % 2147483647
        u = v % 1000 / 1000
        o += f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(lo + (hi - lo) * u * u)}" fill="#fff" opacity="{f(.35 + .6 * u)}"/>'
    return o


def publish(name, drawings):
    """draw/<name>.js: the drawings of one page, fetched when the page opens. Returns its size."""
    os.makedirs(os.path.join(ROOT, 'draw'), exist_ok=True)
    js = f'// Generated by tools/drawings. Do not edit.\nObject.assign(window.RK_DRAW = window.RK_DRAW || {{}}, {json.dumps(drawings, ensure_ascii=False)});\n'
    open(os.path.join(ROOT, 'draw', name + '.js'), 'w', encoding='utf-8').write(js)
    return len(js.encode())


def install(marker, body):
    """Put body between /*marker*/ and /*end marker*/ in the design file. The markers must be there."""
    s = open(MAIN, encoding='utf-8').read()
    s, n = re.subn(rf'(/\*{re.escape(marker)}\*/).*?(/\*end {re.escape(marker)}\*/)', lambda m: m.group(1) + '\n' + body + '\n' + m.group(2), s, flags=re.S)
    assert n == 1, f'marker {marker}: {n} found'
    open(MAIN, 'w', encoding='utf-8').write(s)


def js(v):
    return json.dumps(v, ensure_ascii=False)
