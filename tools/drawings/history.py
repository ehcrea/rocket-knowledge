"""The drawings of the History page: a small moving scene for each moment. -> draw/history.js

    python3 tools/drawings/history.py

Each scene is 240 x 150. The year is written over the top left corner, so nothing important goes there.
Movement is CSS only: the classes h-... are in the design file, next to .scene. Every scene is complete
when it stands still, because visitors can ask their device for less movement.
CALM scenes (deaths, a weapon) move hardly at all: only light, water and the turning Earth.
"""
import math
import random
import re

from rocketkit import *
import world

W0, H0 = 240, 150


# ---------------------------------------------------------------- colours; only the ones a scene uses are written into it
def lin(i, *c, x2=0, y2=1):
    n = len(c) - 1
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">' + ''.join(stop(k / n, z) for k, z in enumerate(c)) + '</linearGradient>'


def rad(i, *c, cx=.5, cy=.5, r=.5):
    n = len(c) - 1
    return f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}">' + ''.join(stop(k / n, z) for k, z in enumerate(c)) + '</radialGradient>'


def stop(o, c):
    c, _, a = c.partition('/')
    return f'<stop offset="{o:.2f}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a else '') + '/>'


D = {}
for s in (
        lin('hNight', '#040916', '#0B1832', '#1D3A66'), lin('hSpace', '#03060F', '#07101F', '#0D1C36'), lin('hDay', '#3F83B8', '#86B9DA', '#D8E9EC'),
        lin('hDusk', '#1C2148', '#5A3F69', '#C46A55', '#F6B26B'), lin('hDawn', '#29486F', '#7D86A6', '#EBAE8B', '#FCE0AE'), lin('hPaper', '#EFE3C6', '#DBC79B'),
        lin('hSea', '#2F6C93', '#12395A'), lin('hSeaN', '#1B3E63', '#091B33'), lin('hSnow', '#F4F7F8', '#C3D2DC'), lin('hSand', '#F0CF95', '#C48F50'), lin('hGrass', '#6F9A5B', '#355C3A'), lin('hDark', '#26313C', '#0D141D'), lin('hMoon', '#D6D8D6', '#7C8285'),
        lin('hTube', '#F4F3EE', '#D4D6D3', '#7E888D'), lin('hSteel', '#DDE4E8', '#9AA6AD', '#4C5860'), lin('hGold', '#F6D88F', '#CF9A3D', '#7F5620'), lin('hOlive', '#A9B69B', '#76856C', '#3A4637'), lin('hCell', '#4C86BD', '#1C3F68'), lin('hAmber', '#EBB163', '#A8651F'),
        lin('hRed', '#D9694F', '#8E3123'), lin('hStone', '#8D7F6C', '#4F463C'), lin('hOrange', '#F39A4A', '#B9561A'), lin('hBlue', '#5C88B8', '#27496F'), lin('hWallIn', '#4A5F7F', '#22314A'),
        lin('hTubeV', '#F4F3EE', '#D4D6D3', '#7E888D', x2=1, y2=0), lin('hRedV', '#D9694F', '#8E3123', x2=1, y2=0),
        lin('hFire', '#FFF6CF', '#FFC65A', '#F2752B', '#F2752B/0'), lin('hTrail', '#FFFFFF/.9', '#E9E4DA/.75', '#D8D2C8/.3'), lin('hShaft', '#FFE9B0/.5', '#FFE9B0/0'), lin('hNightSide', '#02060F/0', '#02060F/.1', '#02060F/.75', x2=1, y2=0),
        rad('hGlow', '#FFE2A0/.95', '#FFB457/.4', '#FF9A3C/0'), rad('hSun', '#FFFFFF', '#FFF1C4/.7', '#FFD27A/.2', '#FFD27A/0'), rad('hPuff', '#FFFFFF', '#EDE9E0', '#BDB9B2', cx=.38, cy=.3, r=.75), rad('hBall', '#FFFFFF', '#C6D0D6', '#6E7B84', '#38444D', cx=.34, cy=.28, r=.8),
        rad('hTan', '#E6D6B8', '#B49C78', '#5F4E3A', cx=.34, cy=.28, r=.8), rad('hLune', '#E4E4E0', '#B2B6B6', '#6A7176', cx=.35, cy=.3, r=.8), rad('hWorld', '#8FD0F2', '#3B80B8', '#123A63', cx=.35, cy=.3, r=.8), rad('hVisor', '#FFE7AE', '#E09B3C', '#6E3F14', cx=.35, cy=.25, r=.9),
        rad('hEarth', '#1E5C93', '#1E5C93', '#2D79B4', '#7CC4EA', r=.5), rad('hPort', '#2C5C8C', '#0C1E38', r=.6), rad('hSoft', '#FFFFFF/.85', '#EFEBE4/.5', '#E4DFD6/0')):
    D[re.search('id="(\\w+)"', s)[1]] = s


def tones(bodies):
    """The shades and shapes that the scenes share, once for the whole page (as world-tones, which the rockets use)."""
    seen, todo = set(), list(bodies)
    while todo:
        for i in re.findall(r'(?:url\(#|href="#)(h[A-Z]\w*)', todo.pop()):
            if i not in seen:
                seen.add(i)
                todo.append(D[i])
    assert seen == set(D), f'never used: {set(D) - seen}'
    return '<svg class="wtones" width="0" height="0" aria-hidden="true"><defs>' + ''.join(D[i] for i in sorted(seen)) + '</defs></svg>'


# ---------------------------------------------------------------- movement
def mv(cls, body, css='', at=''):
    """body with the movement cls. at: a transform for its place, kept apart because CSS movement replaces a transform."""
    g = f'<g class="h-{cls}"' + (f' style="{css}"' if css else '') + f'>{body}</g>'
    return f'<g transform="{at}">{g}</g>' if at else g


def put(x, y, body, a=0, k=1):
    return f'<g transform="translate({f(x)} {f(y)})' + (f' rotate({f(a)})' if a else '') + (f' scale({k:g})' if k != 1 else '') + f'">{body}</g>'


def u(c):
    return f'url(#h{c})'


def el(x, y, rx, ry, fill, extra=''):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"' + (' ' + extra if extra else '') + '/>'


def op(o):
    return f'opacity="{o:g}"'


def glow(x, y, r, o=1, live=True):
    c = el(x, y, r, r, u('Glow'), op(o))
    return mv('glow', c, f'animation-delay:-{(x * 7 + y) % 40 / 10:g}s') if live else c


# ---------------------------------------------------------------- places
for i in (0, 1):
    D[f'hS{i}'] = f'<g id="hS{i}">' + stars(42, W0, 120, 11 + 12 * i, .25, .85) + '</g>'


def sky(kind='Space', seed=1):
    o = rect(0, 0, W0, H0, u(kind), None)
    if kind in ('Space', 'Night'):
        o += f'<use href="#hS{seed % 2}"/>' + ''.join(mv('tw', el(x, y, 1, 1, '#fff'), f'animation-delay:-{d}s') for x, y, d in ((96, 14, 0), (151, 27, 1.7), (222, 12, 3), (206, 61, 2.2), (18, 58, 4.1)))
    return o


def cloud(x, y, k=1, o=.8, s=60):
    c = ''.join(el(a, b, r, r * .52, '#fff') for a, b, r in ((-15, 2, 11), (-3, -3, 13), (11, 0, 12), (22, 3, 8)))
    return f'<g {op(o)}>' + mv('drift', c, f'--x:{16 * k:.0f}px;animation-duration:{s}s', f'translate({x} {y}) scale({k})') + '</g>'


def hills(y, amp, c, seed, n=9):
    r = random.Random(seed)
    p = [(i * W0 / (n - 1), y - r.random() * amp) for i in range(n)]
    d = f'M0 {H0} L0 {f(p[0][1])}'
    for (a, b), (c1, e) in zip(p, p[1:]):
        m = (a + c1) / 2
        d += f' C{f(m)} {f(b)} {f(m)} {f(e)} {f(c1)} {f(e)}'
    return path(d + f' V{H0} Z', c, None)


def land(seed, a=20, deep=44):
    """A patch of land at the top of a globe of radius 300, seen from the side: flat, because it lies at the edge."""
    r, p = random.Random(seed), []
    for i in range(16):
        t = i / 16 * 2 * math.pi
        q = .72 + .42 * r.random()
        p.append(((math.cos(t) * a * q), -300 + deep * .5 + 5 + math.sin(t) * deep * .5 * q))
    d = f'M{f((p[-1][0] + p[0][0]) / 2)} {f((p[-1][1] + p[0][1]) / 2)}'
    for i, (x, y) in enumerate(p):
        n = p[(i + 1) % 16]
        d += f' Q{f(x)} {f(y)} {f((x + n[0]) / 2)} {f((y + n[1]) / 2)}'
    return d + ' Z'


D['hL1'] = '<g id="hL1">' + path(land(3, 26), '#4F8A57', None) + path(land(8, 12, 22), '#B9A468', None) + '</g>'
D['hL2'] = '<g id="hL2">' + path(land(21, 20, 34), '#5F9560', None) + put(24, 6, path(land(5, 8, 18), '#4F8A57', None)) + '</g>'
D['hC'] = '<g id="hC" fill="#fff" opacity=".62"><path d="M-26 -291 q14 -5 27 -1 q12 3 25 -1 q-10 7 -24 5 q-14 -2 -28 -3 Z M-12 -277 q16 -5 34 0 q-15 5 -34 0 Z M10 -262 q10 -4 24 1 q-12 4 -24 -1 Z"/></g>'

D['hLand'] = '<g id="hLand">' + ''.join(f'<use href="#h{"L1" if i % 3 else "L2"}" transform="rotate({i * 18})"/>' for i in range(20)) + ''.join(f'<use href="#hC" transform="rotate({i * 13.85:.1f})"/>' for i in range(26)) + '</g>'


def earth(y=112, start=0, night=True, turn=True):
    """The edge of the Earth, its top at height y. It turns once in six minutes."""
    c = f'<use href="#hLand" transform="rotate({start})"/>'
    globe = el(0, 0, 300, 300, u('Earth')) + (mv('turn', c) if turn else c)
    o = put(120, y + 300, el(0, 0, 306, 306, 'none', 'stroke="#58B5EE" stroke-width="11" opacity=".16"') + el(0, 0, 302, 302, 'none', 'stroke="#8FD6FF" stroke-width="4" opacity=".4"') + globe + el(0, 0, 299.4, 299.4, 'none', 'stroke="#DDF5FF" stroke-width="1.2" opacity=".9"'))
    return o + (path(f'M0 {f(y + 26)} Q120 {f(y - 25)} 240 {f(y + 26)} V150 H0 Z', u('NightSide'), None) if night else '')


def water(y, kind='Sea', seed=4, n=16, c='#D7EEF7'):
    r = random.Random(seed)
    o = rect(0, y, W0, H0 - y, u(kind), None)
    for k in range(2):
        d = ''.join(f'M{f(r.random() * 226)} {f(y + 3 + (H0 - y - 5) * r.random())} h{f(4 + 11 * r.random())} ' for _ in range(n // 2))
        o += mv('wave', path(d, stroke=c, w=.7, extra=op(.55)), f'animation-delay:-{k * 2.5}s')
    return o


def shine(x, y, c='#F3E7C0', n=6):
    """Light on the water under x."""
    return mv('wave', path(' '.join(f'M{f(x - 3 - (i * 5) % 7)} {f(y + 2 + i * 4.2)} h{f(6 + 2 * ((i * 5) % 7))}' for i in range(n)), stroke=c, w=1.3, extra=op(.7) + ' stroke-linecap="round"'))


# ---------------------------------------------------------------- fire and smoke
def flame(x, y, k=1, L=30, glowing=True):
    """A flame from x, y downward, L long."""
    o = el(x, y + 4 * k, 15 * k, 15 * k, u('Glow'), op(.75)) if glowing else ''
    o += mv('fl', path(f'M{f(x - 4 * k)} {f(y)} Q{f(x - 6.4 * k)} {f(y + L * .35 * k)} {f(x)} {f(y + L * k)} Q{f(x + 6.4 * k)} {f(y + L * .35 * k)} {f(x + 4 * k)} {f(y)} Z', u('Fire'), None))
    return o + mv('fl', path(f'M{f(x - 1.9 * k)} {f(y)} Q{f(x - 3 * k)} {f(y + L * .2 * k)} {f(x)} {f(y + L * .55 * k)} Q{f(x + 3 * k)} {f(y + L * .2 * k)} {f(x + 1.9 * k)} {f(y)} Z', '#FFFBE6', None), 'animation-duration:.17s')


def rolls():
    r, o = random.Random(2), ''
    for i in range(11):
        k = i / 5 - 1
        q = (9 - 4.5 * abs(k)) * (.8 + .5 * r.random())
        o += el(k * 48, -q * .35, q, q * .86, u('Puff'))
    return o


D['hRolls'] = f'<g id="hRolls">{rolls()}</g>'


def billow(x, y, w):
    """Smoke that rolls out along the ground on both sides of x."""
    b = ''.join(mv('puff', el(0, 0, 11, 9, u('Soft')), f'--x:{s * d}px;--y:-{h}px;animation-delay:-{t}s', f'translate({s * 7} -3)') for s, d, h, t in ((1, 50, 6, 0), (-1, 58, 4, .8), (1, 62, 8, 1.6), (-1, 48, 7, 2.4), (1, 55, 3, 3.2)))
    return put(x, y, b + '<use href="#hRolls"/>', 0, w / 60)


def trail(x, y0, y1, w0=3, w1=8):
    return path(f'M{f(x - w0)} {f(y0)} Q{f(x - w0 - 1)} {f((y0 + y1) / 2)} {f(x - w1)} {f(y1)} H{f(x + w1)} Q{f(x + w0 + 1)} {f((y0 + y1) / 2)} {f(x + w0)} {f(y0)} Z', u('Trail'), None)


def craft(name, x, y, k, **kw):
    """A rocket of the line-up, to its real shape: k units a metre, its feet at y."""
    body = world.R_BY[name]() if name in world.R_BY else name
    return f'<g transform="translate({f(x)} {f(y)}) scale({k / 10:g})" stroke="{INK}" stroke-width=".8">{body}</g>'


def rising(name, x, y, k, ground, fl=1, L=34, xs=(0,), far=26):
    """A rocket that has just left the ground."""
    fire = ''.join(flame(x + d, y - .5, fl, L, not i) for i, d in enumerate(xs))
    return mv('grow', trail(x, y + 6, ground + 3, 2.6 * fl * (1 + len(xs) * .4), 8 * fl)) + mv('rise', fire + craft(name, x, y, k), f'--y:{far}px')


D['hSnow1'] = '<g id="hSnow1">' + ''.join(circ((i * 53) % 240 - 30, (i * 37) % 150, .7 + (i % 3) * .3, '#fff', None) for i in range(15)) + '</g>'


def leaves():
    o = path('M0 0 Q0 -18 3 -30', stroke='#2D4F38', w=1.5)
    for dx, dy in ((-11, 3), (-9, -4), (-3, -7), (5, -6), (10, -2), (11, 5)):
        o += path(f'M3 -30 q{f(dx * .5)} {f(dy - 4)} {dx} {dy} q{f(-dx * .4)} -1.500 {-dx} {-dy} Z', '#2D4F38', None)
    return o


D['hPalm'] = f'<g id="hPalm">{leaves()}</g>'


def palm(x, y, h, lean=1):
    return put(x, y, mv('sway', '<use href="#hPalm"' + (' transform="scale(-1 1)"' if lean < 0 else '') + '/>', f'animation-delay:-{x % 5}s'), 0, round(h / 30, 2))


def tower(x, y, w, h, c='#6F7E88', n=8):
    d = f'M{x} {y} V{y - h} M{x + w} {y} V{y - h} ' + ' '.join(f'M{x} {f(y - h * i / n)} h{w} L{x} {f(y - h * (i + 1) / n)}' for i in range(n)) + f' M{x} {y - h} h{w}'
    return path(d, stroke=c, w=.9)


# ---------------------------------------------------------------- people and things
def suit(k=1, wave=False):
    """A person in a space suit, about 50 units high, around the middle of the chest."""
    limb = lambda d, w=7.4: path(d, stroke='#8F999E', w=w + 1.1, extra='stroke-linecap="round" stroke-linejoin="round"') + path(d, stroke='#EFEEE8', w=w, extra='stroke-linecap="round" stroke-linejoin="round"')
    o = rect(-11, -12, 22, 27, u('Steel'), '#4C5860', .6, 4) + limb('M-4 15 L-6 27 L-4 38') + limb('M4 15 L8 27 L13 36')
    o += limb('M-8 -4 L-17 4 L-15 14' if not wave else 'M-8 -4 L-18 -8 L-21 -18', 6.4) + limb('M8 -4 L18 1 L25 -6', 6.4) + rect(-9, -9, 18, 26, u('Tube'), '#7E888D', .6, 5)
    o += rect(-5, -1, 10, 7, '#A9B4BA', '#5E6A72', .5, 1) + circ(-2.4, 2.4, 1, '#C8503C', None) + circ(1.6, 2.4, 1, '#3E7CB0', None) + path('M-9 11 H9', stroke='#AEB6B9', w=.8)
    o += circ(0, -17, 9.4, u('Ball'), '#7E888D', .6) + el(.6, -16.4, 7, 6, u('Visor'), 'stroke="#5A3A18" stroke-width=".6"') + path('M-3.600 -19.500 q3 -2.600 6.400 -1.400', stroke='#FFFAE6', w=1.2, extra='stroke-linecap="round"')
    return f'<g transform="scale({k:g})">{o}</g>'


def cells(x, y, w, h, nx, ny, c='Cell', line='#8FB7DC'):
    """A solar panel."""
    d = ''.join(f'M{f(x + w * i / nx)} {f(y)} v{f(h)} ' for i in range(1, nx)) + ''.join(f'M{f(x)} {f(y + h * i / ny)} h{f(w)} ' for i in range(1, ny))
    return rect(x, y, w, h, u(c), '#1A2A3C', .6) + path(d, stroke=line, w=.35, extra=op(.8))


def candle(x, y, k=1):
    return el(x, y + .5, 13 * k, 2.6 * k, '#FFC97A', op(.25)) + glow(x, y - 12 * k, 17 * k, .7) + path(f'M{f(x - 3.4 * k)} {f(y)} V{f(y - 9 * k)} Q{f(x)} {f(y - 10.4 * k)} {f(x + 3.4 * k)} {f(y - 9 * k)} V{f(y)} Z', '#F1E9D8', None) + path(f'M{f(x)} {f(y - 9.4 * k)} q{f(-2.6 * k)} {f(-3.4 * k)} 0 {f(-8 * k)} q{f(2.6 * k)} {f(4.600 * k)} 0 {f(8 * k)} Z', '#FFE9B0', None)


def big(x, y, r=1.5):
    """A bright star, to remember someone by."""
    return glow(x, y, r * 5, .6) + path(f'M{f(x)} {f(y - r * 2.8)} L{f(x + r * .5)} {f(y - r * .5)} L{f(x + r * 2.8)} {f(y)} L{f(x + r * .5)} {f(y + r * .5)} L{f(x)} {f(y + r * 2.8)} L{f(x - r * .5)} {f(y + r * .5)} L{f(x - r * 2.8)} {f(y)} L{f(x - r * .5)} {f(y - r * .5)} Z', '#FFF8E2', None)


def waves(x, y, a=0, n=3, r0=9, step=8, c='#FFC46B'):
    return put(x, y, ''.join(mv('radio', path(f'M{f((r0 + i * step) * .7)} {f(-(r0 + i * step) * .7)} A{r0 + i * step} {r0 + i * step} 0 0 1 {f((r0 + i * step) * .7)} {f((r0 + i * step) * .7)}', stroke=c, w=1.3, extra='stroke-linecap="round"'), f'animation-delay:{i * .35:g}s') for i in range(n)), a)


def sheet():
    """A page from an old book."""
    return rect(0, 0, W0, H0, u('Paper'), None) + path('M0 0 H240 V150 H0 Z', stroke='#8A6A3C', w=9, extra=op(.16)) + el(204, 128, 20, 11, '#A9844A', op(.14)) + el(30, 132, 15, 8, '#A9844A', op(.12))


def pen(d, c='#4F3B22', w=1.1, s=0, extra=''):
    """A line that is drawn while one looks."""
    return f'<path class="h-pen" style="animation-delay:{s:g}s" pathLength="1" d="{d}" fill="none" stroke="{c}" stroke-width="{f(w)}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def scrawl(x, y, w, rows, gap=5, seed=1):
    r, d = random.Random(seed), ''
    for i in range(rows):
        a = x
        while a < x + w - 4:
            q = 4 + 9 * r.random()
            d += f'M{f(a)} {f(y + i * gap)} q{f(q * .25)} -1.800 {f(q * .5)} 0 t{f(min(q, x + w - a) * .5)} 0 '
            a += q + 3
    return path(d, stroke='#6D5534', w=.7, extra=op(.65))


# ---------------------------------------------------------------- the scenes
def scenes():
    P = {}

    # ---- powder
    arrow = path('M-30 0 H30', stroke='#8A6236', w=1.6) + path('M30 -2.600 L38 0 L30 2.600 Z', u('Steel'), None) + path('M-30 0 l-6 -4 h7 l5 4 l-5 4 h-7 Z', '#EFE8D8', None) + rect(-4, -5.4, 20, 5, u('Red'), '#5B1D14', .5, 1) + path('M0 -5.400 v5 M12 -5.400 v5', stroke='#F0C987', w=.7) + f'<g transform="translate(-4 -2.900) rotate(90)">{flame(0, 0, .55, 34)}</g>'
    wall = path('M0 150 V82 H4 V77 H10 V82 H16 V77 H22 V82 H28 V77 H34 V82 H40 V77 H46 V82 H52 V77 H58 V82 H63 L70 150 Z', u('Stone'), None) + path('M0 92 H64 M0 102 H65 M0 112 H66 M0 122 H67 M0 132 H68 M8 82 v10 M24 82 v10 M40 82 v10 M56 82 v10 M16 92 v10 M32 92 v10 M48 92 v10 M8 102 v10 M24 102 v10 M40 102 v10 M56 102 v10 M16 112 v10 M32 112 v10 M48 112 v10', stroke='#3B332B', w=.5, extra=op(.6))
    gate = rect(10, 58, 34, 20, '#6E2C22', None) + path('M3 60 Q12 57 15 49 H39 Q42 57 51 60 Q40 58.500 27 58.500 Q14 58.500 3 60 Z M10 49.500 Q17 47 19 41 H35 Q37 47 44 49.500 Q35 48.500 27 48.500 Q18 48.500 10 49.500 Z', '#27343A', None) + path('M16 62 v15 M24 62 v15 M31 62 v15 M38 62 v15', stroke='#E9A94F', w=1.2) + glow(27, 69, 15, .6)
    tents = ''.join(path(f'M{x} {y} Q{x} {f(y - 8 * k)} {f(x + 9 * k)} {f(y - 12 * k)} Q{f(x + 18 * k)} {f(y - 8 * k)} {f(x + 18 * k)} {y} Z', '#C9B99A', None) + path(f'M{f(x + 7 * k)} {y} v{f(-6 * k)} h{f(4 * k)} v{f(6 * k)}', '#3A3029', None) for x, y, k in ((168, 118, .8), (190, 121, 1), (216, 118, .85)))
    P['fire'] = sky('Dusk') + hills(112, 22, '#5B4258', 5) + hills(121, 9, '#3B3140', 9) + rect(0, 118, 240, 32, u('Dark'), None) + tents + glow(186, 121, 9) + glow(212, 119, 8) + wall + gate + ''.join(mv('fly', put(0, 0, arrow, a, k), f'--x:{dx}px;--y:{dy}px;animation-delay:-{d}s', f'translate({x} {y})') for x, y, a, k, dx, dy, d in ((112, 62, -14, 1, -70, 22, 0), (160, 45, 2, .72, -96, 6, 1.4), (190, 78, 20, .6, -110, -34, 2.7)))
    st = [('#C99A5B', 48, 98, 24), ('#DBB278', 98, 142, 19.5), ('#EBCF9C', 142, 180, 15)]
    P['haas'] = sheet() + ''.join(mv('nudge', path(f'M{a} {76 - r} H{b} V{76 + r} H{a} Z', c, None, extra=op(.8)) + path(''.join(f'M{a + 3} {f(76 + r - 2 - j * 3.2)} H{b - 3} ' for j in range(4)), stroke='#7A5A30', w=.4, extra=op(.7)) + pen(f'M{a} {76 - r} H{b} V{76 + r} H{a} Z M{a + 6} {76 - r} V{76 + r}', s=i * .5), f'--x:{-5 + i * 5}px') for i, (c, a, b, r) in enumerate(st)) + mv('nudge', path('M180 61 L208 76 L180 91 Z', '#B5503C', None, extra=op(.85)) + pen('M180 61 L208 76 L180 91 Z', s=1.5), '--x:10px')
    P['haas'] += mv('nudge', ''.join(pen(f'M48 {76 + s * 20} Q34 {76 + s * 26} 22 {76 + s * 36} L30 {76 + s * 20} Z', '#8E3123', 1.1, .2) for s in (1, -1)) + f'<g transform="translate(48 76) rotate(90)">{flame(0, 0, 1.1, 26, False)}</g>', '--x:-5px') + scrawl(60, 117, 122, 4) + pen('M73 52 L82 38 M120 56 L126 40 M161 61 L168 44', w=.7, s=2) + ''.join(text(x, y, n, 9, '#6D5534', 'middle') for x, y, n in ((84, 36, '1'), (128, 38, '2'), (170, 42, '3')))
    dome = lambda x, y, k: path(f'M{f(x - 13 * k)} {y} V{f(y - 7 * k)} Q{f(x - 12 * k)} {f(y - 21 * k)} {x} {f(y - 22 * k)} Q{f(x + 12 * k)} {f(y - 21 * k)} {f(x + 13 * k)} {f(y - 7 * k)} V{y} Z M{f(x - .4)} {f(y - 22 * k)} v{f(-4 * k)} h.8 v{f(4 * k)} Z', '#14233F', None)
    mina = lambda x, y, h: path(f'M{x - 1.2} {y} V{y - h} L{x} {y - h - 7} L{x + 1.2} {y - h} V{y} Z M{x - 2} {f(y - h * .72)} h4 v1.400 h-4 Z', '#14233F', None)
    rider = rect(-5, -16, 10, 30, u('RedV'), '#5B1D14', .6, 1.5) + path('M-5 -16 L0 -27 L5 -16 Z', '#E3A95B', '#5B1D14', .6) + path('M-5 -8 h10 M-5 6 h10', stroke='#F0C987', w=1) + flame(-2.6, 14, .6, 34) + flame(2.6, 14, .6, 34, False) + path('M5 -2 Q12 -4 13.500 4 L13 13 H7 L5 10 Z', '#2F7C74', '#123A36', .5) + path('M7 13 L6 20 M12 13 L12.500 20', stroke='#D8C6A0', w=2.4) + path('M10 0 L4 -5', stroke='#2F7C74', w=2.6, extra='stroke-linecap="round"') + circ(10.5, -6, 3.2, '#E8C5A4', None) + path('M6.800 -7 Q10.500 -13.500 14.300 -7 Z', '#F5F1E6', None) + path('M12 -4 q2 1 1 3', stroke='#4A2F22', w=1.2)
    P['lagari'] = sky('Night', 0) + glow(196, 32, 30, .5, False) + path('M199 22.500 A10 10 0 1 0 205.500 35.500 A8.500 8.500 0 0 1 199 22.500 Z', '#F6ECCB', None) + path('M0 112 V100 Q24 92 52 97 T118 96 T180 99 T240 95 V112 Z', '#0E1B34', None) + dome(38, 101, 1.25) + dome(20, 102, .7) + dome(56, 102, .7) + mina(12, 102, 32) + mina(66, 102, 32) + mina(5, 102, 24) + dome(222, 99, .6) + mina(212, 99, 20) + ''.join(circ(x, y, .7, '#FFD27A', None) for x, y in ((30, 97), (38, 96), (46, 97), (84, 101), (92, 103), (107, 101), (150, 103), (163, 102), (186, 103), (228, 97))) + water(108, 'SeaN') + shine(196, 109) + shine(128, 113, '#FFB45E', 5) + mv('hover', put(0, 0, rider, 8, 1.15), '', 'translate(128 58)')
    P['lagari'] += path('M176 128 h22 l-4 5 h-14 Z', '#0B1528', None) + path('M187 128 V113 l9 12 Z', '#D9CDB2', None, extra=op(.8))
    iron = path('M-58 1.500 H20', stroke='#9A7240', w=2.2) + rect(-6, -6, 38, 10, u('Steel'), '#2B363E', .7, 1.5) + path('M32 -6 L42 -1 L32 4 Z', '#4C5860', None) + path('M2 -6 v10 M24 -6 v10', stroke='#2B363E', w=1.2) + f'<g transform="translate(-6 -1) rotate(90)">{flame(0, 0, .8, 40)}</g>'
    fort = path('M150 116 V94 H156 V90 H160 V94 H166 V90 H170 V94 H176 V82 Q184 72 192 82 V94 H198 V90 H202 V94 H208 V90 H212 V94 H240 V116 Z', '#6B4538', None) + path('M178 116 V104 Q184 97 190 104 V116 Z', '#2A1B1A', None)
    P['mysore'] = sky('Dusk') + el(60, 104, 40, 40, u('Sun'), op(.8)) + hills(112, 24, '#6B4659', 12) + fort + hills(121, 8, '#3F3A33', 7) + rect(0, 122, 240, 28, '#2C2B25', None) + palm(222, 124, 30, -1) + palm(20, 128, 26) + ''.join(mv('fly', put(0, 0, iron, a, k), f'--x:{dx}px;--y:{dy}px;animation-delay:-{d}s', f'translate({x} {y})') for x, y, a, k, dx, dy, d in ((128, 62, -24, 1.05, -92, 42, 0), (178, 38, -14, .55, -110, 28, 1.6), (72, 92, -34, .5, -50, 34, 2.8)))
    P['tsiolkovsky'] = sheet() + path('M36 88 Q36 66 74 65 H146 Q188 66 212 88 Q188 110 146 111 H74 Q36 110 36 88 Z', '#F8F0DC', None) + path('M76 69 H112 V107 H76 Z', '#9CCBE2', None, extra=op(.75)) + path('M118 69 H148 V107 H118 Z', '#E7B877', None, extra=op(.75)) + pen('M36 88 Q36 66 74 65 H146 Q188 66 212 88 Q188 110 146 111 H74 Q36 110 36 88 Z', w=1.5) + pen('M76 65 V111 M115 65 V111 M148 66 V110 M115 88 H56 L36 84 M56 88 L36 92', s=.8) + pen('M36 84 L18 74 V102 L36 92', s=1.2) + f'<g transform="translate(18 88) rotate(90)">{flame(0, 0, 1.1, 16, False)}</g>' + pen('M164 88 m-8 0 a8 8 0 1 0 16 0 a8 8 0 1 0 -16 0 M180 88 m-4 0 a4 4 0 1 0 8 0 a4 4 0 1 0 -8 0', s=1.4)
    P['tsiolkovsky'] += mv('ink', text(136, 46, 'Δv = u · ln (m₀ / m₁)', 17, '#4F3B22', 'middle')) + scrawl(52, 124, 150, 3, seed=6) + pen('M80 52 Q134 56 190 51', '#8E3123', 1, 2)

    # ---- liquid
    frame = path('M88 122 L112 40 M152 122 L128 40 M94 102 H146 M101 78 H139 M94 102 L139 78 M146 102 L101 78', stroke='#7A5736', w=1.8) + path('M88 122 L112 40', stroke='#B08A5C', w=.6)
    rocket = path('M115.500 36 V92 M124.500 36 V92', stroke='#8B979E', w=1.3) + rect(116, 25, 8, 9, u('TubeV'), '#59656D', .6, 1) + path('M116 25 L120 17 L124 25 Z', u('TubeV'), '#59656D', .6) + path('M118 34 L116.500 40 H123.500 L122 34 Z', '#4C5860', None) + flame(120, 40, .65, 38) + rect(114.5, 76, 11, 12, u('Gold'), '#59401A', .6, 1.5) + rect(114.5, 90, 11, 9, u('Steel'), '#3F4A51', .6, 1.5) + path('M113.500 76 L120 70 L126.500 76 Z', '#59656D', None)
    snow = ''.join(mv('snow', f'<use href="#hSnow1" x="{k * 60}"/><use href="#hSnow1" x="{k * 60}" y="-150"/>', f'animation-duration:{16 + k * 7}s') for k in range(2))
    bare = lambda x, y, h: path(f'M{x} {y} V{y - h} M{x} {f(y - h * .4)} l{f(-h * .28)} {f(-h * .3)} M{x} {f(y - h * .55)} l{f(h * .26)} {f(-h * .3)} M{x} {f(y - h * .75)} l{f(-h * .18)} {f(-h * .25)}', stroke='#5C5550', w=1)
    P['goddard'] = sky('Day') + path('M0 108 Q60 94 128 101 T240 96 V150 H0 Z', '#B9CBD6', None) + path('M178 104 V88 L191 80 L204 88 V104 Z', '#8E4436', None) + path('M175 89.500 L191 79 L207 89.500', stroke='#F2F6F8', w=2) + rect(187, 95, 7, 9, '#4E2720', None) + bare(218, 105, 26) + bare(228, 108, 20) + bare(20, 108, 24) + path('M0 118 Q80 108 150 116 T240 113 V150 H0 Z', u('Snow'), None) + el(120, 123, 40, 4, '#8FA4B2', op(.45)) + mv('hover', rocket) + frame + el(50, 134, 12, 2, '#8FA4B2', op(.6)) + person(50, 134, 40, '#3F3A38') + path('M43.500 98 h13 M46 98 v-3.500 h8 v3.500', '#2A2420', '#2A2420', 1.4) + snow
    arch = lambda r, c, w: path(f'M{f(176 - r)} 150 V{f(92 - r * .1)} A{f(r)} {f(r)} 0 0 1 {f(176 + r)} {f(92 - r * .1)} V150', stroke=c, w=w)
    row = lambda x, y, h, c: circ(x, y - h * .9, h * .1, c, None) + path(f'M{f(x - h * .15)} {y} L{f(x - h * .15)} {f(y - h * .66)} Q{f(x)} {f(y - h * .86)} {f(x + h * .15)} {f(y - h * .66)} L{f(x + h * .13)} {y} Z', c, None)
    P['v2'] = rect(0, 0, 240, 150, '#0C1016', None) + path('M116 150 V86 A60 60 0 0 1 236 86 V150 Z', '#1D232B', None) + path('M146 150 V89 A30 30 0 0 1 206 89 V150 Z', '#38404A', None) + glow(176, 74, 38, .55) + ''.join(arch(r, c, w) for r, c, w in ((60, '#4A525C', 4), (46, '#3E4650', 2.6), (36, '#59626D', 1.8), (30, '#6E7884', 1.2))) + path('M176 26 V58', stroke='#6E7884', w=.8) + path('M170 62 Q176 54 182 62 Z', '#8A929B', None) + path('M170 62 L140 150 H212 L182 62 Z', u('Shaft'), None) + ''.join(row(x, y, h, c) for x, y, h, c in ((160, 122, 24, '#232A33'), (168, 121, 23, '#1B212A'), (177, 122, 24, '#232A33'), (186, 121, 23, '#1B212A'), (152, 130, 31, '#141A22'), (163, 131, 32, '#10151C'), (175, 131, 31, '#141A22'), (187, 131, 32, '#10151C'), (199, 130, 31, '#141A22')))
    P['v2'] += rect(0, 138, 240, 12, '#0A0E13', None) + path('M0 141 H240', stroke='#4A525C', w=1.2) + f'<g transform="translate(8 119) rotate(90) scale(.82)" stroke="{INK}" stroke-width=".8">{world.R_BY["v2"]()}</g>' + ''.join(path(f'M{x} 128 L{x - 5} 141 H{x + 5} Z', '#3E4650', None) for x in (34, 72, 104))

    # ---- the race
    ball = path('M-4 -14 Q-44 -26 -92 -22 M-10 -10 Q-46 -8 -96 6 M-10 9 Q-44 22 -88 40 M-2 15 Q-34 36 -66 62', stroke='#5E6A72', w=1.9, extra='stroke-linecap="round"') + path('M-4 -14.500 Q-44 -26.500 -92 -22.500 M-10 -10.500 Q-46 -8.500 -96 5.500 M-10 8.500 Q-44 21.500 -88 39.500 M-2 14.500 Q-34 35.500 -66 61.500', stroke='#E4EBEE', w=.7) + circ(0, 0, 23, u('Ball'), None) + path('M-3 -22.800 Q5 0 -3 22.800', stroke='#59656D', w=.9) + ''.join(circ(-1 + 2.4 * math.sin(a), 21 * math.cos(a), .7, '#59656D', None) for a in (.35, .75, 1.15, 1.57, 2, 2.4, 2.8)) + ''.join(rect(x, y, 5, 5, '#7E8A92', '#3F4A51', .5, 1) for x, y in ((-8, -17), (-15, -12), (-15, 7), (-7, 12))) + path('M3 -17 Q12 -14 15 -5', stroke='#fff', w=2, extra=op(.8) + ' stroke-linecap="round"')
    P['sputnik'] = sky() + earth(116, 4) + mv('float', put(0, 0, ball, -10), '', 'translate(146 58)') + waves(152, 57, -8, 4, 27, 9)
    dog = path('M-17 27 Q-19 10 -10 4 L10 4 Q19 10 17 27 Z', '#EFE8DB', None) + path('M-14 14 Q0 20 14 14 L15 20 Q0 26 -15 20 Z', '#7C8E7E', None) + path('M-11 -11 Q-19 -17 -17 -4 Q-15 0 -10 -2 Z M11 -11 Q19 -17 17 -4 Q15 0 10 -2 Z', '#5B3A28', None) + path('M-12 -4 Q-13 -17 0 -18 Q13 -17 12 -4 Q11 3 6 8 Q3 12 0 12 Q-3 12 -6 8 Q-11 3 -12 -4 Z', '#8A5B3D', None) + path('M-3 -18 Q0 -19 3 -18 Q2 -8 5 0 Q7 6 3 10 Q0 13 -3 10 Q-7 6 -5 0 Q-2 -8 -3 -18 Z', '#F6F1E7', None) + ''.join(circ(s * 5.6, -4, 1.9, '#1C1310', None) + circ(s * 5.6 + .7, -4.8, .6, '#fff', None) for s in (1, -1)) + path('M-2.600 5 Q0 3.400 2.600 5 Q1.800 7.800 0 7.800 Q-1.800 7.800 -2.600 5 Z', '#1C1310', None) + path('M0 7.800 v2 M0 9.800 q-2.400 1.400 -4 0 M0 9.800 q2.400 1.400 4 0', stroke='#5B3A28', w=.7)
    P['laika'] = sky() + earth(124, 9) + circ(136, 66, 47, u('Steel'), '#2B363E', 1) + circ(136, 66, 41, '#3E4A53', None) + circ(136, 66, 37, u('Port'), '#1A252D', 1.2) + ''.join(circ(136 + 44 * math.cos(i * math.pi / 6), 66 + 44 * math.sin(i * math.pi / 6), 1.5, '#4C5860', '#E4EBEE', .4) for i in range(12)) + '<clipPath id="hsk"><circle cx="136" cy="66" r="36.400"/></clipPath><g clip-path="url(#hsk)">' + rect(96, 92, 80, 20, '#54646F', None) + put(136, 72, dog, 0, 1.08) + '</g>' + path('M110 48 Q116 38 128 34', stroke='#fff', w=2.4, extra=op(.4) + ' stroke-linecap="round"')
    vostok = path('M18 -14 L30 -17 Q33 -17 33 -14 V14 Q33 17 30 17 L18 14 Z', u('Steel'), '#2B363E', .7) + path('M33 -14 L50 -8 V8 L33 14 Z', u('Steel'), '#2B363E', .7) + path('M50 -5 L57 -8 V8 L50 5 Z', '#4C5860', '#2B363E', .5) + ''.join(circ(24 + (i % 2) * 5, y, 3.3, u('Ball'), '#59656D', .4) for i, y in enumerate((-17.5, -11.5, -4, 3.5, 11, 17))) + circ(0, 0, 21, u('Tan'), '#3F3324', .7) + path('M-6 -20 Q2 0 -6 20 M8 -19.400 Q15 0 8 19.400', stroke='#5F4E3A', w=.6) + path('M17 -12 Q22 0 17 12', stroke='#D8DEE1', w=1.6) + circ(-9, -3, 6.4, '#4C5860', '#E4EBEE', .8) + circ(-9, -3, 4.6, u('Port'), None) + path('M-12 -5 q1.500 -2.500 4 -2.600', stroke='#fff', w=.8) + path('M52 -8 L70 -20 M52 8 L70 22 M-2 -21 L-8 -34', stroke='#AEB9BF', w=.8)
    P['gagarin'] = sky() + el(214, 116, 62, 42, u('Sun'), op(.9)) + earth(114, 0, False) + path('M0 140 Q120 89 240 140 V150 H0 Z', '#02060F', None, extra=op(.22)) + mv('float', put(0, 0, vostok, -8, 1.12), '', 'translate(112 58)')
    face = circ(0, 0, 21, u('Port'), None) + path('M-15 16 Q-13 7 0 7 Q13 7 15 16 L14 26 H-14 Z', '#EFEEE8', None) + path('M-12 -1 Q-12 -14 0 -14 Q12 -14 12 -1 Q12 12 0 14 Q-12 12 -12 -1 Z', '#F0CDB0', None) + path('M-13 3 Q-15 -17 0 -17 Q15 -17 13 3 Q12 -7 6 -9 Q-2 -5 -10 -8 Q-12 -4 -13 3 Z', '#5A3A28', None) + ''.join(el(s * 4.6, -.6, 1.2, 1.5, '#2B1B14') + path(f'M{f(s * 4.6 - 2.2)} -4.400 q2.200 -1.400 4.400 0', stroke='#5A3A28', w=.7) for s in (1, -1)) + path('M0 .500 q1.200 3 -.6 3.400', stroke='#C99878', w=.7) + path('M-3.400 7.200 q3.400 2.400 6.800 0', stroke='#A6503F', w=1.1, extra='stroke-linecap="round"')
    P['tereshkova'] = sky() + ''.join(el(134, 70, 74 + i * 9, 20 + i * 5, 'none', f'stroke="#FFC46B" stroke-width=".7" opacity="{.75 - i * .1:.2f}" transform="rotate(-16 134 70)"') for i in range(6)) + put(134, 70, mv('ox', mv('oy', el(0, 0, 7, 7, u('Glow')) + circ(0, 0, 1.8, '#FFE9B0', None))), -16) + earth(122, 14) + path('M96 122 Q98 94 118 90 H150 Q170 94 172 122 Q134 112 96 122 Z', u('Orange'), None) + path('M112 92 L108 117 M156 92 L160 117 M134 98 V114', stroke='#8E3F10', w=.8) + el(134, 91, 22, 6, u('Steel'), 'stroke="#3F4A51" stroke-width=".6"') + circ(134, 62, 29, u('Ball'), '#59656D', .6) + put(134, 63, face) + circ(134, 63, 22, 'none', '#7E888D', 2.4) + path('M117 52 Q122 43 133 42', stroke='#fff', w=2.4, extra=op(.55) + ' stroke-linecap="round"') + ''
    air = ''.join(rect(48 + i * 7, 48 - (i % 2), 7.4, 28 + 2 * (i % 2), u('Olive'), '#2F3A2D', .5, 2.5) for i in range(5))
    P['leonov'] = sky() + el(226, 20, 34, 34, u('Sun')) + earth(112, 2) + circ(16, 62, 34, u('Tan'), '#3F3324', .7) + path('M34 34 Q46 62 34 90', stroke='#5F4E3A', w=.8) + circ(12, 58, 8, '#4C5860', '#E4EBEE', .9) + circ(12, 58, 5.6, u('Port'), None) + air + el(83.5, 62, 4, 13, '#1A252D', 'stroke="#C9D3DA" stroke-width="1.200"') + mv('tether', path('M84 62 C104 88 116 46 132 72 S150 72 154 62', stroke='#FFC46B', w=1.3)) + mv('float', put(0, 0, suit(.92, True), 16), '--a:7deg', 'translate(168 60)')
    dunes = path('M0 122 Q40 106 86 119 T168 114 T240 118 V150 H0 Z', u('Sand'), None) + path('M0 134 Q56 118 118 130 T240 126 V150 H0 Z', '#D3A263', None) + path('M118 130 Q160 122 200 137 L118 150 Z', '#B98549', None, extra=op(.5))
    P['asterix'] = sky('Day') + el(206, 28, 38, 38, u('Sun')) + hills(118, 12, '#D9B98C', 3) + dunes + tower(150, 123, 8, 34, '#7A6A58', 6) + rect(170, 112, 18, 10, '#E9E0CE', None) + rect(170, 110, 18, 2.4, '#B9A98C', None) + rising('diamant', 118, 84, 3.6, 122, .75, 34) + billow(118, 126, 44)
    P['hard'] = sky('Night', 0) + hills(118, 9, '#122036', 8) + tower(196, 116, 7, 56, '#2B4058', 9) + rect(0, 116, 240, 34, u('Dark'), None) + ''.join(big(x, y) for x, y in ((92, 44), (116, 33), (141, 42), (196, 34))) + candle(72, 130, 1.05) + candle(96, 133, 1.15) + candle(120, 130, 1.05) + candle(164, 132, 1.15)
    crater = lambda x, y, r: el(x, y, r, r * .3, '#7E8587') + path(f'M{f(x - r)} {y} A{r} {f(r * .3)} 0 0 0 {f(x + r)} {y}', stroke='#EDEDE8', w=.8)
    moon = path('M0 110 Q40 98 84 105 T168 101 T240 107 V150 H0 Z', u('Moon'), None) + path('M0 107 Q30 90 58 103 Q36 104 0 112 Z', '#A6ABAC', None)
    legs = path('M-17 6 L-33 28 M17 6 L33 28 M-15 14 L-27 20 M15 14 L27 20 M0 14 V27', stroke='#C99A46', w=1.8) + ''.join(el(x, 28.5, 5.4, 1.5, '#D9B25A', 'stroke="#7F5620" stroke-width=".5"') for x in (-33, 0, 33))
    eagle = legs + path('M-5 14 L-8 22 H8 L5 14 Z', '#59656D', None) + path('M-20 0 L-15 -5 H15 L20 0 V10 L15 14 H-15 L-20 10 Z', u('Gold'), '#6B4818', .7) + path('M-9 -5 V14 M9 -5 V14 M-20 5 H20', stroke='#7F5620', w=.6) + path('M-13 -6 L-16 -16 L-9 -27 H8 L15 -18 L13 -6 Z', u('Steel'), '#3F4A51', .7) + path('M-10 -20 L-4 -20 L-8 -14 Z M5 -20 L11 -19 L9 -14 Z', '#14202B', None) + rect(-4, -14, 8, 8, '#7E8A92', '#3F4A51', .5) + path('M-9 -27 V-32 M8 -27 L13 -36', stroke='#C9D3DA', w=.8) + path('M10 -37 q3 5 8 3', stroke='#C9D3DA', w=1.6) + path('M-3 -4 L-8 27 M3 -4 L-2 27 M-4 2 h5 M-5 8 h5 M-6 14 h5 M-7 20 h5', stroke='#E9E4D4', w=.7)
    P['apollo11'] = sky('Space', 1) + '<g transform="translate(34 -6)">' + circ(66, 46, 13, u('World'), None) + '<path d="M57 42 q6 -7 13 -3 q3 5 -3 8 q-6 3 -10 -5 Z M66 53 q5 -2 8 0 q-3 4 -7 3 Z" fill="#5F9560"/><path d="M56 48 q9 -2 14 1 M60 37 q8 -1 13 3" stroke="#fff" stroke-width="1.300" fill="none" opacity=".75"/>' + path('M66 33 a13 13 0 0 1 0 26 a18 18 0 0 0 0 -26 Z', '#03060F', None, extra=op(.6)) + '</g>' + moon + crater(26, 126, 13) + crater(214, 134, 17) + crater(118, 141, 9) + path('M196 118 L232 124 L160 122 Z', '#4E5558', None, extra=op(.45)) + put(170, 92, eagle, 0, 1.12) + ''.join(el(x, y, 1.7, .8, '#666D70') for x, y in ((104, 129), (110, 127), (116, 129.5), (122, 127.5), (128, 128.5), (134, 126.5))) + path('M92 132 L122 137 L94 136 Z', '#4E5558', None, extra=op(.5)) + mv('step', put(92, 103, suit(.78)))

    # ---- many countries
    ohsumi = path('M-9 2 L-6 -20 Q0 -24 6 -20 L9 2 Z', u('TubeV'), '#3F4A51', .7) + circ(0, 11, 11, u('Ball'), '#3F4A51', .7) + path('M-9 2 H9 M-8 -6 H8', stroke='#59656D', w=.7) + path('M0 21 L-3 27 H3 Z', '#3F4A51', None) + path('M-8 -4 L-24 -12 M8 -4 L24 -12 M-7 -12 q-9 -2 -8 -12 M7 -12 q9 -2 8 -12', stroke='#C9D3DA', w=1)
    dfh = path('M-14 -14 L-44 -40 M14 -14 L44 -40 M-14 14 L-44 40 M14 14 L44 40', stroke='#C9D3DA', w=1) + circ(0, 0, 19, u('Ball'), '#3F4A51', .7) + path('M-18 -6 H18 M-18 6 H18 M-13 -14 H13 M-13 14 H13 M-9 -16.500 Q-13 0 -9 16.500 M9 -16.500 Q13 0 9 16.500 M0 -19 V19', stroke='#4C5860', w=.6) + rect(-19, -2.6, 38, 5.2, '#4C5860', None, extra=op(.75))
    P['asia'] = sky() + earth(114, 12) + mv('float', put(0, 0, ohsumi, 14, 1.05), '', 'translate(82 66)') + mv('float', mv('spin', dfh), 'animation-delay:-3s', 'translate(170 54)') + waves(178, 54, 0, 3, 26, 8)
    station = cells(-10, -48, 16, 28, 2, 4) + cells(-10, 20, 16, 28, 2, 4) + cells(-86, -42, 13, 26, 2, 4) + cells(-86, 16, 13, 26, 2, 4) + path('M-2 -20 V-12 M-2 20 V12 M-79.500 -16 V-9 M-79.500 16 V9', stroke='#AEB9BF', w=1.6) + path('M-92 -9 H-70 L-62 -6 V6 L-70 9 H-92 Q-96 0 -92 -9 Z', u('Olive'), '#2F3A2D', .7) + rect(-62, -5, 10, 10, u('Steel'), '#2B363E', .6) + rect(-52, -8.5, 26, 17, u('Tube'), '#3F4A51', .7, 1.5) + path('M-26 -8.500 L-18 -12 V12 L-26 8.500 Z', u('Tube'), '#3F4A51', .7) + rect(-18, -12, 24, 24, u('Tube'), '#3F4A51', .7) + path('M6 -12 L16 -16 V16 L6 12 Z', u('Tube'), '#3F4A51', .7) + rect(16, -16, 34, 32, u('Tube'), '#3F4A51', .7, 2) + rect(50, -9, 14, 18, u('Steel'), '#2B363E', .7, 2) + path('M-44 -8.500 v17 M-34 -8.500 v17 M-8 -12 v24 M28 -16 v32 M39 -16 v32', stroke='#8E999E', w=.6) + ''.join(circ(x, -2, 2.3, '#FFD98F', '#59656D', .6) for x in (-39, -13, 22, 34, 45))
    P['salyut'] = sky() + earth(118, 7) + mv('float', put(0, 0, station, -5, .98), '--a:1deg', 'translate(138 68)') + ''.join(big(x, y, 1.2) for x, y in ((188, 22), (206, 15), (224, 24)))
    jungle = hills(113, 12, '#5F8F78', 4) + hills(122, 11, '#2F6147', 6, 17) + hills(131, 9, '#1F4A35', 13, 21)
    P['ariane'] = sky('Day') + cloud(196, 34, 1.1) + cloud(66, 56, .8, .6, 80) + jungle + el(124, 133, 62, 9, '#7C877B') + el(124, 132, 56, 7, '#98A294') + tower(139, 128, 10, 74, '#8A5A44', 9) + path('M139 66 h-8 M139 84 h-8', stroke='#8A5A44', w=1.6) + rising('ariane1', 118, 98, 1.62, 126, .72, 32) + billow(118, 131, 52) + palm(214, 138, 34, -1) + palm(228, 142, 26)
    P['slv'] = sky('Day') + el(206, 60, 36, 36, u('Sun')) + cloud(176, 30, .9, .7) + rect(0, 104, 240, 12, '#4E8FB0', None) + mv('wave', path('M10 108 h16 M60 111 h12 M150 107 h18 M196 112 h22', stroke='#E4F3F6', w=.8)) + path('M0 113 Q70 107 150 113 T240 111 V150 H0 Z', '#E2CB96', None) + path('M0 122 Q80 114 160 122 T240 119 V150 H0 Z', u('Grass'), None) + palm(28, 130, 34) + palm(44, 134, 26, -1) + palm(212, 132, 32, -1) + tower(134, 126, 8, 58, '#A4574A', 8) + rising('slv', 118, 94, 3, 124, .72, 34) + billow(118, 129, 46)
    P['shuttle'] = sky('Dawn') + el(196, 100, 60, 44, u('Sun')) + cloud(200, 36, 1, .5) + rect(0, 112, 240, 38, u('Sea'), None) + shine(196, 114, '#FFE9B8', 5) + path('M0 124 Q60 117 120 121 T240 126 V150 H0 Z', '#4B5B4E', None) + tower(150, 124, 13, 68, '#7D6B69', 9) + path('M150 64 h-9 M150 82 h-9', stroke='#7D6B69', w=2) + rising('shuttle', 116, 99, 1.42, 124, .8, 40, (-9, 9), 13) + billow(116, 132, 74)
    P['challenger'] = sky('Night', 1) + ''.join(big(x, y, 1.4) for x, y in ((92, 40), (112, 32), (133, 28), (154, 29), (175, 34), (194, 43), (211, 55))) + water(104, 'SeaN') + ''.join(shine(x, 105, '#BFD6EE', 3) for x in (92, 133, 175, 211)) + path('M0 132 Q60 122 118 134 T240 138 V150 H0 Z', '#0B1420', None) + candle(48, 136, 1)
    tr = path('M0 6 H176', stroke='#7E8A92', w=4.4) + path('M0 4.500 ' + ' '.join(f'L{f(4 + i * 8)} {7.5 if i % 2 == 0 else 4.5}' for i in range(22)), stroke='#D8DEE1', w=.6)
    arr = lambda x: ''.join(cells(x + d, y, 9, 40, 2, 10, 'Amber', '#FFE0A8') for d in (0, 11) for y in (-37, 9)) + rect(x + 8.6, -5, 3, 22, '#AEB9BF', None)
    iss = arr(0) + arr(25) + arr(131) + arr(156) + tr + path('M54 9 l6 20 l5 -1 l-4 -19 Z M122 9 l-6 20 l-5 -1 l4 -19 Z', '#F1F1EC', '#7E888D', .5) + rect(56, -6, 64, 11, u('Tube'), '#3F4A51', .6, 3) + rect(82, -22, 12, 48, u('TubeV'), '#3F4A51', .6, 3) + rect(98, 4, 9, 20, u('TubeV'), '#3F4A51', .6, 2.5) + rect(68, 4, 9, 16, u('Gold'), '#6B4818', .5, 2.5) + path('M68 -6 v11 M108 -6 v11 M82 -10 h12 M82 12 h12', stroke='#7E888D', w=.7) + path('M84 26 L86 33 H90 L92 26 Z', u('Olive'), '#2F3A2D', .5)
    P['iss'] = sky() + el(26, 112, 50, 34, u('Sun'), op(.8)) + earth(116, 5) + mv('float', put(-88, 0, iss), '--a:1deg', 'translate(144 66) rotate(-6) scale(.94)')
    P['columbia'] = sky('Dawn') + el(132, 112, 76, 40, u('Sun'), op(.75)) + hills(112, 10, '#8C6F78', 10) + hills(119, 6, '#5C4D58', 15) + rect(0, 117, 240, 33, '#2E2C33', None) + path('M0 117 Q120 112 240 117 V121 H0 Z', '#3D3940', None) + ''.join(candle(30 + i * 30, 131 + 2.4 * math.sin(i * math.pi / 6), 1) for i in range(7)) + path(''.join(f'M{x} 150 q{(x * 7) % 5 - 2} -5 {(x * 3) % 7 - 3} -{6 + x % 5} ' for x in range(4, 240, 7)), stroke='#17161B', w=.9)
    sz = ''.join(cells(x, y, w, h, 3, 5) for x, y, w, h in ((14, -52, 17, 34), (14, 18, 17, 34), (-46, -38, 14, 24), (-46, 14, 14, 24))) + path('M22 -18 V-13 M22 18 V13 M-39 -14 V-9 M-39 14 V9', stroke='#AEB9BF', w=1.6) + rect(-54, -10, 30, 20, u('Tube'), '#3F4A51', .7, 6) + rect(-60, -5, 7, 10, u('Steel'), '#2B363E', .6, 1.5) + path('M-24 -7 L-20 -8 Q-14 -13 2 -14 V14 Q-14 13 -20 8 L-24 7 Z', u('Olive'), '#2F3A2D', .7) + rect(2, -14, 34, 28, u('Tube'), '#3F4A51', .7, 1.5) + path('M36 -14 L44 -9 V9 L36 14 Z', u('Steel'), '#2B363E', .6) + path('M12 -14 v28 M26 -14 v28', stroke='#8E999E', w=.7) + rect(4, -13, 5, 26, '#B5503C', None, extra=op(.7)) + circ(-9, -3, 3, u('Port'), '#E4EBEE', .8) + circ(-39, -2, 2.6, '#FFD98F', '#59656D', .6)
    P['shenzhou'] = sky() + el(12, 118, 56, 34, u('Sun'), op(.7)) + earth(115, 16) + mv('float', put(0, 0, sz, 7, 1.04), '', 'translate(142 60)')

    # ---- now
    P['falcon1'] = sky('Day') + cloud(188, 30, 1.2) + cloud(60, 62, .9, .7, 75) + water(106) + path('M30 128 Q60 113 120 112 T214 129 Q120 142 30 128 Z', '#EAD9AC', None) + path('M52 124 Q80 114 122 114 T192 124 Q120 131 52 124 Z', u('Grass'), None) + palm(70, 124, 30) + palm(84, 121, 22, -1) + palm(174, 124, 28, -1) + tower(134, 120, 6, 44, '#8B979E', 6) + rising('falcon1', 120, 92, 3.1, 119, .66, 34) + billow(120, 122, 36)
    def lander(x, y, k, body, fl, dl=0, far=-58):
        legs = path(f'M{f(x - 1.7 * k)} {f(y - 5 * k)} L{f(x - 7.4 * k)} {f(y + .8 * k)} L{f(x - 1.6 * k)} {f(y - 1.500 * k)} M{f(x + 1.7 * k)} {f(y - 5 * k)} L{f(x + 7.4 * k)} {f(y + .8 * k)} L{f(x + 1.6 * k)} {f(y - 1.500 * k)}', stroke='#1B262F', w=max(1, k * .9))
        return mv('down', flame(x, y - 1, fl, 30) + craft(body, x, y, k) + legs, f'--y:{far}px;animation-delay:{dl}s')
    pad = lambda x, y, r, c='#59667C': el(x, y, r, r * .17, c, 'stroke="#D5DEE8" stroke-width="1.100"') + el(x, y, r * .55, r * .09, 'none', 'stroke="#D5DEE8" stroke-width=".700"')
    booster = world.falcon9(0, False)  # with a nose, as on the sides of the Falcon Heavy
    first = booster[:booster.rindex('<path')] + rect(-45, -468, 27, 5, '#4C5860', None) + rect(18, -468, 27, 5, '#4C5860', None) + rect(-9, -470, 18, 22, '#4C5860', None)  # a Falcon 9 stage: open on top, with its grid fins out
    P['landing'] = sky('Night', 1) + ''.join(circ(x, 117 + x % 3 * .5, .7, '#FFD27A', None) for x in range(6, 240, 11)) + rect(0, 118, 240, 32, u('Dark'), None) + glow(122, 130, 58, .65) + pad(122, 134, 62, '#4A5568') + ''.join(mv('puff', el(0, 0, 15, 8, u('Soft')), f'--x:{s * 52}px;--y:-3px;animation-delay:-{d}s', 'translate(122 133)') for s, d in ((1, 0), (-1, .8), (1, 2), (-1, 2.8))) + lander(122, 119, 2.05, first, .95)
    P['heavy'] = sky('Day') + cloud(150, 26, 1.1, .7) + rect(0, 102, 240, 14, '#4E8FB0', None) + path('M0 112 Q80 106 160 110 T240 108 V150 H0 Z', '#6E8A62', None) + path('M0 126 Q90 116 240 124 V150 H0 Z', '#58734F', None) + pad(86, 121, 34) + pad(178, 133, 44) + lander(86, 109, 1.5, booster, .62, .5, -44) + lander(178, 117, 1.9, booster, .78)
    dragon = path('M0 -17 L-26 -19 V19 L0 17 Z', '#28333D', '#0E161D', .6) + cells(-24, -17, 22, 34, 4, 5, 'Cell', '#5D89B4') + path('M-26 -19 L-34 -27 V-14 L-26 -9 Z M-26 19 L-34 27 V14 L-26 9 Z', '#59656D', '#22303B', .6) + path('M0 -17 L24 -11 Q29 -9 29 -5 V5 Q29 9 24 11 L0 17 Z', u('Tube'), '#3F4A51', .7) + ''.join(rect(6, y, 6, 5, '#0E161D', None, rx=1.5) for y in (-9.5, 4)) + path('M16 -10 L22 -8.500 V-3 L16 -3.600 Z M16 10 L22 8.500 V3 L16 3.600 Z', '#14202B', None) + rect(29, -5.5, 4, 11, u('Steel'), '#2B363E', .6) + path('M28 -10 Q40 -22 45 -14 Q40 -10 32 -7 Z', u('Tube'), '#3F4A51', .6)
    P['crew'] = sky() + earth(118, 11) + cells(200, 6, 11, 40, 2, 9, 'Amber', '#FFE0A8') + cells(214, 6, 11, 40, 2, 9, 'Amber', '#FFE0A8') + cells(200, 78, 11, 34, 2, 8, 'Amber', '#FFE0A8') + cells(214, 78, 11, 34, 2, 8, 'Amber', '#FFE0A8') + rect(196, 57, 44, 6, '#7E8A92', None) + rect(158, 52, 82, 19, u('Tube'), '#3F4A51', .7, 4) + rect(146, 55, 13, 13, u('Steel'), '#2B363E', .7, 1.5) + path('M176 52 v19 M198 52 v19 M220 52 v19', stroke='#8E999E', w=.8) + rect(180, 36, 14, 17, u('TubeV'), '#3F4A51', .7, 3) + mv('dock', put(98, 61.5, dragon, 0, 1.05) + mv('jet', path('M70 40 l-9 -7 l3 8 Z M70 83 l-9 7 l3 -8 Z', '#DDF0FF', None)))
    arm = lambda y: path(f'M168 {y} H84', stroke='#1B262F', w=5) + path(f'M168 {y - 1.2} H84', stroke='#7E8A92', w=.8) + path(f'M92 {y - 2.5} v5 M106 {y - 2.5} v5 M120 {y - 2.5} v5 M134 {y - 2.5} v5 M148 {y - 2.5} v5', stroke='#59656D', w=.7)
    P['starship'] = sky('Dawn') + el(40, 108, 58, 38, u('Sun'), op(.8)) + rect(0, 112, 240, 8, '#B08A86', None) + path('M0 118 H240 V150 H0 Z', '#3A3B45', None) + path('M168 134 V8 H186 V134 Z', '#4C5862', None) + tower(168, 134, 18, 126, '#A9B4BA', 13) + path('M177 8 V1', stroke='#A9B4BA', w=1) + rect(160, 130, 34, 6, '#22262E', None) + mv('grip', arm(56), '--y:-3px') + mv('down', flame(104, 113, .75, 30) + craft(world.shipalone(), 104, 114, 1.72), '--y:-52px') + mv('grip', arm(61), '--y:3px') + ''.join(mv('puff', el(0, 0, 15, 9, u('Soft')), f'--x:{s * 44}px;--y:-3px;animation-delay:-{d}s', 'translate(104 140)') for s, d in ((1, 0), (-1, .9), (1, 2.1), (-1, 3)))
    lunar = path('M0 104 Q34 88 66 99 T132 97 Q176 86 240 101 V150 H0 Z', '#8E9496', None) + path('M0 116 Q70 104 140 112 T240 110 V150 H0 Z', u('Moon'), None)
    vik = path('M-20 8 L-33 27 M20 8 L33 27 M-14 10 L-20 27 M14 10 L20 27', stroke='#C9D3DA', w=1.8) + ''.join(el(x, 27.5, 4.6, 1.4, '#AEB9BF') for x in (-33, -20, 20, 33)) + path('M-22 -8 H22 L20 9 H-20 Z', u('Gold'), '#6B4818', .7) + path('M-7 -8 V9 M7 -8 V9 M-21 0 H21', stroke='#7F5620', w=.6) + cells(-19, -25, 38, 16, 8, 3) + path('M-8 9 L-10 14 H-4 L-5 9 Z M8 9 L10 14 H4 L5 9 Z', '#3F4A51', None) + path('M24 -8 L30 -20', stroke='#C9D3DA', w=.9) + circ(31, -21, 2.4, u('Ball'), None)
    wheels = ''.join(mv('roll', circ(0, 0, 3.6, '#59656D', '#20282E', .7) + path('M-3.400 0 H3.400 M0 -3.400 V3.400', stroke='#D8DEE1', w=.6), '', f'translate({x} 10)') for x in (-11, 0, 11))
    pragyan = path('M-11 10 L-6 4 H6 L11 10 M0 10 V4', stroke='#AEB9BF', w=1.2) + rect(-11, -4, 22, 8, u('Gold'), '#6B4818', .6, 1) + cells(-10, -20, 4, 16, 1, 5) + path('M6 -4 V-12', stroke='#C9D3DA', w=.9) + rect(4, -15, 5, 3.4, '#3F4A51', None) + wheels
    P['chandrayaan'] = sky('Space', 0) + circ(196, 76, 9, u('World'), None) + path('M190 74 q4 -4 9 -1 q0 4 -5 4 Z', '#5F9560', None) + lunar + crater(222, 140, 13) + crater(28, 138, 15) + path('M112 122 L150 128 L78 126 Z', '#4E5558', None, extra=op(.4)) + put(90, 96, vik) + mv('track', path('M124 128 H176 M124 131 H176', stroke='#666D70', w=.9, extra='stroke-dasharray="1.600 1.200"')) + mv('drive', put(180, 119, pragyan))
    crewm = path('M-3 13 L-9 23 L-17 21', stroke='#1F3B5E', w=6, extra='stroke-linecap="round" stroke-linejoin="round"') + path('M3 13 L2 25 L-6 32', stroke='#2B4E78', w=6, extra='stroke-linecap="round" stroke-linejoin="round"') + path('M-6 -5 L-16 1 L-22 -7', stroke='#2B4E78', w=5, extra='stroke-linecap="round" stroke-linejoin="round"') + path('M6 -5 L15 -1 L23 -8', stroke='#35608F', w=5, extra='stroke-linecap="round" stroke-linejoin="round"') + rect(-8, -9, 16, 25, u('Blue'), None, rx=5) + path('M0 -8 V14 M-6 1 h4', stroke='#D8DEE1', w=.6) + circ(-23, -8.4, 2.4, '#E3B793', None) + circ(24, -9.4, 2.4, '#E3B793', None) + circ(-17.5, 21, 2.6, '#E9ECEC', None) + circ(-7, 32.5, 2.6, '#E9ECEC', None) + path('M-6.500 -16 Q-6.500 -24 0 -24 Q6.500 -24 6.500 -16 Q6 -9.500 0 -9 Q-6 -9.500 -6.500 -16 Z', '#E3B793', None) + path('M-7 -16 Q-8 -26 1 -26 Q8 -25 7 -16 Q5.500 -20.500 2 -21 Q-4 -20 -7 -16 Z', '#2B1D16', None) + circ(-2.4, -15.6, .8, '#2B1D16', None) + circ(2.6, -15.6, .8, '#2B1D16', None) + path('M-2 -12 q2 1.500 4.200 0', stroke='#8E4C3A', w=.8)
    P['gezeravci'] = rect(0, 0, 240, 150, u('WallIn'), None) + path('M0 0 H240 L206 26 H34 Z', '#5F7696', None) + path('M0 150 H240 L206 124 H34 Z', '#1A2538', None) + rect(34, 26, 172, 98, '#33465F', None) + path('M34 26 V124 M206 26 V124 M34 75 H206 M91 26 V124 M149 26 V124', stroke='#1F2C40', w=1) + ''.join(rect(x, 13, 26, 4, '#FFF7DC', None, extra=op(.9)) for x in (74, 107, 140)) + path('M66 26 H174 L200 124 H40 Z', u('Shaft'), None, extra=op(.35))
    P['gezeravci'] += '<clipPath id="hsw"><circle cx="70" cy="76" r="27"/></clipPath>' + circ(70, 76, 32, u('Steel'), '#1A252D', .8) + f'<g clip-path="url(#hsw)">{rect(40, 46, 60, 60, "#050B18", None)}<g transform="translate(-20 -18)">{earth(88, 3, False)}</g></g>' + circ(70, 76, 27, 'none', '#22303B', 1.4) + ''.join(circ(70 + 29.6 * math.cos(i * .785), 76 + 29.6 * math.sin(i * .785), 1, '#3F4A51', None) for i in range(8)) + rect(176, 44, 24, 17, '#0B1626', '#8E999E', .8, 1.5) + mv('radio', path('M179 55 l4 -5 l4 3 l4 -6 l5 4', stroke='#7BE3A0', w=1)) + rect(176, 68, 24, 14, '#0B1626', '#8E999E', .8, 1.5) + path('M179 72 h14 M179 75 h9 M179 78 h16', stroke='#8FC8F2', w=.9) + rect(154, 92, 46, 24, '#2A3A52', '#1A2538', .8, 2) + path('M160 98 h12 v12 h-12 Z M178 98 h16 M178 103 h11 M178 108 h16', stroke='#6F86A6', w=.9) + mv('float', put(0, 0, crewm, -10, 1.12), '--a:6deg', 'translate(136 76)') + mv('float', put(0, 0, rect(-5, -3.5, 10, 7, '#E9E4D4', '#59656D', .5, 1) + path('M-3 -1 h6 M-3 1 h4', stroke='#59656D', w=.5), 18), '--a:-14deg;animation-delay:-2s', 'translate(170 34)') + mv('float', circ(0, 0, 2.6, '#A9DCF6', '#5E8FBE', .5), 'animation-delay:-4s', 'translate(112 46)')
    orion = ''.join(put(0, 0, cells(12, -3.4, 30, 6.8, 6, 2) + path('M8 0 H12', stroke='#AEB9BF', w=1.2), a) for a in (-28, 28, 152, 208)) + rect(-8, -9, 16, 18, u('TubeV'), '#3F4A51', .7, 1.5) + path('M-8 -9 L-10 -11 L-5 -23 Q0 -26 5 -23 L10 -11 L8 -9 Z', u('Steel'), '#2B363E', .7) + path('M-5 -14 h3.500 v-4 h-2 Z M5 -14 h-3.500 v-4 h2 Z', '#14202B', None) + path('M-4 9 L-6 15 H6 L4 9 Z', '#4C5860', None)
    P['now'] = sky('Space', 0) + circ(176, 92, 66, u('Lune'), None) + ''.join(el(x, y, a, b, '#8D9395', op(.7)) for x, y, a, b in ((150, 66, 17, 11), (178, 56, 14, 8), (204, 74, 12, 14), (160, 104, 20, 13), (196, 116, 10, 7))) + ''.join(circ(x, y, r, '#9CA2A3', None) + path(f'M{f(x - r)} {y} a{r} {r} 0 0 0 {2 * r} 0', stroke='#EDEDE8', w=.7) for x, y, r in ((138, 88, 4), (182, 84, 5), (214, 100, 4), (172, 132, 6), (146, 124, 3.4), (190, 40, 3))) + path('M176 26 a66 66 0 0 1 0 132 a96 96 0 0 0 0 -132 Z', '#03060F', None, extra=op(.55)) + circ(36, 62, 9, u('World'), None) + '<path d="M30 60 q4 -5 9 -2 q1 4 -4 5 Z" fill="#5F9560"/>' + path('M36 53 a9 9 0 0 1 0 18 a13 13 0 0 0 0 -18 Z', '#03060F', None, extra=op(.6)) + mv('pass', put(100, 78, orion, 62, .95))
    return P


CALM = ('v2', 'laika', 'hard', 'salyut', 'challenger', 'columbia')  # these scenes stay quiet
QUIET = {'glow', 'tw', 'turn', 'wave', 'float'}


def main():
    P, all_ = {}, scenes()
    for k, body in all_.items():
        for c in set(re.findall(r'class="h-(\w+)"', body)):
            assert k not in CALM or c in QUIET, f'{k} should be calm, but moves with {c}'
        P['history-' + k] = f'<svg class="rk-dr" viewBox="0 0 {W0} {H0}" aria-hidden="true">{body}</svg>'
    size = publish('history', {'history-tones': tones(all_.values()), **P})
    print(f'history: {len(P)} moving scenes, {size:,} bytes')


if __name__ == '__main__':
    main()
