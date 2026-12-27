"""The lesson "Why a rocket goes up" (id push): six pictures, one for each step, each wide (1000 x 440) and upright for phones (500 x 560).

    python3 tools/drawings/lesson_push.py

Each picture is a group that shows only during its step. An animation always starts away from the resting place and ends in it,
so with reduced motion, when nothing moves, each step shows its end.
"""
import subprocess

from kit import *

P = json.loads(subprocess.run(['node', '-e', '''const P = new Function(require('fs').readFileSync(process.argv[1], 'utf8') + ';return PHYS')(), R = P.ROCKET, m0 = P.launchMass(R), q = P.flow(R.s1.T0, R.s1.isp0);
console.log(JSON.stringify({ m0, q, ve: P.ve(R.s1.isp0), T0: R.s1.T0, Tv: R.s1.Tv, W: m0 * P.G0 }));''', os.path.join(ROOT, 'tools', 'phys.js')], capture_output=True, text=True, check=True).stdout)
GAS, UP, DOWN = '#FFB454', '#7BD88F', '#7FB2FF'


def arrow(x, y0, y1, c, w=14):
    """An upright arrow from y0 to y1."""
    d = 1 if y1 > y0 else -1
    return path(f'M{f(x - w / 2)} {f(y0)} V{f(y1 - d * w * 1.3)} H{f(x - w * 1.15)} L{f(x)} {f(y1)} L{f(x + w * 1.15)} {f(y1 - d * w * 1.3)} H{f(x + w / 2)} V{f(y0)} Z', c, '#081321', 1.2)


def side_arrow(y, x0, x1, c, w=14):
    d = 1 if x1 > x0 else -1
    return path(f'M{f(x0)} {f(y - w / 2)} H{f(x1 - d * w * 1.3)} V{f(y - w * 1.15)} L{f(x1)} {f(y)} L{f(x1 - d * w * 1.3)} {f(y + w * 1.15)} V{f(y + w / 2)} H{f(x0)} Z', c, '#081321', 1.2)


def upright(cx, base, s, p, extra=''):
    """Our rocket standing: the end of the nozzles at height base, s units per metre."""
    return f'<g transform="translate({f(cx)} {f(base)}) rotate(-90)"{extra}>{Side(s, 0, 0, p).outside()}</g>'


def flame(cx, y, w, h, cls='fl'):
    return (f'<g class="{cls}" style="transform-origin:{f(cx)}px {f(y)}px">' + path(f'M{f(cx - w / 2)} {f(y)} C{f(cx - w * .75)} {f(y + h * .4)} {f(cx - w * .2)} {f(y + h * .75)} {f(cx)} {f(y + h)} C{f(cx + w * .2)} {f(y + h * .75)} {f(cx + w * .75)} {f(y + h * .4)} {f(cx + w / 2)} {f(y)} Z', '#F08A3C', None)
            + path(f'M{f(cx - w * .32)} {f(y)} C{f(cx - w * .42)} {f(y + h * .3)} {f(cx - w * .1)} {f(y + h * .5)} {f(cx)} {f(y + h * .62)} C{f(cx + w * .1)} {f(y + h * .5)} {f(cx + w * .42)} {f(y + h * .3)} {f(cx + w * .32)} {f(y)} Z', '#FFE9B0', None) + '</g>')


def engine(cx, top, k, p):
    """A large engine, cut open, nozzle down: chamber from top, throat, bell."""
    c, t, e = 46 * k, 20 * k, 92 * k
    y1, y2, y3 = top + 92 * k, top + 122 * k, top + 262 * k
    out = lambda o: (f'M{f(cx - c - o)} {f(top - o)} H{f(cx + c + o)} V{f(y1)} C{f(cx + c + o)} {f(y1 + 18 * k)} {f(cx + t + o)} {f(y2 - 12 * k)} {f(cx + t + o)} {f(y2)} C{f(cx + t + o + 14 * k)} {f(y2 + 52 * k)} {f(cx + e * .86 + o)} {f(y2 + 80 * k)} {f(cx + e + o)} {f(y3)} '
                     f'H{f(cx - e - o)} C{f(cx - e * .86 - o)} {f(y2 + 80 * k)} {f(cx - t - o - 14 * k)} {f(y2 + 52 * k)} {f(cx - t - o)} {f(y2)} C{f(cx - t - o)} {f(y2 - 12 * k)} {f(cx - c - o)} {f(y1 + 18 * k)} {f(cx - c - o)} {f(y1)} Z')
    return path(out(9 * k), '#8D9AA2', w=1.6) + path(out(0), f'url(#{p}gas)', w=1.2), (y1, y2, y3)


def gas(cx, top, k, n, y3):
    """Dots of gas that rush from the chamber down and out."""
    o, v = '', 17
    for i in range(n):
        v = v * 16807 % 2147483647
        u = (v % 1000 / 1000 - .5) * 2
        o += (f'<circle class="gs" cx="{f(cx + u * 15 * k)}" cy="{f(top + 30 * k)}" r="{f(3.4 * k)}" fill="#FFF3CF" style="--m:{f(92 * k)}px;--x:{f(u * 78 * k)}px;--y:{f(y3 - top + 70 * k)}px;animation-delay:{-i * 1.4 / n:.2f}s;'
              f'transform:translate({f(u * 74 * k * max(0, i / n - .4) * 1.6)}px,{f((y3 - top + 50 * k) * i / n)}px)"/>')
    return o


def bg(p, c0, c1, w=1000, h=440):
    return '<defs>' + shade(p + 'bg', [(0, c0), (1, c1)]) + shade(p + 'gas', [(0, '#F2793A'), (.4, '#FFC56B'), (1, '#8A4A2E')]) + '</defs>' + rect(0, 0, w, h, f'url(#{p}bg)', None)


def lab(x, y, s, c=PAPER, a='middle', size=19, cls=''):
    return text(x, y, s, size, c, a, 600, f'class="lb{" " + cls if cls else ""}"')


def skater():
    cart = rect(-74, -30, 148, 13, '#B8713A', rx=4) + circ(-48, -10, 10, INK) + circ(48, -10, 10, INK) + circ(-48, -10, 3.5, STEEL, None) + circ(48, -10, 3.5, STEEL, None)
    return cart + (path('M-14 -31 L-4 -82 L10 -82 L22 -31', stroke='#22384A', w=13, extra='stroke-linecap="round" stroke-linejoin="round"') + path('M2 -84 L-4 -142', stroke=ORANGE, w=27, extra='stroke-linecap="round"')
                   + path('M-6 -138 L-44 -126 L-72 -140', stroke='#C96A20', w=10, extra='stroke-linecap="round" stroke-linejoin="round"') + circ(-7, -171, 15, '#EBC6A0') + path('M-23 -174 Q-20 -192 -4 -190 Q10 -188 9 -170 Q2 -180 -23 -174 Z', '#4B3429', None))


BALL = circ(0, 0, 21, "#22384A") + path("M-9 -11 Q-3 -16 4 -15", stroke="#8FA6B5", w=3)
CAR = path('M-58 0 V-20 Q-56 -28 -44 -30 L-26 -50 Q-22 -54 -14 -54 H16 Q24 -54 30 -48 L46 -30 Q60 -28 61 -16 V0 Z', ORANGE) + path('M-34 -31 L-20 -46 H-2 V-31 Z M4 -31 V-46 H16 L30 -31 Z', '#CFE6F0', w=1) + circ(-34, 1, 11, '#16202A') + circ(36, 1, 11, '#16202A') + circ(-34, 1, 4, STEEL, None) + circ(36, 1, 4, STEEL, None)


def step1():
    b = bg('p1', '#7FB0D0', '#E3EEF0')
    b += path('M0 250 L110 190 L210 238 L330 168 L470 244 L600 196 L740 246 L860 186 L1000 240 V300 H0 Z', '#A9C2CC', None) + path('M0 262 Q250 236 520 262 T1000 256 V320 H0 Z', '#DDE8E6', None)
    b += rect(0, 300, 1000, 140, '#CFE2EA', None) + path('M0 300 H1000', stroke='#FFFFFF', w=3) + path('M60 352 H260 M420 396 H700 M760 340 H930', stroke='#EAF5F8', w=4, extra='stroke-linecap="round"')
    b += f'<g transform="translate(560 330)"><g class="p1c" style="transform:translate(150px,0)">{skater()}</g></g>'
    b += f'<g transform="translate(470 186)"><g class="p1b" style="transform:translate(-270px,34px)">{BALL}</g></g>'
    b += '<g class="p1l">' + side_arrow(268, 330, 180, RUST) + lab(255, 300, 'The ball goes left', INK) + side_arrow(384, 640, 790, '#2E7D46') + lab(715, 418, 'You go right', INK) + '</g>'
    return b


def step2():
    b = bg('p2', '#0B1730', '#22344F') + stars(40, 1000, 440, 9)
    e, (y1, y2, y3) = engine(500, 60, 1.12, 'p2')
    b += e + gas(500, 60, 1.12, 22, y3)
    b += path('M452 74 v-12 M476 74 v-14 M500 74 v-15 M524 74 v-14 M548 74 v-12', stroke=UP, w=5, extra='class="pl"')
    b += arrow(690, 210, 72, UP, 22) + lab(716, 134, 'The gas pushes', UP, 'start') + lab(716, 159, 'the engine up', UP, 'start')
    b += arrow(310, 220, 358, GAS, 22) + lab(284, 286, 'The engine pushes', GAS, 'end') + lab(284, 311, 'the gas down', GAS, 'end')
    b += lab(716, 312, 'Equally strong', PAPER, 'start') + path('M650 306 H704', stroke=PAPER, w=2, extra='stroke-dasharray="5 5"')
    return b


def step3():
    b = '<defs>' + shade('p3a', [(0, '#3F7FB0'), (1, '#BFDCE8')]) + shade('p3gas', [(0, '#F2793A'), (.4, '#FFC56B'), (1, '#8A4A2E')]) + '</defs>'
    b += rect(0, 0, 500, 440, 'url(#p3a)', None) + rect(500, 0, 500, 440, '#060D1C', None) + f'<g transform="translate(500 0)">{stars(60, 500, 440, 21)}</g>' + path('M500 0 V440', stroke=PAPER, w=3)
    for cx, spread in ((160, 62), (660, 150)):
        e, (y1, y2, y3) = engine(cx, 66, .74, 'p3')
        plume = path(f'M{cx - 66} {f(y3)} C{cx - 66 - spread * .5} {f(y3 + 40)} {cx - spread} {f(y3 + 90)} {cx - spread * .9} 440 H{f(cx + spread * .9)} C{cx + spread} {f(y3 + 90)} {cx + 66 + spread * .5} {f(y3 + 40)} {cx + 66} {f(y3)} Z', '#F6A95A' if spread < 100 else '#FFC98E', None, extra=f'opacity="{.85 if spread < 100 else .55}"')
        b += plume + e + gas(cx, 66, .74, 14, y3)
    for y in (300, 336, 372, 408):  # the air that presses back
        b += side_arrow(y, 36, 82, '#EAF5F8', 7) + side_arrow(y, 284, 238, '#EAF5F8', 7)
    b += lab(400, 50, 'At the launch pad', INK, 'middle', 20) + lab(890, 50, 'In space', PAPER, 'middle', 20)
    for x, T, c, tc in ((400, P['T0'], '#2E7D46', INK), (890, P['Tv'], UP, PAPER)):
        h = T / 1e6 * 25
        b += rect(x - 28, 330 - h, 56, h, c, INK, 1.5, 3) + lab(x, 318 - h, f'{T / 1e3:,.0f} kN', tc, size=21) + path(f'M{x - 60} 330 H{x + 60}', stroke=tc, w=2)
    b += lab(400, 362, 'Air presses back', INK) + lab(890, 362, 'No air', PAPER)
    return b


def jet(p):
    """The engines lying down, gas streaming to the right: from x 460 to 960, y 96 to 284."""
    b = f'<g transform="translate(662 190) scale(-1 1)">{defs(p)}{Side(34, 0, 0, p).tube(1.4, 6, f"url(#{p}nv)")}' + ''.join(Side(34, 0, 0, p).bell(0, 1.5, .22, .56, f'url(#{p}bz)', y) for y in (-1.45, 1.45, -.72, .72, 0)) + '</g>'
    b += path('M664 128 L960 96 V284 L664 252 Z', '#F08A3C', None, extra='opacity=".55"') + path('M664 150 L960 150 V230 L664 230 Z', '#FFE3A3', None, extra='opacity=".7"')
    b += '<g stroke="#FFF7DF" stroke-width="5" stroke-linecap="round">' + ''.join(f'<path class="st" d="M{670 + i * 41 % 210} {112 + i * 23 % 160} h46" style="animation-delay:{-(i * .13 % .7):.2f}s"/>' for i in range(14)) + '</g>'
    return b


def step4():
    b = bg('p4', '#0B1730', '#22344F') + stars(40, 1000, 440, 33)
    b += f'<g class="cr" transform="translate(120 190)">{CAR}</g><g class="cr" transform="translate(262 190)">{CAR}</g>'
    b += lab(191, 104, 'Every second:', PAPER, size=20) + lab(191, 246, f'{P["q"] / 1e3:.1f} t of gas', GAS, size=26) + lab(191, 276, 'almost two cars', PAPER)
    b += jet('p4x')
    b += lab(810, 330, f'{P["ve"] / 1e3:.1f} km every second', GAS, size=26) + lab(810, 360, 'sea level to the top of Everest in 3 seconds', PAPER, size=16)
    b += side_arrow(330, 560, 330, UP, 26) + lab(445, 374, 'Thrust', UP, size=24)
    return b


def step5():
    b = '<defs>' + shade('p5bg', [(0, '#0B1730'), (.6, '#2B3B63'), (.85, '#B4715E'), (1, '#EDB37A')]) + '</defs>' + defs('p5') + rect(0, 0, 1000, 440, 'url(#p5bg)', None) + stars(50, 1000, 260, 41)
    b += path('M0 404 Q240 384 500 402 T1000 396 V440 H0 Z', '#1F2A36', None)
    b += '<g class="p5r">' + flame(300, 330, 26, 84) + upright(300, 334, 5, 'p5') + '</g>'
    b += '<g opacity=".85">' + ''.join(circ(300 + dx, 404 + dy, r, '#E9D9CC', None) for dx, dy, r in ((-90, 12, 26), (-52, 4, 30), (-10, 14, 30), (34, 6, 32), (78, 12, 26), (116, 20, 18), (-128, 20, 18))) + '</g>'
    k = 34
    T, Wt = P['T0'] / 1e6, P['W'] / 1e6
    y = 326
    b += path(f'M470 {y} H900', stroke=PAPER, w=2)
    b += rect(520, y - T * k, 76, T * k, UP, INK, 1.5, 3) + lab(558, y - T * k - 12, f'{T:.1f} MN', UP, size=21) + lab(558, y + 28, 'Thrust', PAPER)
    b += rect(652, y - Wt * k, 76, Wt * k, DOWN, INK, 1.5, 3) + lab(690, y - Wt * k - 12, f'{Wt:.1f} MN', DOWN, size=21) + lab(690, y + 28, 'Weight', PAPER)
    b += path(f'M596 {f(y - Wt * k)} H784', stroke=PAPER, w=1.5, extra='stroke-dasharray="5 5"')
    b += f'<g class="pl">{rect(784, y - T * k, 76, (T - Wt) * k, ORANGE, INK, 1.5, 3)}</g>' + lab(822, y - T * k - 12, f'{T - Wt:.1f} MN', '#FFC08A', size=21) + lab(822, y - Wt * k + 26, 'Left over:', PAPER) + lab(822, y - Wt * k + 49, 'gains speed', PAPER)
    return b


def burn(i, cx, y, s, t, T):
    """Our rocket after t seconds with thrust T, its propellant shown; returns the drawing, the mass and thrust against weight."""
    m = P['m0'] - P['q'] * t
    left = 1 - t * P['q'] / 4e5
    S = Side(s, 0, 0, f'p6{i}')
    o = defs(f'p6{i}') + S.outside()
    lo, hi = 4.5, 31.2
    o += path(f'M{f(lo * s)} {f(-1.75 * s)} H{f(hi * s)} V{f(1.75 * s)} H{f(lo * s)} Z', '#0E1D2C', w=1)
    o += f'<rect x="{f(lo * s)}" y="{f(-1.75 * s)}" width="{f(max(.02, left) * (hi - lo) * s)}" height="{f(3.5 * s)}" fill="{FUEL}"/>'
    return flame(cx, y - 4, 4.4 * s, 12.6 * s) + f'<g transform="translate({cx} {y}) rotate(-90)">{o}</g>', m, T / (m * 9.80665)


ROWS = [('At launch', 0, P['T0']), ('After 1 minute', 60, P['Tv'] - (P['Tv'] - P['T0']) * .26), ('Almost empty', 145, P['Tv'])]   # after a minute, about 10 km up, a quarter of the air pressure is left


def step6():
    b = bg('p6', '#060D1C', '#1C3354') + stars(70, 1000, 440, 51)
    for i, (name, t, T) in enumerate(ROWS):
        cx = 110 + i * 330
        o, m, g = burn(i, cx, 350, 5.4, t, T)
        b += o
        b += lab(cx + 52, 96, name, PAPER, 'start', 18) + lab(cx + 52, 138, f'{m / 1e3:,.0f} t', GAS, 'start', 30)
        b += lab(cx + 52, 196, 'Thrust:', PAPER, 'start', 16) + lab(cx + 52, 226, f'{g:.1f} × weight', UP, 'start', 24)
        b += rect(cx + 52, 244, g * 26, 14, UP, None, rx=3)
    return b


# ---------------- the same six pictures upright, for a phone: 500 x 560
def tall1():
    b = bg('t1', '#7FB0D0', '#E3EEF0', 500, 560)
    b += path('M0 330 L70 270 L140 322 L230 250 L320 326 L410 272 L500 320 V400 H0 Z', '#A9C2CC', None) + path('M0 344 Q130 320 270 346 T500 340 V400 H0 Z', '#DDE8E6', None)
    b += rect(0, 390, 500, 170, '#CFE2EA', None) + path('M0 390 H500', stroke='#FFFFFF', w=3) + path('M40 520 H170 M290 536 H440', stroke='#EAF5F8', w=4, extra='stroke-linecap="round"')
    b += f'<g transform="translate(250 418)"><g class="p1c" style="transform:translate(126px,0)">{skater()}</g></g>'
    b += f'<g transform="translate(160 274)"><g class="p1b" style="transform:translate(-70px,20px)">{BALL}</g></g>'
    return b + '<g class="p1l">' + side_arrow(350, 170, 40, RUST) + lab(20, 384, 'The ball goes left', INK, 'start') + side_arrow(466, 310, 440, '#2E7D46') + lab(376, 500, 'You go right', INK) + '</g>'


def tall2():
    b = bg('t2', '#0B1730', '#22344F', 500, 560) + stars(30, 500, 560, 9)
    e, (y1, y2, y3) = engine(250, 120, .98, 't2')
    b += e + gas(250, 120, .98, 22, y3) + path('M210 132 v-11 M230 132 v-13 M250 132 v-14 M270 132 v-13 M290 132 v-11', stroke=UP, w=5, extra='class="pl"')
    b += arrow(420, 260, 116, UP, 22) + lab(486, 60, 'The gas pushes', UP, 'end') + lab(486, 85, 'the engine up', UP, 'end')
    b += arrow(80, 250, 394, GAS, 22) + lab(14, 434, 'The engine pushes', GAS, 'start') + lab(14, 459, 'the gas down', GAS, 'start')
    return b + lab(486, 520, 'Equally strong', PAPER, 'end')


def tall3():
    b = '<defs>' + shade('t3a', [(0, '#3F7FB0'), (1, '#BFDCE8')]) + shade('t3gas', [(0, '#F2793A'), (.4, '#FFC56B'), (1, '#8A4A2E')]) + '</defs>'
    b += rect(0, 0, 250, 560, 'url(#t3a)', None) + rect(250, 0, 250, 560, '#060D1C', None) + f'<g transform="translate(250 0)">{stars(40, 250, 560, 21)}</g>' + path('M250 0 V560', stroke=PAPER, w=3)
    for cx, sp in ((125, 40), (375, 88)):
        e, (y1, y2, y3) = engine(cx, 66, .5, 't3')
        near = sp < 60
        b += path(f'M{cx - 45} {f(y3)} C{cx - 45 - sp * .5} {f(y3 + 24)} {cx - sp} {f(y3 + 54)} {cx - sp * .8} 290 H{f(cx + sp * .8)} C{cx + sp} {f(y3 + 54)} {cx + 45 + sp * .5} {f(y3 + 24)} {cx + 45} {f(y3)} Z', '#F6A95A' if near else '#FFC98E', None, extra=f'opacity="{.85 if near else .55}"') + e + gas(cx, 66, .5, 12, y3)
    for y in (216, 242, 268):
        b += side_arrow(y, 18, 62, '#EAF5F8', 7) + side_arrow(y, 232, 188, '#EAF5F8', 7)
    b += lab(125, 36, 'At the launch pad', INK, 'middle', 20) + lab(375, 36, 'In space', PAPER, 'middle', 20)
    for x, T, c, tc in ((125, P['T0'], '#2E7D46', INK), (375, P['Tv'], UP, PAPER)):
        h = T / 1e6 * 19
        b += rect(x - 30, 500 - h, 60, h, c, INK, 1.5, 3) + lab(x, 490 - h, f'{T / 1e3:,.0f} kN', tc, size=21) + path(f'M{x - 60} 500 H{x + 60}', stroke=tc, w=2)
    return b + lab(125, 532, 'Air presses back', INK) + lab(375, 532, 'No air', PAPER)


def tall4():
    b = bg('t4', '#0B1730', '#22344F', 500, 560) + stars(30, 500, 560, 33)
    b += f'<g transform="translate(-470 -60)">{jet("t4x")}</g>'
    b += lab(490, 262, f'{P["ve"] / 1e3:.1f} km every second', GAS, 'end', 26) + lab(490, 290, 'sea level to the top of Everest in 3 seconds', PAPER, 'end', 17)
    b += side_arrow(334, 250, 60, UP, 24) + lab(268, 342, 'Thrust', UP, 'start', 24)
    b += lab(18, 410, 'Every second:', PAPER, 'start', 20) + f'<g transform="translate(80 496)">{CAR}</g><g transform="translate(216 496)">{CAR}</g>'
    return b + lab(300, 462, f'{P["q"] / 1e3:.1f} t of gas', GAS, 'start', 26) + lab(300, 490, 'almost two cars', PAPER, 'start', 18)


def tall5():
    b = '<defs>' + shade('t5bg', [(0, '#0B1730'), (.6, '#2B3B63'), (.85, '#B4715E'), (1, '#EDB37A')]) + '</defs>' + defs('t5') + rect(0, 0, 500, 560, 'url(#t5bg)', None) + stars(34, 500, 330, 41)
    b += path('M0 520 Q120 504 250 518 T500 512 V560 H0 Z', '#1F2A36', None)
    b += '<g class="p5r">' + flame(86, 436, 27, 92) + upright(86, 440, 5.6, 't5') + '</g>'
    b += '<g opacity=".85">' + ''.join(circ(86 + dx, 522 + dy, r, '#E9D9CC', None) for dx, dy, r in ((-66, 14, 24), (-34, 4, 28), (4, 14, 28), (42, 6, 28), (78, 16, 22))) + '</g>'
    k, T, Wt, y = 40, P['T0'] / 1e6, P['W'] / 1e6, 440
    b += path(f'M170 {y} H490', stroke=PAPER, w=2)
    b += rect(182, y - T * k, 68, T * k, UP, INK, 1.5, 3) + lab(216, y - T * k - 12, f'{T:.1f} MN', UP, size=21) + lab(216, y + 28, 'Thrust', PAPER)
    b += rect(290, y - Wt * k, 68, Wt * k, DOWN, INK, 1.5, 3) + lab(324, y - Wt * k - 12, f'{Wt:.1f} MN', DOWN, size=21) + lab(324, y + 28, 'Weight', PAPER)
    b += path(f'M250 {f(y - Wt * k)} H398', stroke=PAPER, w=1.5, extra='stroke-dasharray="5 5"')
    b += f'<g class="pl">{rect(398, y - T * k, 68, (T - Wt) * k, ORANGE, INK, 1.5, 3)}</g>' + lab(432, y - T * k - 12, f'{T - Wt:.1f} MN', '#FFC08A', size=21)
    return b + lab(432, y - Wt * k + 26, 'Left over:', PAPER, size=18) + lab(432, y - Wt * k + 49, 'gains speed', PAPER, size=18)


def tall6():
    b = bg('t6', '#060D1C', '#1C3354', 500, 560) + stars(50, 500, 560, 51)
    for i, (name, t, T) in enumerate(ROWS):
        cx = 83 + i * 167
        o, m, g = burn(f't{i}', cx, 306, 4.8, t, T)
        b += o + lab(cx, 402, name, PAPER, 'middle', 17) + lab(cx, 440, f'{m / 1e3:,.0f} t', GAS, 'middle', 29) + lab(cx, 480, 'Thrust:', PAPER, 'middle', 16) + lab(cx, 506, f'{g:.1f} × weight', UP, 'middle', 20) + rect(cx - g * 12, 522, g * 24, 13, UP, None, rx=3)
    return b


CSS = ('.an-push .sc{display:none}' + ''.join(f'.an-push.c{i} .s{i}{{display:inline}}' for i in range(1, 7))
       + '@keyframes ps-cart{0%,18%{transform:translate(0,0)}}@keyframes ps-ball{0%,18%{transform:translate(0,0)}}.an-push.c1 .p1c{animation:ps-cart 3.4s cubic-bezier(.2,.6,.5,1) both}.an-push.c1 .p1b{animation:ps-ball 1.8s .3s cubic-bezier(.3,.3,.7,1) both}.an-push.c1 .p1l{animation:rk-in .8s 1.6s both}'
       '@keyframes ps-gas{0%{transform:translate(0,0);opacity:0}12%{opacity:1}45%{transform:translate(0,var(--m))}100%{transform:translate(var(--x),var(--y));opacity:.25}}.an-push .gs{animation:ps-gas 1.4s linear infinite}'
       '@keyframes ps-pl{50%{opacity:.45}}.an-push .pl{animation:ps-pl 1.2s ease-in-out infinite}@keyframes ps-fl{50%{transform:scale(.93,.86)}}.an-push .fl{animation:ps-fl .22s ease-in-out infinite}'
       '@keyframes ps-st{0%{transform:translateX(-30px);opacity:0}30%{opacity:1}100%{transform:translateX(150px);opacity:0}}.an-push .st{animation:ps-st .7s linear infinite}'
       '@keyframes ps-up{0%{transform:translateY(24px)}}.an-push.c5 .p5r{animation:ps-up 5s ease-in both}')

if __name__ == '__main__':
    body = ''.join(f'<g class="sc s{i}">{fn()}</g>' for i, fn in enumerate((step1, step2, step3, step4, step5, step6), 1))
    small = ''.join(f'<g class="sc s{i}">{fn()}</g>' for i, fn in enumerate((tall1, tall2, tall3, tall4, tall5, tall6), 1))
    wrap = lambda w, h, x: f'<svg class="{{{{an.cls}}}}" viewBox="0 0 {w} {h}" role="img" aria-label="{{{{an.alt}}}}"><style>{CSS}</style>{x}</svg>'
    size = publish('push', {'push': wrap(1000, 440, body), 'push-m': wrap(500, 560, small)})
    print(f'push: drawings {size:,} bytes', {k: round(v, 1) for k, v in P.items()})
