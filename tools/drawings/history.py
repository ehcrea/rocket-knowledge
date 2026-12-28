"""The drawings of the History page: rockets to one scale, and a small picture for each moment. -> draw/history.js

    python3 tools/drawings/history.py
"""
from rocketkit import *

GREY = '#C9CDC9'

# ---------------------------------------------------------------- rockets to one scale, standing up
K, GROUND = 3.75, 452


def tone(name, stops):
    return f'<linearGradient id="hs{name}" x1="0" y1="0" x2="1" y2="0">' + ''.join(f'<stop offset="{a}" stop-color="{c}"/>' for a, c in stops) + '</linearGradient>'


class Up:
    """Draws standing up: x across and z up, in metres, around the middle cx."""

    def __init__(self, cx, k=K, ground=GROUND):
        self.cx, self.k, self.g = cx, k, ground

    def p(self, x, z):
        return f'{f(self.cx + x * self.k)} {f(self.g - z * self.k)}'

    def poly(self, pts, fill, stroke=INK, w=1):
        return path('M' + ' L'.join(self.p(x, z) for x, z in pts) + ' Z', fill, stroke, w)

    def turned(self, pts, fill, x=0, stroke=INK, w=1):
        return self.poly([(x + r, z) for z, r in pts] + [(x - r, z) for z, r in reversed(pts)], fill, stroke, w)


def goddard(u):
    return u.poly([(-.35, 0), (0, 3), (.35, 0), (.2, 0), (0, 2.2), (-.2, 0)], '#D5D8D4', None) + u.turned([(.4, .12), (1.1, .12)], '#E3A95B', w=.5) + u.turned([(2.3, .14), (3.1, .1)], '#D5D8D4', w=.5)


def v2(u):
    o = u.poly([(0, 4.1), (1.05, 3), (1.78, 1.1), (1.78, 0), (.6, .3), (-.6, .3), (-1.78, 0), (-1.78, 1.1), (-1.05, 3)], '#7F8B73')
    return o + u.turned(curve([(.35, .62), (3.2, .755), (6, .825), (9.8, .74), (12.5, .36), (14, 0)], 4), 'url(#hsgr)')


def r7(u, soyuz):
    o = u.turned([(0, .9), (1.6, 1.03), (13, 1.03), (18.4, 1.47), (20.4, 1.47), (26.6, 1.33)], 'url(#hsgg)')
    if soyuz:
        o += u.turned([(26.6, 1.2), (27.9, 1.2)], '#22384A') + u.turned([(27.9, 1.33), (34.4, 1.33)], 'url(#hsgg)') + u.turned([(34.4, 1.33), (35.4, 1.5), (40.2, 1.5), (42, 1.18), (43.4, .5), (44.6, .24), (49.5, .1)], 'url(#hswh)')
    else:
        o += u.turned([(26.6, 1.33), (27.6, 1.05), (28.4, .7), (29.2, .3), (30, 0)], 'url(#hswh)')
    for s in (1, -1):
        o += u.poly([(s * 3.3, 0), (s * 5.1, 0), (s * 5.1, 1), (s * 3.6, 3)], '#7E9088', w=.7) + u.poly([(s * 1.28, 0), (s * 3.96, 0), (s * 3.9, 1.5), (s * 3.45, 8.3), (s * 2.6, 15), (s * 1.75, 19.6), (s * 1.45, 19.6), (s * 1.3, 15), (s * 1.12, 8)], 'url(#hsgg)')
    return o + u.turned([(0, 1.1), (1.5, 1.3), (8.3, 1.2), (15, .72), (19.4, .15)], 'url(#hsgg)')


def ours(u):
    o = u.turned([(0, 1.9), (1.5, 2), (1.5, 2.2), (4, 2.2)], '#2B4356') + u.turned([(4, 2.2), (31.6, 2.2)], 'url(#hswh)') + u.turned([(29.3, 2.2), (30.3, 2.2)], '#E07B2A', w=.5) + u.turned([(31.6, 2.2), (37, 2.2)], '#2B4356') + u.turned([(37, 2.2), (46.2, 2.2), (47.2, 2.55), (52, 2.55), (54.6, 2.14), (56.4, 1), (57, 0)], 'url(#hswh)')
    for s in (1, -1):
        o += u.poly([(s * 2.1, 1.6), (s * 2.8, 1.8), (s * 2.6, 8), (s * 2.1, 10.8)], '#2B4356', w=.7)
    return o


def shuttle(u):
    o = u.turned([(9, 4.2), (43, 4.2), (50, 3), (54.5, 1), (56, 0)], 'url(#hsor)')
    for s in (1, -1):
        o += u.turned([(0, 2.2), (2.5, 1.85), (42, 1.85), (45.5, 0)], 'url(#hswh)', s * 6.4)
    o += u.poly([(-11.9, 5), (-11.9, 7), (-5.5, 13), (-2.6, 26), (2.6, 26), (5.5, 13), (11.9, 7), (11.9, 5)], '#E9EEF0') + u.poly([(-11.9, 5), (11.9, 5), (11.9, 6), (-11.9, 6)], '#2A3640', None)
    o += u.turned([(3.5, 2.6), (8, 2.6), (32, 2.6), (36, 2), (38.6, .8), (39.2, 0)], 'url(#hswh)') + u.poly([(-1.5, 34), (1.5, 34), (1.2, 35.6), (-1.2, 35.6)], '#2A3640', None) + u.poly([(-.25, 4), (.25, 4), (.12, 14), (-.12, 14)], '#2A3640', None)
    for s in (1, -1):
        o += u.turned([(2, 1.1), (4.6, .5)], '#59666F', s * 1.5, w=.7)
    return o


def sls(u):
    o = u.turned([(3, 4.2), (62, 4.2), (68, 2.55), (80, 2.55), (84, 2.6), (87, 1.7), (90, .6), (98, .3)], 'url(#hsor)')
    o += u.turned([(62, 4.2), (68, 2.55), (80, 2.55), (84, 2.6), (87, 1.7), (90, .6), (98, .3)], 'url(#hswh)')
    for s in (1, -1):
        o += u.turned([(0, 2.2), (2.5, 1.85), (50, 1.85), (54, 0)], 'url(#hswh)', s * 6.2)
    return o


def saturn(u):
    o = ''
    for s in (1, -1):
        o += u.poly([(s * 5, 3), (s * 8.8, 3), (s * 8.4, 5), (s * 5, 9)], GREY, w=.8)
        o += u.poly([(s * 5.05, 9.6), (s * 5.7, 1.6), (s * 3.2, 1.6)], '#DDDDD6', w=.8) + u.turned([(0, 1.8), (3.4, .8)], '#8D6D52', s * 3.3, w=.8)
    o += u.turned([(0, 1.8), (3.4, .8)], '#8D6D52', w=.8) + u.turned([(3.4, 5.05), (67, 5.05), (72.7, 3.3), (84.9, 3.3), (94.3, 1.95), (98.7, 1.95), (101.3, .55), (101.5, .4), (104.6, .4), (105, .33), (109.6, .33), (110.6, 0)], 'url(#hswh)')
    for a, b, r, q in ((18.6, 22.6, 5.05, 5.05), (42.1, 47.7, 5.05, 5.05), (67, 72.7, 5.05, 3.3), (84.9, 85.8, 3.3, 3.2)):
        o += u.turned([(a, r), (b, q)], '#22303B', w=.6)
    return o + u.poly([(-5.05, 9.6), (0, 9.6), (0, 18.6), (-5.05, 18.6)], '#22303B', None)


def pisa(u):
    b = ''
    for i in range(8):
        z, h, r = (0, 11, 7.7) if i == 0 else (11 + (i - 1) * 6, 6, 7.3) if i < 7 else (47, 8.5, 5)
        b += u.turned([(z, r), (z + h, r)], '#D8D0BD', stroke='#6C6555', w=.8) + ''.join(u.poly([(x - .55, z + .8), (x - .55, z + h - 2), (x, z + h - 1.2), (x + .55, z + h - 2), (x + .55, z + .8)], '#7C745F', None) for x in [(-r + 1.6) + j * (2 * r - 3.2) / 5 for j in range(6)])
    return f'<g transform="rotate(4 {f(u.cx)} {u.g})">{b}</g>'


def sizes():
    b = '<defs>' + shade('hssk', [(0, '#0B1730'), (.75, '#1C3558'), (1, '#31537C')])
    b += tone('wh', [(0, '#A9AFB0'), (.3, '#FFFFFF'), (1, '#8E9696')]) + tone('gg', [(0, '#6F7F77'), (.3, '#D3DAD3'), (1, '#4F5C56')]) + tone('gr', [(0, '#5A6450'), (.3, '#A9B49C'), (1, '#3C4537')]) + tone('or', [(0, '#A55425'), (.3, '#F2A468'), (1, '#8C4419')]) + '</defs>'
    b += rect(0, 0, 1000, 520, 'url(#hssk)', None) + stars(60, 1000, 260, 5) + rect(0, GROUND, 1000, 68, '#1B2B22', None) + path(f'M0 {GROUND} H1000', stroke='#4E6A56', w=1.5)
    for m in (25, 50, 75, 100):
        y = GROUND - m * K
        b += path(f'M58 {f(y)} H990', stroke='#FFFFFF', w=.8, extra='opacity=".16" stroke-dasharray="3 7"') + text(10, y + 5, f'{m} m', 14, '#B4C0CF')
    row = [(80, None, 'Person', '1.75 m'), (141, goddard, 'Goddard, 1926', '3 m'), (212, v2, 'V-2', '14 m'), (292, lambda u: r7(u, False), 'Sputnik, 1957', '30 m'), (382, lambda u: r7(u, True), 'Soyuz', '49.5 m'),
           (466, ours, 'Our rocket', '57 m'), (556, pisa, 'Tower of Pisa', '56 m'), (668, shuttle, 'Space Shuttle', '56 m'), (794, sls, 'Artemis II, 2026', '98 m'), (916, saturn, 'Saturn V', '111 m')]
    for i, (x, draw, name, h) in enumerate(row):
        b += person(x, GROUND, 1.75 * K) if draw is None else draw(Up(x))
        y = GROUND + 22 + (i % 2) * 20
        b += text(x, y, name, 13.5, PAPER, 'middle')
    return f'<svg class="rk-dr" viewBox="0 0 1000 520" aria-hidden="true">{b}</svg>'


# ---------------------------------------------------------------- a small picture for each moment, 240 x 150
def sky(kind='night'):
    if kind == 'day':
        return rect(0, 0, 240, 150, '#8FB9D6', None) + rect(0, 0, 240, 70, '#76A6C9', None, extra='opacity=".6"')
    if kind == 'dusk':
        return rect(0, 0, 240, 150, '#3B3F63', None) + rect(0, 80, 240, 70, '#A8615A', None, extra='opacity=".55"') + rect(0, 112, 240, 38, '#E8A25C', None, extra='opacity=".4"')
    if kind == 'paper':
        return rect(0, 0, 240, 150, '#E6D9BC', None) + path('M0 30 H240 M0 60 H240 M0 90 H240 M0 120 H240', stroke='#C6B48E', w=.6)
    return rect(0, 0, 240, 150, '#0B1730', None) + stars(26, 240, 120, 7)


def ground(y, c='#3F5A41'):
    return rect(0, y, 240, 150 - y, c, None)


def earth(y=118, c='#2E6DA4'):
    return path(f'M-10 {y + 14} Q120 {y - 18} 250 {y + 14} V160 H-10 Z', c, '#A9DCF6', 1.6) + path(f'M40 {y + 6} q20 -8 44 -4 q10 8 -6 12 q-24 6 -38 -8 Z M136 {y + 2} q24 -4 50 6 q-10 12 -30 8 Z', '#6FA66B', None, extra='opacity=".7"')


def flame(x, y, s=1, d=1):
    """A flame that starts at x, y and points down (d = 1) or up."""
    return path(f'M{f(x - 5 * s)} {f(y)} Q{f(x - 8 * s)} {f(y + d * 14 * s)} {f(x)} {f(y + d * 34 * s)} Q{f(x + 8 * s)} {f(y + d * 14 * s)} {f(x + 5 * s)} {f(y)} Z', '#F08A3C', None) + path(f'M{f(x - 2.6 * s)} {f(y)} Q{f(x - 4 * s)} {f(y + d * 9 * s)} {f(x)} {f(y + d * 20 * s)} Q{f(x + 4 * s)} {f(y + d * 9 * s)} {f(x + 2.6 * s)} {f(y)} Z', '#FFE08A', None)


def smoke(pts, c='#E6E3DA', o=.85):
    return ''.join(circ(x, y, r, c, None, extra=f'opacity="{o}"') for x, y, r in pts)


def tilt(a, x, y, body):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({a})">{body}</g>'


def helmet(x, y, r, visor='#F0B45A'):
    return circ(x, y, r, '#F3F0E8') + f'<ellipse cx="{f(x)}" cy="{f(y + r * .08)}" rx="{f(r * .72)}" ry="{f(r * .6)}" fill="{visor}" stroke="{INK}" stroke-width="1.2"/>' + path(f'M{f(x - r * .4)} {f(y - r * .2)} q{f(r * .3)} {f(-r * .22)} {f(r * .6)} {f(-r * .1)}', stroke='#FFF6D8', w=1.8)


def astronaut(x, y, s=1, a=0):
    """A floating person in a space suit."""
    b = rect(-11, -4, 22, 26, '#D5D8D4', sw=1.2, rx=5) + rect(-8, -2, 16, 24, '#F3F0E8', sw=1.2, rx=5)
    b += path('M-7 3 Q-20 6 -22 -8 M7 3 Q20 8 24 0 M-4 21 Q-8 32 -5 42 M4 21 Q10 32 15 38', stroke='#F3F0E8', w=7, extra='stroke-linecap="round"') + helmet(0, -12, 10)
    return f'<g transform="translate({f(x)} {f(y)}) rotate({a}) scale({s})">{b}</g>'


def flag(x, y, c):
    return path(f'M{x} {y} v-34', stroke='#C9CDC9', w=2) + rect(x, y - 34, 26, 16, c, sw=1)


def candle(x, y, s):
    """A stone or a lamp to remember people by."""
    return path(f'M{x - 7 * s} {y} V{y - 16 * s} H{x + 7 * s} V{y} Z', '#F3F0E8', INK, 1) + path(f'M{x} {y - 18 * s} q{-5 * s} {-7 * s} 0 {-15 * s} q{5 * s} {8 * s} 0 {15 * s} Z', '#FFD58A', None) + circ(x, y - 25 * s, 17 * s, '#FFD58A', None, extra='opacity=".14"')


def standing(draw, x, k, g=132):
    return draw(Up(x, k, g))


def pictures():
    P = {}
    arrow = path('M-46 0 H40', stroke='#B98B55', w=3) + path('M40 -5 L54 0 L40 5 Z', '#A9B4BA') + rect(-8, -11, 34, 9, '#B5503C', sw=1.2, rx=2) + path('M-46 0 l-8 -6 M-40 0 l-8 -6 M-46 0 l-8 6 M-40 0 l-8 6', stroke='#F3F0E8', w=2) + f'<g transform="translate(-8 -6.500) rotate(90)">{flame(0, 0, .8)}</g>'
    P['fire'] = sky('dusk') + ground(126, '#2C2F2B') + path('M150 126 V92 h10 v-8 h10 v8 h14 v-8 h10 v8 h14 v-8 h10 v8 H240 V126 Z', '#4A4038') + tilt(-24, 66, 92, arrow) + tilt(-14, 122, 46, f'<g transform="scale(.7)">{arrow}</g>') + tilt(-34, 40, 40, f'<g transform="scale(.5)">{arrow}</g>')
    st = ''.join(path(f'M{52 + i * 46} {50 + i * 4} H{98 + i * 46} V{100 - i * 4} H{52 + i * 46} Z', c, '#5C4A2E', 1.4) for i, c in enumerate(('#C99A5B', '#DBB278', '#E9CB98')))
    P['haas'] = sky('paper') + st + path('M190 58 L216 75 L190 92 Z', '#B5503C', '#5C4A2E', 1.4) + path('M52 56 L28 44 M52 75 L22 75 M52 94 L28 106', stroke='#B5503C', w=3) + path('M60 116 h40 M108 116 h24 M60 124 h64 M150 116 h44 M150 124 h30', stroke='#8D7A55', w=1.6)
    P['lagari'] = sky('night') + circ(200, 30, 13, '#F3E7C0', None) + circ(206, 26, 12, '#0B1730', None) + ground(124, '#1D4468') + path('M0 124 V108 H18 V98 Q34 74 50 98 V108 H66 V124 Z M8 108 V74 l3 -9 l3 9 V108 M58 108 V74 l3 -9 l3 9 V108', '#24344F', '#5E7699', 1.2) + rect(118, 44, 20, 38, '#B5503C', sw=1.4, rx=3) + path('M118 44 L128 28 L138 44 Z', '#E3A95B') + ''.join(flame(x, 82, .8) for x in (122, 134)) + circ(146, 52, 5, '#F0D2B4') + path('M142 60 Q150 56 152 66 L150 84 H143 Z', '#3F7F78') + path('M140 49 Q146 40 152 49 Z', '#F3F0E8') + path('M20 136 h30 M90 134 h34 M160 140 h40', stroke='#5E8FBE', w=1.6)
    P['mysore'] = sky('dusk') + ground(120, '#4B4530') + tilt(-32, 118, 78, path('M-70 0 H44', stroke='#B98B55', w=4) + rect(10, -9, 46, 18, '#7F8C94', sw=1.6, rx=3) + path('M56 -9 L70 0 L56 9 Z', '#59666F') + path('M20 -9 V9 M44 -9 V9', stroke=INK, w=1.6) + f'<g transform="translate(10 0) rotate(90)">{flame(0, 0, 1)}</g>') + path('M164 120 q8 -34 16 -34 q8 0 16 34 Z M190 120 q6 -24 12 -24 q6 0 12 24 Z', '#6B4A3A')
    P['tsiolkovsky'] = sky('paper') + path('M28 92 Q28 66 70 66 H140 Q186 66 212 92 Q186 118 140 118 H70 Q28 118 28 92 Z', '#F5EDD8', '#5C4A2E', 2) + path('M70 66 V118 M112 66 V118 M150 67 V117', stroke='#5C4A2E', w=1.4) + path('M28 92 L10 80 V104 Z', '#C99A5B', '#5C4A2E', 1.4) + rect(74, 70, 34, 44, '#A9D3E6', None) + rect(116, 70, 31, 44, '#E8C99A', None) + circ(170, 92, 9, '#C9DCE4', '#5C4A2E', 1.4) + text(120, 42, 'Δv = u · ln (m₀ / m₁)', 19, '#5C4A2E', 'middle')
    P['goddard'] = sky('day') + ground(118, '#E9EDE8') + path('M84 118 L120 26 L156 118 M96 88 H144', stroke='#6B4A3A', w=3) + path('M112 40 V96 M128 40 V96', stroke='#8E9CA5', w=2) + rect(114, 28, 12, 16, '#D5D8D4', sw=1.3, rx=2) + path('M114 28 L120 16 L126 28 Z', '#D5D8D4') + rect(110, 84, 20, 18, '#E3A95B', sw=1.3, rx=2) + flame(120, 46, .7) + person(48, 126, 44, '#4A4038') + path('M42 88 h12', stroke='#2A2420', w=4)
    P['v2'] = sky('dusk') + ground(132, '#2C2F2B') + standing(v2, 74, 7.4) + path('M118 132 V70 Q170 34 222 70 V132 Z', '#1C1E22', '#59606C', 3) + path('M136 132 V96 M150 132 V92 M164 132 V96 M178 132 V92 M192 132 V96 M206 132 V98', stroke='#6D7480', w=5, extra='stroke-linecap="round"') + ''.join(circ(x, y, 4.4, '#8A919D', None) for x, y in ((136, 88), (150, 84), (164, 88), (178, 84), (192, 88), (206, 90)))
    P['sputnik'] = sky() + earth() + path('M112 62 L34 100 M116 66 L52 122 M112 54 L30 62 M116 52 L46 20', stroke='#C9D3DA', w=2.2) + circ(130, 60, 25, '#C9D3DA', sw=1.6) + path('M118 44 Q126 38 136 40', stroke='#FFFFFF', w=4, extra='stroke-linecap="round"') + path('M130 35 V85', stroke='#7F8C94', w=1.4) + ''.join(path(f'M{164 + i * 13} {46 - i * 6} q{8 + i * 3} 14 0 {28 + i * 12}', stroke='#F5B04A', w=2) for i in range(3))
    P['laika'] = sky() + earth(126) + circ(120, 72, 46, '#8E9CA5', sw=2) + circ(120, 72, 36, '#16304F', sw=2) + path('M98 98 Q98 74 108 66 L104 44 L116 56 H126 L138 44 L134 66 Q144 76 142 98 Z', '#F3F0E8') + path('M104 44 L116 56 L108 66 Z M138 44 L126 56 L134 66 Z', '#8A5A3A') + circ(114, 68, 2.4, INK, None) + circ(128, 68, 2.4, INK, None) + path('M117 76 h8 l-4 5 Z', INK, None)
    P['gagarin'] = sky() + earth() + circ(96, 58, 26, '#B9A58A', sw=1.6) + circ(90, 54, 9, '#16304F', '#F3F0E8', 2) + path('M118 44 L142 50 V68 L118 72 Z', '#8E9CA5') + path('M142 52 L166 42 V76 L142 66 Z', '#59666F') + ''.join(circ(x, y, 5, '#D5D8D4', sw=1) for x, y in ((128, 42), (138, 45), (128, 76), (138, 73))) + path('M20 104 Q110 6 226 88', stroke='#F5B04A', w=2, extra='stroke-dasharray="5 6"')
    P['tereshkova'] = sky() + earth(124) + ''.join(f'<ellipse cx="120" cy="136" rx="{88 + i * 9}" ry="{34 + i * 11}" fill="none" stroke="#F5B04A" stroke-width="1.300" opacity="{.8 - i * .12:.2f}"/>' for i in range(5)) + helmet(120, 62, 30, '#F0D2B4') + path('M106 60 Q106 44 120 44 Q134 44 134 60 Q126 50 118 52 Q110 52 106 60 Z', '#4A2F22', None) + circ(113, 65, 2, INK, None) + circ(127, 65, 2, INK, None) + path('M114 73 q6 5 12 0', stroke='#8C3F33', w=2) + path('M92 92 Q120 78 148 92 V108 H92 Z', '#E07B2A')
    P['leonov'] = sky() + earth() + path('M0 34 H52 V22 H70 V62 H52 V52 H0 Z', '#7E9088') + rect(66, 24, 22, 36, '#C9CDC9', sw=1.4, rx=4) + path('M88 42 Q112 78 134 50 Q144 42 150 60', stroke='#F5B04A', w=2.4) + astronaut(160, 58, .95, 18)
    P['asterix'] = sky('day') + ground(120, '#D9B377') + path('M0 120 Q50 98 104 120 Q160 102 240 120 Z', '#E8C78E', None) + rect(106, 34, 16, 68, '#F3F0E8') + path('M106 34 Q106 18 114 10 Q122 18 122 34 Z', '#2B5C8F') + rect(106, 62, 16, 8, '#B5503C', sw=1) + path('M106 88 L94 104 H106 Z M122 88 L134 104 H122 Z', '#59666F') + flame(114, 103, .9) + smoke([(92, 124, 10), (108, 128, 13), (126, 127, 13), (140, 124, 9)])
    P['hard'] = sky() + ground(118, '#22303B') + candle(70, 118, .9) + candle(102, 118, 1) + candle(134, 118, .9) + candle(190, 118, 1)
    P['apollo11'] = sky() + circ(52, 34, 16, '#3F86BC', '#BFE6FA', 1.4) + path('M44 30 q8 -6 14 2 q-4 10 -10 6 Z', '#6FA66B', None) + path('M0 112 Q60 98 120 108 Q190 98 240 110 V150 H0 Z', '#A9AFB0', '#D5D8D4', 1.4) + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .32:.1f}" fill="#8A9294"/>' for x, y, r in ((36, 128, 13), (112, 138, 17), (214, 130, 12))) + rect(142, 78, 40, 18, '#D9B25A', sw=1.4, rx=2) + path('M148 78 L152 54 H172 L178 78 Z', '#D5D8D4') + path('M156 60 l8 0 l-4 8 Z', INK, None) + path('M144 94 L126 114 M180 94 L198 114 M162 96 V110', stroke='#D9B25A', w=3) + path('M120 114 h12 M192 114 h12', stroke='#D9B25A', w=3) + f'<g transform="translate(84 86) scale(.8)">{rect(-8, -2, 16, 22, "#F3F0E8", sw=1.2, rx=5)}{path("M-4 20 V36 M4 20 V36 M-7 4 L-15 16 M7 4 L16 12", stroke="#F3F0E8", w=6)}{helmet(0, -10, 9)}</g>'
    P['asia'] = sky() + earth() + rect(50, 40, 26, 30, '#C9D3DA', rx=4) + path('M50 48 H76 M50 62 H76', w=1.2) + path('M56 70 L48 90 M70 70 L78 90 M63 40 V24', stroke='#C9D3DA', w=2) + circ(172, 54, 21, '#C9D3DA') + path('M153 46 Q172 40 191 46 M153 62 Q172 68 191 62 M165 34 L163 74 M180 35 L182 73', w=1.2) + path('M158 70 L142 98 M186 70 L202 98 M156 40 L140 18 M188 40 L204 18', stroke='#C9D3DA', w=1.8)
    P['salyut'] = sky() + earth() + rect(56, 48, 40, 28, '#C9CDC9', rx=4) + rect(96, 40, 72, 44, '#D5D8D4', rx=4) + rect(168, 52, 18, 20, '#8E9CA5', rx=3) + path('M66 48 V22 M66 76 V102 M150 40 V16 M150 84 V108', stroke='#8E9CA5', w=2) + ''.join(rect(x, y, 34, 14, '#2F5F8F', '#A9D3E6', 1) for x, y in ((49, 14), (49, 96), (133, 10), (133, 102))) + ''.join(circ(x, 62, 5, '#F5D58A', sw=1.2) for x in (112, 130, 148)) + candle(214, 126, .7)
    P['ariane'] = sky('dusk') + ground(126, '#2F4A36') + path('M0 126 q10 -22 20 0 q12 -30 24 0 q10 -20 18 0 Z M176 126 q12 -28 24 0 q10 -20 20 0 q8 -14 20 0 Z', '#24402E', None) + rect(110, 34, 18, 70, '#F3F0E8') + path('M108 34 Q108 14 119 8 Q130 14 130 34 Z', '#F3F0E8') + path('M110 58 h18 M110 76 h18', stroke='#2B5C8F', w=3) + path('M110 92 L98 108 H110 Z M128 92 L140 108 H128 Z', '#C9CDC9') + flame(119, 105, .9) + smoke([(94, 128, 11), (112, 132, 14), (132, 131, 13), (148, 128, 9)]) + path('M158 126 V46 M170 126 V46 M158 60 L170 78 M170 60 L158 78 M158 90 L170 108', stroke='#8E9CA5', w=2)
    P['slv'] = sky('day') + ground(124, '#7FA56B') + path('M0 124 H240 V130 H0 Z', '#5E8FBE', None) + rect(112, 46, 14, 56, '#F3F0E8') + rect(113, 26, 12, 20, '#E3A95B', sw=1.2) + path('M113 26 L119 10 L125 26 Z', '#F3F0E8') + path('M112 86 L100 104 H112 Z M126 86 L138 104 H126 Z', '#B5503C') + flame(119, 103, .8) + smoke([(98, 128, 9), (114, 131, 12), (132, 129, 10)]) + path('M46 124 V96 M46 100 Q34 92 28 98 M46 98 Q58 88 66 96 M46 97 Q44 84 36 82 M46 97 Q52 82 60 84', stroke='#3F6B45', w=3)
    P['shuttle'] = sky('day') + ground(130, '#5C7F8C') + standing(shuttle, 120, 1.75, 110) + flame(108.8, 110, .8) + flame(131.2, 110, .8) + smoke([(82, 142, 16), (106, 146, 18), (134, 146, 18), (160, 142, 16)])
    P['challenger'] = sky() + ground(118, '#22303B') + ''.join(candle(36 + i * 28, 118, .8) for i in range(7))
    P['iss'] = sky() + earth(124) + rect(30, 55, 180, 6, '#8E9CA5', sw=1) + ''.join(rect(x, y, 14, 38, '#C98A3C', '#F2C98A', .8) for x in (30, 48, 178, 196) for y in (14, 64)) + rect(84, 48, 74, 20, '#D5D8D4', rx=5) + rect(110, 30, 20, 66, '#C9CDC9', rx=5) + path('M96 48 V68 M144 48 V68 M110 44 H130 M110 82 H130', w=1.2) + path('M70 62 l12 16 v-16 Z M170 62 l-12 16 v-16 Z', '#F3F0E8', INK, 1)
    P['columbia'] = sky('dusk') + ground(118, '#22303B') + ''.join(candle(36 + i * 28, 118, .8) for i in range(7))
    P['shenzhou'] = sky() + earth() + path('M86 44 L108 38 V82 L86 76 Z', '#D5D8D4') + rect(108, 40, 40, 40, '#F3F0E8', rx=2) + rect(148, 46, 14, 28, '#8E9CA5') + rect(62, 46, 24, 28, '#C9CDC9', rx=5) + ''.join(rect(x, y, 14, 30, '#2F5F8F', '#A9D3E6', 1) for x, y in ((121, 6), (121, 84), (67, 12), (67, 78))) + circ(97, 60, 6, '#F5D58A', sw=1.2)
    P['landing'] = sky() + ground(124, '#33415A') + f'<ellipse cx="120" cy="134" rx="70" ry="9" fill="#59667C" stroke="#D5DEE8" stroke-width="1.600"/>' + rect(110, 14, 20, 84, '#F3F0E8') + rect(110, 14, 20, 13, '#2B4356') + path('M102 22 h8 M130 22 h8', stroke='#A9B4BA', w=4) + path('M110 92 L90 112 M130 92 L150 112', stroke='#2B4356', w=5) + rect(110, 90, 20, 8, '#2B4356') + flame(120, 98, .95) + smoke([(84, 134, 8), (156, 134, 8)], o=.4)
    P['chandrayaan'] = sky() + path('M0 104 Q70 90 140 104 Q190 94 240 104 V150 H0 Z', '#9AA1A3', '#D5D8D4', 1.4) + rect(76, 64, 50, 26, '#D9B25A', sw=1.4) + rect(82, 48, 38, 16, '#2F5F8F', '#A9D3E6', 1) + path('M80 90 L64 110 M122 90 L138 110 M101 90 V108 M58 111 h12 M132 111 h12', stroke='#C9CDC9', w=3) + rect(172, 100, 28, 12, '#D5D8D4', sw=1.2) + rect(178, 84, 4, 18, '#2F5F8F', sw=1) + ''.join(circ(x, 114, 4.4, '#59666F', sw=1) for x in (174, 186, 198)) + path('M128 122 L170 118', stroke='#6D7476', w=2, extra='stroke-dasharray="4 3"')
    P['gezeravci'] = sky() + earth(126) + rect(20, 28, 200, 84, '#33445E', '#8E9CA5', 2, 12) + circ(66, 66, 26, '#2E6DA4', '#D5D8D4', 4) + path('M46 78 Q66 62 88 78 Q80 90 66 91 Q52 90 46 78 Z', '#6FA66B', None) + astronaut(142, 62, .85, -12) + rect(182, 46, 26, 40, '#22303B', '#8E9CA5', 1.4, 3) + path('M188 56 h14 M188 64 h10 M188 72 h14', stroke='#7BD88F', w=2)
    P['now'] = sky() + circ(176, 58, 38, '#B9BFC0', None) + ''.join(circ(x, y, r, '#989FA1', None) for x, y, r in ((162, 44, 8), (190, 68, 10), (178, 36, 4), (160, 72, 5))) + circ(30, 122, 12, '#3F86BC', '#BFE6FA', 1.2) + path('M42 114 Q150 118 222 72 Q236 40 206 14 Q150 -6 118 44 Q90 96 42 126', stroke='#F5B04A', w=2, extra='stroke-dasharray="5 6"') + tilt(-52, 118, 44, path('M-12 0 L-6 -13 Q0 -17 6 -13 L12 0 Z', '#D5D8D4') + rect(-9, 0, 18, 15, '#F3F0E8', sw=1.2) + ''.join(path(f'M{s * 9} 8 L{s * 34} {4} v8 Z', '#2F5F8F', '#A9D3E6', 1) for s in (1, -1)))
    return P


if __name__ == '__main__':
    P = pictures()
    size = publish('history', {'history-sizes': sizes(), **{'history-' + k: f'<svg class="rk-dr" viewBox="0 0 240 150" aria-hidden="true">{v}</svg>' for k, v in P.items()}})
    print(f'history: {len(P)} small pictures and the scale picture, {size:,} bytes')
