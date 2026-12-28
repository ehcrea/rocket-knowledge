"""The lesson "Choosing a fuel" (id fuels)."""
from lessonkit import *

F = json.loads(subprocess.run(['node', '-e', '''const P = new Function(require('fs').readFileSync(process.argv[1], 'utf8') + ';return PHYS')(), A = Math.PI * P.ROCKET.d ** 2 / 4;
console.log(JSON.stringify(Object.entries(P.FUELS).map(([k, x]) => ({ k, v: P.ve(P.ROCKET.s2.ispv * x.isp) / 1e3, L: 1e5 / x.rho / A }))));''', os.path.join(ROOT, 'tools', 'phys.js')], capture_output=True, text=True, check=True).stdout)
NAME, COL = {'kerosene': 'Kerosene', 'methane': 'Methane', 'hydrogen': 'Hydrogen'}, {'kerosene': '#E3A95B', 'methane': '#C9A7E8', 'hydrogen': '#A9D3E6'}
OX = '#8FC2DA'


def sky(p, w, h, seed):
    return bg(p, NIGHT, NIGHT2, w, h) + stars(36, w, h, seed)


def tanks(cx, top, k, p):
    """Fuel and oxygen in two tanks above one engine."""
    e, (a, b, c) = engine(cx, top + 150 * k, .55 * k, p)
    o = pipe(f'M{f(cx - 46 * k)} {f(top + 96 * k)} V{f(top + 128 * k)} H{f(cx - 12 * k)} V{f(top + 152 * k)}', COL['kerosene'], 11 * k) + pipe(f'M{f(cx + 46 * k)} {f(top + 96 * k)} V{f(top + 128 * k)} H{f(cx + 12 * k)} V{f(top + 152 * k)}', OX, 11 * k)
    o += rect(cx - 84 * k, top, 76 * k, 104 * k, COL['kerosene'], INK, 2, 24 * k) + rect(cx + 8 * k, top, 76 * k, 104 * k, OX, INK, 2, 24 * k)
    return o + flame(cx, c - 4, 84 * k, 56 * k) + e + gas(cx, top + 150 * k, .55 * k, 9, c)


def fire(cx, base, k):
    o = ''.join(path(f'M{f(cx - 58 * k * d)} {f(base)} L{f(cx + 48 * k * d)} {f(base - 24 * k)}', stroke='#7A5236', w=17 * k, extra='stroke-linecap="round"') for d in (1, -1))
    return o + f'<g transform="rotate(180 {f(cx)} {f(base - 18 * k)})">{flame(cx, base - 18 * k, 74 * k, 120 * k)}</g>' + ''.join(side_arrow(base - 40 * k, cx - s * 150 * k, cx - s * 70 * k, OX, 10) for s in (1, -1))


def step1():
    b = sky('f1', 1000, 440, 3) + rect(0, 0, 500, 440, '#6FA5C8', None) + rect(0, 340, 500, 100, '#56733F', None) + fire(250, 336, 1.2) + tanks(750, 40, 1.05, 'f1')
    return b + lab(250, 60, 'A fire on the ground', INK, size=21) + lab(250, 396, 'Takes its oxygen from the air', PAPER) + lab(662, 32, 'Fuel', COL['kerosene'], 'end') + lab(850, 32, 'Oxygen', OX, 'start') + lab(560, 300, 'A rocket', PAPER, 'start', 21) + lab(560, 328, 'brings its own', PAPER, 'start')


def tall1():
    b = sky('g1', 500, 560, 3) + rect(0, 0, 500, 226, '#6FA5C8', None) + rect(0, 180, 500, 46, '#56733F', None) + fire(250, 180, .8) + tanks(250, 262, .84, 'g1')
    return b + lab(250, 32, 'A fire on the ground', INK, size=20) + lab(250, 212, 'Takes its oxygen from the air', PAPER, size=17) + lab(168, 310, 'Fuel', COL['kerosene'], 'end') + lab(332, 310, 'Oxygen', OX, 'start') + lab(486, 470, 'A rocket', PAPER, 'end', 20) + lab(486, 496, 'brings its own', PAPER, 'end', 17)


def jets(x, y, dy, L, p, size=22):
    o = ''
    for i, q in enumerate(F):
        yy, w = y + i * dy, L * q['v'] / 4.6
        o += f'<g transform="translate({f(x)} {f(yy)}) rotate(-90)">{engine(0, -58, .36, p)[0]}</g>' + rect(x + 40, yy - 15, w, 30, COL[q['k']], INK, 1.5, 15) + path(f'M{f(x + 56)} {f(yy)} H{f(x + 24 + w)}', stroke='#FFF', w=3, extra='class="run" stroke-dasharray="4 18" opacity=".8"')
        o += lab(x + 40, yy - 27, NAME[q['k']], PAPER, 'start', size - 3) + lab(x + 56 + w, yy + 8, f'{q["v"]:.1f} km/s', COL[q['k']], 'start', size)
    return o


def step2():
    return sky('f2', 1000, 440, 9) + jets(130, 126, 112, 690, 'f2', 24) + lab(500, 46, 'Speed of the gas in space', PAPER, size=21)


def tall2():
    return sky('g2', 500, 560, 9) + jets(76, 170, 135, 290, 'g2', 20) + lab(250, 60, 'Speed of the gas in space', PAPER, size=21)


def step3():
    m = 30
    b = sky('f3', 1000, 440, 12) + rect(0, 392, 1000, 48, '#31415A', None) + person(76, 392, 1.75 * m)
    y = 46
    for q, y in zip(F, (62, 178, 294)):
        b += rect(190, y, q['L'] * m, 88 * m / 30 * 4.4 / 4.4 * .9, COL[q['k']], INK, 2, 22) + lab(204, y - 9, NAME[q['k']], PAPER, 'start') + lab(190 + q['L'] * m + 18, y + 47, f'{q["L"]:.0f} m', COL[q['k']], 'start', 24)
    return b + lab(790, 100, 'Fuel and oxygen', PAPER, size=20) + lab(790, 128, 'of the same weight: 100 t', PAPER, size=17)


def tall3():
    m = 21
    b = sky('g3', 500, 560, 12) + rect(0, 476, 500, 84, '#31415A', None) + person(38, 476, 1.75 * m)
    for q, x in zip(F, (76, 212, 348)):
        b += rect(x, 476 - q['L'] * m, 4.4 * m, q['L'] * m, COL[q['k']], INK, 2, 20) + lab(x + 46, 506, NAME[q['k']], PAPER, size=17) + lab(x + 46, 462 - q['L'] * m, f'{q["L"]:.0f} m', COL[q['k']], size=24)
    return b + lab(20, 46, 'Fuel and oxygen', PAPER, 'start', 20) + lab(20, 72, 'of the same weight: 100 t', PAPER, 'start', 17)


COLD = ((15, 'Kerosene', COL['kerosene']), (-162, 'Methane', COL['methane']), (-183, 'Oxygen', OX), (-253, 'Hydrogen', COL['hydrogen']))


def step4():
    X = lambda c: 120 + (c + 273) * 2.62
    b = sky('f4', 1000, 440, 22) + '<defs>' + shade('f4t', [(0, '#A9D3E6'), (1, '#E8743B')], 1, 0) + '</defs>' + rect(X(-273), 205, X(20) - X(-273), 26, 'url(#f4t)', INK, 2, 13)
    for i, (c, n, k) in enumerate(COLD):
        up = i in (0, 1, 3)
        x = X(c)
        b += path(f'M{f(x)} {196 if up else 240} V{140 if up else 296}', stroke=k, w=3) + circ(x, 218, 9, k, INK, 2) + lab(x, 98 if up else 326, n, k, size=22) + lab(x, 128 if up else 356, f'{c} °C'.replace('-', '−') if c < 0 else 'as it is', PAPER, size=20)
    return b + lab(500, 410, 'Below the marked temperature each one is a liquid', PAPER, size=17)


def tall4():
    Y = lambda c: 70 + (20 - c) * 1.5
    b = sky('g4', 500, 560, 22) + '<defs>' + shade('g4t', [(0, '#E8743B'), (1, '#A9D3E6')]) + '</defs>' + rect(150, Y(20), 26, Y(-273) - Y(20), 'url(#g4t)', INK, 2, 13)
    for (c, n, k), d in zip(COLD, (4, -14, 16, 4)):
        b += path(f'M184 {f(Y(c))} L226 {f(Y(c) + d)}', stroke=k, w=3) + circ(163, Y(c), 9, k, INK, 2) + lab(236, Y(c) + d + 7, n, k, 'start', 21) + lab(484, Y(c) + d + 7, f'{c} °C'.replace('-', '−') if c < 0 else 'as it is', PAPER, 'end', 19)
    return b + lab(250, 540, 'Below the marked temperature each one is a liquid', PAPER, size=16)


def solid(cx, top, k, p):
    """A solid rocket, cut open: a tube of fuel with a hole down the middle."""
    e, (a, b, c) = engine(cx, top + 120 * k, .42 * k, p)
    o = flame(cx, c - 5, 62 * k, 70 * k) + e + rect(cx - 44 * k, top, 88 * k, 190 * k, STEEL, INK, 2, 20 * k) + rect(cx - 36 * k, top + 10 * k, 72 * k, 172 * k, '#8B8378', INK, 1.5, 14 * k)
    return o + f'<g class="pl">{rect(cx - 13 * k, top + 26 * k, 26 * k, 170 * k, "#FFC56B", None, 0, 8)}</g>'


def ready(cx, top, k):
    """A satellite with two small tanks and a small engine."""
    o = ''.join(rect(cx + s * 118 * k - 52 * k, top + 34 * k, 104 * k, 62 * k, '#2F5F8F', PAPER, 2) + path(f'M{f(cx + s * 66 * k)} {f(top + 65 * k)} H{f(cx + s * 52 * k)}', stroke=STEEL, w=6) for s in (1, -1))
    o += rect(cx - 54 * k, top, 108 * k, 130 * k, '#D9B25A', INK, 2, 8) + circ(cx - 25 * k, top + 60 * k, 21 * k, '#D98A7A') + circ(cx + 25 * k, top + 60 * k, 21 * k, '#9CC08B')
    return o + flame(cx, top + 158 * k, 26 * k, 44 * k) + path(f'M{f(cx - 7 * k)} {f(top + 130 * k)} L{f(cx - 17 * k)} {f(top + 160 * k)} H{f(cx + 17 * k)} L{f(cx + 7 * k)} {f(top + 130 * k)} Z', '#8D6D52')


def step5():
    b = sky('f5', 1000, 440, 31) + solid(250, 40, 1, 'f5') + ready(750, 70, 1.15) + path('M500 30 V410', stroke=PAPER, w=1.5, extra='opacity=".4"')
    return b + lab(250, 372, 'Solid', PAPER, size=22) + lab(250, 402, 'Once lit, it burns to the end', PAPER) + lab(750, 372, 'Liquids that keep for years', PAPER, size=22) + lab(750, 402, 'They burn as soon as they touch', PAPER)


def tall5():
    b = sky('g5', 500, 560, 31) + solid(120, 24, .78, 'g5') + ready(140, 330, .8) + path('M20 290 H480', stroke=PAPER, w=1.5, extra='opacity=".4"')
    return b + lab(486, 110, 'Solid', PAPER, 'end', 22) + lab(486, 140, 'Once lit, it burns', PAPER, 'end') + lab(486, 164, 'to the end', PAPER, 'end') + lab(250, 508, 'Liquids that keep for years', PAPER, size=21) + lab(250, 536, 'They burn as soon as they touch', PAPER, size=17)


def two(cx, base, k):
    """A rocket with dense fuel below and hydrogen above."""
    r = 34 * k
    o = flame(cx, base - 4, 58 * k, 60 * k) + path(f'M{f(cx - 24 * k)} {f(base)} L{f(cx - 12 * k)} {f(base - 24 * k)} H{f(cx + 12 * k)} L{f(cx + 24 * k)} {f(base)} Z', '#8D6D52')
    o += rect(cx - r, base - 160 * k, 2 * r, 138 * k, PAPER) + rect(cx - r + 6, base - 88 * k, 2 * r - 12, 58 * k, COL['kerosene'], INK, 1.5, 10) + rect(cx - r + 6, base - 152 * k, 2 * r - 12, 58 * k, OX, INK, 1.5, 10)
    o += rect(cx - r, base - 184 * k, 2 * r, 24 * k, DARK) + rect(cx - r, base - 290 * k, 2 * r, 106 * k, PAPER) + rect(cx - r + 6, base - 214 * k, 2 * r - 12, 24 * k, OX, INK, 1.5, 9) + rect(cx - r + 6, base - 284 * k, 2 * r - 12, 64 * k, COL['hydrogen'], INK, 1.5, 10)
    return o + path(f'M{f(cx - r)} {f(base - 290 * k)} C{f(cx - r)} {f(base - 330 * k)} {f(cx - 8 * k)} {f(base - 352 * k)} {f(cx)} {f(base - 356 * k)} C{f(cx + 8 * k)} {f(base - 352 * k)} {f(cx + r)} {f(base - 330 * k)} {f(cx + r)} {f(base - 290 * k)} Z', PAPER)


def step6():
    b = sky('f6', 1000, 440, 41) + two(500, 372, 1)
    b += path('M456 134 H396 M456 280 H396', stroke=UP, w=3) + lab(384, 122, 'Above: hydrogen', COL['hydrogen'], 'end', 23) + lab(384, 152, 'Fast gas. The big tank is worth it', PAPER, 'end')
    return b + lab(384, 272, 'Below: kerosene or methane', COL['kerosene'], 'end', 23) + lab(384, 302, 'Small tanks and a strong push', PAPER, 'end') + lab(616, 210, 'Saturn V did it this way', PAPER, 'start', 19)


def tall6():
    b = sky('g6', 500, 560, 41) + two(84, 480, 1.22)
    return b + lab(148, 170, 'Above: hydrogen', COL['hydrogen'], 'start', 22) + lab(148, 200, 'Fast gas. The big tank is worth it', PAPER, 'start', 17) + lab(148, 352, 'Below: kerosene or methane', COL['kerosene'], 'start', 21) + lab(148, 382, 'Small tanks and a strong push', PAPER, 'start', 17) + lab(148, 480, 'Saturn V did it this way', PAPER, 'start', 17)


if __name__ == '__main__':
    publish_lesson('fuels', (step1, step2, step3, step4, step5, step6), (tall1, tall2, tall3, tall4, tall5, tall6))
