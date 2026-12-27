"""The lesson "Why the nozzle has that shape" (id nozzle)."""
from lessonkit import *

KM = lambda v: f'{v / 1e3:.1f} km/s'


def ball(cx, cy, r, hole, p):
    o = circ(cx, cy, r, f'url(#{p}gas)', STEEL, 9)
    if hole:
        o += rect(cx - 22, cy + r - 12, 44, 24, '#FFC56B', None) + flame(cx, cy + r - 4, 46, r * .75)
    for dx, dy in ((0, -1), (1, 0), (-1, 0), (.7, -.7), (-.7, -.7), (.7, .7), (-.7, .7)) + (() if hole else ((0, 1),)):
        x0, y0, x1, y1 = cx + dx * r * .3, cy + dy * r * .3, cx + dx * r * .78, cy + dy * r * .78
        o += path(f'M{f(x0)} {f(y0)} L{f(x1)} {f(y1)}', stroke=INK, w=5) + circ(x1, y1, 6, INK, None)
    return o


def step1():
    b = bg('n1', NIGHT, NIGHT2) + stars(40, 1000, 440, 5) + ball(270, 190, 108, False, 'n1') + ball(730, 190, 108, True, 'n1')
    b += arrow(880, 250, 130, UP, 20)
    return b + lab(270, 352, 'Closed: it presses on all sides', PAPER) + lab(270, 380, 'and goes nowhere', PAPER) + lab(730, 402, 'Open below: it is pushed up', PAPER)


def tall1():
    b = bg('m1', NIGHT, NIGHT2, 500, 560) + stars(30, 500, 560, 5) + ball(130, 210, 88, False, 'm1') + ball(370, 210, 88, True, 'm1') + arrow(370, 100, 30, UP, 18)
    return b + lab(250, 440, 'Closed: it presses on all sides', PAPER) + lab(250, 466, 'and goes nowhere', PAPER) + lab(250, 520, 'Open below: it is pushed up', UP)


def flow(p, wide, dim=None):
    """The engine cut open; lying with the end to the right (wide) or standing. Returns it and the three places: middle, throat, end."""
    k = 1.25
    e, (y1, y2, y3) = engine(0, 0, k, p)
    inner = e + gas(0, 0, k, 24, y3)
    if dim == 'bell':
        inner += rect(-125, y2 + 6, 250, y3 - y2 + 10, NIGHT, None, extra='opacity=".6"')
    if dim == 'top':
        inner += rect(-75, -14, 150, y2 + 8, NIGHT, None, extra='opacity=".6"')
    if wide:
        return f'<g transform="translate(330 170) rotate(-90)">{inner}</g>', [330 + 60, 330 + y2, 330 + y3]
    return f'<g transform="translate(140 70)">{inner}</g>', [70 + 60, 70 + y2, 70 + y3]


def step2():
    b = bg('n2', NIGHT, NIGHT2) + stars(40, 1000, 440, 15)
    g, (a, t, z) = flow('n2', True, 'bell')
    b += g + path(f'M{f(t)} 60 V126 M{f(t)} 214 V300', stroke=UP, w=2.5, extra='stroke-dasharray="6 5"')
    return b + lab(t, 46, 'Throat', UP, size=21) + lab(t, 332, KM(N['throat']['v']), UP, size=28) + lab(t, 362, 'the speed of sound in this gas', PAPER) + lab(300, 162, 'Narrower:', PAPER, 'end') + lab(300, 188, 'faster', PAPER, 'end')


def tall2():
    b = bg('m2', NIGHT, NIGHT2, 500, 560) + stars(30, 500, 560, 15)
    g, (a, t, z) = flow('m2', False, 'bell')
    b += g + path(f'M180 {f(t)} H262', stroke=UP, w=2.5, extra='stroke-dasharray="6 5"')
    return b + lab(272, t - 8, 'Throat', UP, 'start', 21) + lab(272, t + 26, KM(N['throat']['v']), UP, 'start', 28) + lab(486, t + 60, 'the speed of sound in this gas', PAPER, 'end', 17) + lab(272, a - 12, 'Narrower:', PAPER, 'start') + lab(272, a + 14, 'faster', PAPER, 'start')


def step3():
    b = bg('n3', NIGHT, NIGHT2) + stars(40, 1000, 440, 25)
    g, (a, t, z) = flow('n3', True, 'top')
    b += g + lab(t, 322, KM(N['throat']['v']), UP, size=24) + lab(z + 96, 164, KM(N['end']['v']), GAS, 'start', 32) + lab(z + 96, 194, 'at the end', PAPER, 'start')
    b += path(f'M{f(t)} 214 V300', stroke=UP, w=2.5, extra='stroke-dasharray="6 5"')
    return b + side_arrow(362, t, z, GAS, 14) + lab((t + z) / 2, 404, 'Wider: faster still', PAPER)


def tall3():
    b = bg('m3', NIGHT, NIGHT2, 500, 560) + stars(30, 500, 560, 25)
    g, (a, t, z) = flow('m3', False, 'top')
    b += g + path(f'M180 {f(t)} H262', stroke=UP, w=2.5, extra='stroke-dasharray="6 5"') + lab(272, t + 8, KM(N['throat']['v']), UP, 'start', 24)
    b += arrow(300, t + 40, z - 20, GAS, 14) + lab(326, (t + z) / 2 + 14, 'Wider:', PAPER, 'start') + lab(326, (t + z) / 2 + 40, 'faster still', PAPER, 'start')
    return b + lab(272, z + 44, KM(N['end']['v']), GAS, 'start', 32) + lab(272, z + 74, 'at the end', PAPER, 'start')


ROW = lambda: [('Chamber', f'{round(N["Tc"], -2):,.0f} °C', f'{N["pc"]:.0f} bar', None), ('Throat', f'{round(N["throat"]["T"], -2):,.0f} °C', f'{N["throat"]["p"]:.0f} bar', KM(N['throat']['v'])), ('End', f'{round(N["end"]["T"], -2):,.0f} °C', f'{N["end"]["p"]:.1f} bar', KM(N['end']['v']))]


def step4():
    b = bg('n4', NIGHT, NIGHT2) + stars(40, 1000, 440, 35)
    g, at = flow('n4', True)
    b += f'<g transform="translate(0 -14)">{g}</g>'
    xs = [at[0] - 50, at[1] + 16, at[2] + 30]
    for x, y, s, c in ((250, 336, 'Temperature', RUST), (250, 372, 'Pressure', DOWN), (250, 410, 'Speed', GAS)):
        b += lab(x, y, s, '#FF9A6B' if c == RUST else c, 'end')
    for x, (n, T, p, v) in zip(xs, ROW()):
        b += lab(x, 306, n, PAPER, size=17) + lab(x, 336, T, '#FF9A6B', size=21) + lab(x, 372, p, DOWN, size=21) + (lab(x, 410, v, GAS, size=21) if v else '')
    return b


def tall4():
    b = bg('m4', NIGHT, NIGHT2, 500, 560) + stars(30, 500, 560, 35)
    g, at = flow('m4', False)
    b += g
    for y, (n, T, p, v) in zip((at[0] - 34, at[1] + 8, at[2] - 40), ROW()):
        b += lab(296, y, n, PAPER, 'start', 18) + lab(296, y + 28, T, '#FF9A6B', 'start', 21) + lab(296, y + 54, p, DOWN, 'start', 21) + (lab(296, y + 80, v, GAS, 'start', 21) if v else '')
    return b + lab(104, 520, 'Temperature', '#FF9A6B') + lab(250, 520, 'Pressure', DOWN) + lab(404, 520, 'Speed', GAS)


def three(cx, top, k, i, p, bottom):
    """The same nozzle at the pad, higher up and in space: the gas is pressed together, just right, and spreads."""
    e, (y1, y2, y3) = engine(cx, top, k, p)
    a, h = 92 * k, bottom - y3
    w = (a * .62, a, a * 2.1)[i]
    d = f'M{f(cx - a)} {f(y3)} C{f(cx - (a + w) / 2)} {f(y3 + h * .2)} {f(cx - w)} {f(y3 + h * .4)} {f(cx - w)} {f(bottom)} H{f(cx + w)} C{f(cx + w)} {f(y3 + h * .4)} {f(cx + (a + w) / 2)} {f(y3 + h * .2)} {f(cx + a)} {f(y3)} Z'
    o = path(d, ('#F08A3C', '#FFB060', '#FFC98E')[i], None, extra=f'opacity="{(.95, .85, .45)[i]}"') + e + gas(cx, top, k, 10, y3)
    if i == 0:
        o += ''.join(side_arrow(y3 + h * u, cx - a * 1.75, cx - a * 1.05, '#EAF5F8', 6) + side_arrow(y3 + h * u, cx + a * 1.75, cx + a * 1.05, '#EAF5F8', 6) for u in (.25, .5, .75))
    return o


SKY = (('#7FB0D0', '#CFE4EC'), ('#16305A', '#3F6EA0'), ('#050B18', '#0B1730'))
T5 = (('At the launch pad', 'The air presses the gas in'), ('A little higher up', 'The gas flows straight out'), ('In space', 'It spreads: some push is lost'))


def step5():
    b = ''
    for i in range(3):
        x = i * 1000 / 3
        b += '<defs>' + shade(f'n5b{i}', [(0, SKY[i][0]), (1, SKY[i][1])]) + shade(f'n5{i}gas', [(0, '#F2793A'), (.4, '#FFC56B'), (1, '#8A4A2E')]) + '</defs>' + rect(x, 0, 334, 440, f'url(#n5b{i})', None)
        b += three(x + 167, 60, .62, i, f'n5{i}', 392) + rect(x, 388, 334, 52, SKY[i][1], None)
        b += lab(x + 167, 34, T5[i][0], INK if i == 0 else PAPER, size=20) + lab(x + 167, 420, T5[i][1], INK if i == 0 else PAPER, size=17)
    return b + path('M333.3 0 V440 M666.6 0 V440', stroke=PAPER, w=2)


def tall5():
    b = ''
    for i in range(3):
        y = i * 560 / 3
        b += '<defs>' + shade(f'm5b{i}', [(0, SKY[i][0]), (1, SKY[i][1])]) + shade(f'm5{i}gas', [(0, '#F2793A'), (.4, '#FFC56B'), (1, '#8A4A2E')]) + '</defs>' + rect(0, y, 500, 187, f'url(#m5b{i})', None)
        b += f'<g transform="translate(26 {f(y + 93)}) rotate(-90)">{three(0, 6, .36, i, f"m5{i}", 206)}</g>'
        c = INK if i == 0 else PAPER
        b += lab(486, y + 72, T5[i][0], c, 'end', 20) + lab(486, y + 112, T5[i][1], c, 'end', 17)
    return b + path('M0 186.6 H500 M0 373.3 H500', stroke=PAPER, w=2)


def size(cx, base, m, d, p):
    """A nozzle d metres wide, m units per metre."""
    k = d * m / 184
    e, (y1, y2, y3) = engine(0, 0, k, p)
    return f'<g transform="translate({f(cx)} {f(base - y3)})">{e}</g>' + path(f'M{f(cx - d * m / 2)} {f(base + 14)} H{f(cx + d * m / 2)}', stroke=PAPER, w=2.5)


def step6():
    b = bg('n6', NIGHT, NIGHT2) + stars(40, 1000, 440, 45)
    b += person(110, 330, 176) + size(290, 330, 98, N['d1'], 'n6') + size(590, 330, 98, N['d2'], 'n6')
    b += lab(290, 372, f'{N["d1"]:.1f} m wide', PAPER) + lab(590, 372, f'{N["d2"]:.1f} m wide', PAPER) + lab(290, 400, 'First stage', PAPER, size=17) + lab(590, 400, 'Second stage', PAPER, size=17)
    b += lab(860, 130, 'Speed of the gas in space:', PAPER, size=17) + lab(860, 178, KM(N['v1']), DOWN, size=27) + lab(860, 228, KM(N['v2']), GAS, size=27)
    return b + lab(860, 286, f'+{(N["v2"] / N["v1"] - 1) * 100:.0f}% push', UP, size=26) + lab(860, 314, 'from each kilogram', PAPER, size=17)


def tall6():
    b = bg('m6', NIGHT, NIGHT2, 500, 560) + stars(30, 500, 560, 45)
    b += person(50, 330, 153) + size(170, 330, 85, N['d1'], 'm6') + size(370, 330, 85, N['d2'], 'm6')
    b += lab(170, 370, f'{N["d1"]:.1f} m wide', PAPER, size=17) + lab(370, 370, f'{N["d2"]:.1f} m wide', PAPER, size=17) + lab(170, 394, 'First stage', PAPER, size=16) + lab(370, 394, 'Second stage', PAPER, size=16)
    b += lab(170, 434, KM(N['v1']), DOWN, size=26) + lab(370, 434, KM(N['v2']), GAS, size=26) + lab(270, 466, 'Speed of the gas in space', PAPER, size=16)
    return b + lab(270, 508, f'+{(N["v2"] / N["v1"] - 1) * 100:.0f}% push', UP, size=25) + lab(270, 534, 'from each kilogram', PAPER, size=17)


if __name__ == '__main__':
    publish_lesson('nozzle', (step1, step2, step3, step4, step5, step6), (tall1, tall2, tall3, tall4, tall5, tall6))
