"""The lesson "Landing a booster" (id land)."""
from backkit import *

D, M = B['down'], Motion('land')
RED, BLUE, SEA = '#FF9A6B', '#8FC4FF', '#2F6A9C'
SW = D['sw']


def tanks(x, y, w, h, p):
    """All the fuel of the first stage as one column: the part for the way up, the part for the way back."""
    k = B['keep'] / B['full']
    return rect(x, y, w, h, '#1B2B42', PAPER, 2, 8) + rect(x + 5, y + 5, w - 10, (h - 10) * (1 - k) - 2, FUEL, None, 0, 5) + f'<g class="pl">{rect(x + 5, y + 5 + (h - 10) * (1 - k), w - 10, (h - 10) * k, UP, None, 0, 5)}</g>'


def step1():
    b = night('a1', 1000, 440, 5) + stage(250, 400, 9.4, p='a1s') + tanks(420, 40, 90, 360, 'a1')
    return b + lab(540, 190, f'{(B["full"] - B["keep"]) / 1e3:.0f} t for the way up', FUEL, 'start', 23) + lab(540, 376, f'{B["keep"] / 1e3:.0f} t for the way back', UP, 'start', 23) + lab(540, 404, f'only {B["keep"] / B["full"] * 100:.0f}% of it all', PAPER, 'start', 18)


def tall1():
    b = night('b1', 500, 560, 5) + stage(90, 510, 11, p='b1s') + tanks(180, 90, 80, 420, 'b1')
    return b + lab(280, 270, f'{(B["full"] - B["keep"]) / 1e3:.0f} t', FUEL, 'start', 24) + lab(280, 298, 'for the way up', PAPER, 'start', 18) + lab(280, 470, f'{B["keep"] / 1e3:.0f} t', UP, 'start', 24) + lab(280, 498, 'for the way back', PAPER, 'start', 18)


def way(p, w, h, x0, y0, W_, H_, tall):
    X, Y = lambda km: x0 + km / 600 * W_, lambda km: y0 - km / 120 * H_
    pts = B['arc'] + [q[:2] for q in D['way']]
    L = [(X(a), Y(c)) for a, c in pts]
    b = night(p, w, h, 8) + rect(0, Y(60), w, h - Y(60), AIRC, None, extra='opacity=".16"') + rect(0, y0, w, h - y0, SEA, None)
    b += path('M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in L), stroke=PAPER, w=3, extra='stroke-dasharray="8 6"')
    on = [(X(q[0]), Y(q[1])) for q in D['way'] if q[3]]
    hi = [q for q in on if q[1] < Y(30)]
    b += path('M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in hi), stroke=GAS, w=8, extra='stroke-linecap="round"')
    cut = (X(B['arc'][27][0]), Y(B['arc'][27][1])) if False else min(L, key=lambda q: abs(q[1] - Y(B['cut']['h'])) + (0 if q[0] < X(200) else 1e4))
    b += circ(*cut, 6, BLUE) + rect(X(B['site']) - 16, y0 - 4, 32, 8, UP)
    k = 'landgo' + ('t' if tall else 'w')
    M.rule(f'@@keyframes {k}{{' + ''.join(f'{f(100 * i / 30)}%{{transform:translate({f(L[j][0])}px,{f(L[j][1])}px)}}' for i in range(31) for j in [round(i * (len(L) - 1) / 30)]) + f'}}~ .{k}{{animation:{k} 9s linear infinite}}')
    j = round(len(L) * .4)
    b += f'<g class="{k}" style="transform:translate({f(L[j][0])}px,{f(L[j][1])}px)">{dot(GAS, 7)}</g>'
    return b, X, Y, cut


AIRC = '#5FA8DC'


def step2():
    b, X, Y, c = way('a2', 1000, 440, 70, 390, 840, 330, False)
    return b + lab(24, 150, 'Stages part,', BLUE, 'start', 18) + lab(24, 174, f'{B["cut"]["h"]:.0f} km up', BLUE, 'start', 18) + lab(X(300), Y(B['top']) - 14, f'{B["top"]:.0f} km', PAPER, size=20) + lab(X(300), Y(B['top']) + 80, 'It flies on without its engines', PAPER, size=17) + lab(984, 170, 'Three engines brake', GAS, 'end', 18) + lab(X(B['site']), 420, f'Ship, {B["site"]:.0f} km from the launch pad', UP, 'end', 18)


def tall2():
    b, X, Y, c = way('b2', 500, 560, 30, 470, 440, 330, True)
    return b + lab(20, 60, 'Stages part,', BLUE, 'start', 18) + lab(20, 84, f'{B["cut"]["h"]:.0f} km up', BLUE, 'start', 18) + path(f'M60 94 L{f(c[0])} {f(c[1] - 8)}', stroke=BLUE, w=1.5) + lab(X(300), Y(B['top']) - 12, f'{B["top"]:.0f} km', PAPER, size=20) + lab(250, 250, 'It flies on without', PAPER, size=17) + lab(250, 274, 'its engines', PAPER, size=17) + lab(480, 96, 'Three engines brake', GAS, 'end', 17) + path(f'M440 106 L{f(X(505))} {f(Y(66))}', stroke=GAS, w=1.5) + lab(480, 510, f'Ship, {B["site"]:.0f} km away', UP, 'end', 18)


HOTTER = 0


def step3():
    b = night('a3', 1000, 440, 13) + stage(400, 280, 7.2, -62, fire=9, p='a3s')
    b += lab(600, 90, f'{SW[0][1] / 1e3:.0f} km up: {SW[0][2] / 1e3:.1f} km/s', PAPER, 'start', 22) + arrow(660, 110, 190, GAS, 14) + lab(700, 158, 'Three engines, 29 seconds', GAS, 'start', 19) + lab(600, 226, f'{SW[1][1] / 1e3:.0f} km up: {SW[1][2] / 1e3:.1f} km/s', PAPER, 'start', 22)
    return b + lab(600, 306, 'Half the speed means', PAPER, 'start', 18) + lab(600, 334, 'only an eighth of the heat', UP, 'start', 21) + lab(600, 362, 'in air of the same thickness', PAPER, 'start', 18)


def tall3():
    b = night('b3', 500, 560, 13) + stage(330, 190, 6.4, -62, fire=9, p='b3s')
    b += lab(250, 290, f'{SW[0][1] / 1e3:.0f} km up: {SW[0][2] / 1e3:.1f} km/s', PAPER, size=21) + arrow(120, 306, 362, GAS, 13) + lab(150, 342, 'Three engines, 29 seconds', GAS, 'start', 18) + lab(250, 396, f'{SW[1][1] / 1e3:.0f} km up: {SW[1][2] / 1e3:.1f} km/s', PAPER, size=21)
    return b + lab(250, 456, 'Half the speed means', PAPER, size=18) + lab(250, 484, 'only an eighth of the heat', UP, size=21) + lab(250, 512, 'in air of the same thickness', PAPER, size=18)


def grid(x, y, s):
    """One grid fin, large."""
    n = 5
    o = rect(x, y, s, s, 'none', '#A9B4BA', 7, 6) + path(' '.join(f'M{f(x + s * i / n)} {f(y)} V{f(y + s)} M{f(x)} {f(y + s * i / n)} H{f(x + s)}' for i in range(1, n)), stroke='#A9B4BA', w=5)
    return o + rect(x - s * .16, y + s * .4, s * .16, s * .2, '#5C6B75')


def wind(x, y, n, dx, h):
    return ''.join(path(f'M{f(x + i * dx)} {f(y)} V{f(y - h)}', stroke=BLUE, w=3, extra='class="run" stroke-dasharray="12 10"') for i in range(n))


def step4():
    b = bg('a4', '#1B3A63', '#6FA6D0') + wind(150, 420, 3, 40, 90) + stage(250, 370, 7.6, -9, p='a4s', fins=True) + wind(330, 420, 3, 40, 90)
    return b + grid(570, 60, 150) + path('M282 98 L556 130', stroke=PAPER, w=1.6, extra=DASH) + lab(750, 110, 'Grid fin', PAPER, 'start', 22) + lab(750, 140, 'Air flows through it.', PAPER, 'start', 17) + lab(750, 164, 'Turned a little, it steers.', PAPER, 'start', 17) + lab(570, 300, 'The air does most of the braking:', PAPER, 'start', 19) + lab(570, 336, f'from {SW[1][2]:,.0f} to {SW[2][2]:.0f} m/s', UP, 'start', 24) + lab(570, 366, 'without a drop of fuel', PAPER, 'start', 18)


def tall4():
    b = bg('b4', '#1B3A63', '#6FA6D0', 500, 560) + wind(40, 390, 2, 34, 80) + stage(140, 340, 7, -9, p='b4s', fins=True) + wind(196, 390, 2, 34, 80)
    return b + grid(320, 70, 120) + path('M172 92 L300 120', stroke=PAPER, w=1.6, extra=DASH) + lab(376, 226, 'Grid fin', PAPER, size=21) + lab(376, 252, 'Turned a little,', PAPER, size=17) + lab(376, 276, 'it steers', PAPER, size=17) + lab(250, 440, 'The air does most of the braking:', PAPER, size=19) + lab(250, 474, f'from {SW[1][2]:,.0f} to {SW[2][2]:.0f} m/s', UP, size=23) + lab(250, 504, 'without a drop of fuel', PAPER, size=18)


def trio(xs, base, s, p, size, hs):
    o = ''
    for i, (x, (a, c, n)) in enumerate(zip(xs, (('Too early', RED, 'it rises again'), ('Just right', UP, 'it stops at the deck'), ('Too late', RED, 'it hits the ship')))):
        o += rect(x - 62, base, 124, 12, '#59646B', INK, 1.5)
        y = base - hs[i]
        o += stage(x, y, s, 0, 1, 7 if i < 2 else 12, f'{p}{i}')
        if i == 0:
            o += arrow(x + 52, y - 6, y - 74, RED, 11)
        if i == 2:
            o += arrow(x + 52, y - 84, y - 10, RED, 11)
        o += lab(x, base + 42, a, c, size=size) + lab(x, base + 66, n, PAPER, size=16 if size < 20 else 17)
    return o


def step5():
    return night('a5', 1000, 440, 21, '#12263F', '#2B4A6B') + rect(0, 352, 1000, 88, SEA, None) + trio((190, 500, 810), 346, 5.6, 'a5', 21, (100, 7, 40)) + lab(500, 50, f'One engine at its lowest pushes with {B["least"] / 1e3:.0f} kN', GAS, size=20) + lab(500, 78, f'The empty stage weighs only {(B["dry"] + D["left"]) * 9.80665 / 1e3:.0f} kN: it cannot hover', PAPER, size=18)


def tall5():
    return night('b5', 500, 560, 21, '#12263F', '#2B4A6B') + rect(0, 456, 500, 104, SEA, None) + trio((84, 250, 416), 450, 4.8, 'b5', 18, (100, 6, 40)).replace('it stops at the deck', 'it stops there') + lab(250, 50, 'One engine at its lowest', GAS, size=19) + lab(250, 76, f'pushes with {B["least"] / 1e3:.0f} kN', GAS, size=19) + lab(250, 112, 'The empty stage weighs only', PAPER, size=18) + lab(250, 136, f'{(B["dry"] + D["left"]) * 9.80665 / 1e3:.0f} kN: it cannot hover', PAPER, size=18)


def deck(x, y, w, s):
    return path(f'M{f(x - w / 2)} {f(y)} H{f(x + w / 2)} V{f(y + 1.6 * s)} H{f(x + w / 2 - 3 * s)} V{f(y + 7 * s)} H{f(x - w / 2 + 3 * s)} V{f(y + 1.6 * s)} H{f(x - w / 2)} Z', '#59646B') + rect(x - w / 2 + 2 * s, y - 3 * s, 6 * s, 3 * s, '#C9CFD2')


def step6():
    s = 7.6
    b = bg('a6', '#6FA6D0', '#DDE9EE') + rect(0, 380, 1000, 60, SEA, None) + deck(330, 344, 600, s) + stage(330, 344 - 1.2 * s, s, 0, 1, p='a6s') + person(500, 344, 1.75 * s) + rect(0, 392, 1000, 48, SEA, None, extra='opacity=".9"')
    return b + lab(690, 110, 'It touches down at', INK, 'start', 20) + lab(690, 144, f'{D["hit"] * 3.6:.0f} km/h', '#1E6B3A', 'start', 28) + lab(690, 196, f'{D["left"] / 1e3:.0f} t of fuel and oxygen are left', INK, 'start', 17) + lab(690, 226, 'Legs out: 21 m from foot to foot', INK, 'start', 17)


def tall6():
    s = 7.6
    b = bg('b6', '#6FA6D0', '#DDE9EE', 500, 560) + rect(0, 480, 500, 80, SEA, None) + deck(200, 440, 390, s) + stage(180, 440 - 1.2 * s, s, 0, 1, p='b6s') + person(320, 440, 1.75 * s) + rect(0, 492, 500, 68, SEA, None, extra='opacity=".9"')
    return b + lab(480, 80, 'It touches down at', INK, 'end', 19) + lab(480, 114, f'{D["hit"] * 3.6:.0f} km/h', '#1E6B3A', 'end', 27) + lab(480, 160, f'{D["left"] / 1e3:.0f} t of fuel', INK, 'end', 17) + lab(480, 184, 'and oxygen are left', INK, 'end', 17) + lab(250, 536, 'Legs out: 21 m from foot to foot', PAPER, size=17)


if __name__ == '__main__':
    w, t = [fn() for fn in (step1, step2, step3, step4, step5, step6)], [fn() for fn in (tall1, tall2, tall3, tall4, tall5, tall6)]
    publish_lesson('land', [lambda x=x: x for x in w], [lambda x=x: x for x in t], ''.join(M.css))
