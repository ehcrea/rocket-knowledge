"""The lesson "The rocket equation" (id equation)."""
import math

from lessonkit import *

KM = lambda v, d=1: f'{v / 1e3:.{d}f} km/s'
EXTRA = N['need'] - N['orbit']


def speeds(x, y, w, gap, h=34):
    """An airliner's speed and the speed to orbit as bars."""
    u = w / N['need']
    o = lab(x, y - 12, 'Airliner', PAPER, 'start') + bar(x, y, 250 * u, h, STEEL) + lab(x + 250 * u + 14, y + h * .7, KM(250, 2), STEEL, 'start')
    y += gap
    o += lab(x, y - 12, 'Rocket to low orbit', PAPER, 'start') + bar(x, y, N['orbit'] * u, h, UP) + f'<g class="pl">{bar(x + N["orbit"] * u, y, EXTRA * u, h, ORANGE)}</g>'
    return o, u, y


def step1():
    b = bg('q1', NIGHT, NIGHT2) + stars(50, 1000, 440, 3)
    o, u, y = speeds(90, 90, 820, 120, 44)
    b += o + lab(90 + N['orbit'] * u / 2, y + 30, KM(N['orbit']), INK, size=22) + lab(90 + N['orbit'] * u / 2, y + 74, 'to stay in orbit', UP) + lab(910, y + 74, 'climbing and air', '#FFC08A', 'end') + lab(90 + (N['orbit'] + EXTRA / 2) * u, y + 30, f'{EXTRA / 1e3:.1f}', INK, size=22)
    return b + lab(500, 380, f'{N["need"] / 1e3:.1f} km/s', PAPER, size=36) + lab(500, 412, 'in all', PAPER)


def tall1():
    b = bg('r1', NIGHT, NIGHT2, 500, 560) + stars(40, 500, 560, 3)
    o, u, y = speeds(30, 80, 440, 130, 44)
    b += o + lab(30 + N['orbit'] * u / 2, y + 30, KM(N['orbit']), INK, size=22) + lab(30, y + 76, 'to stay in orbit', UP, 'start') + lab(470, y + 106, 'climbing and air', '#FFC08A', 'end') + lab(30 + (N['orbit'] + EXTRA / 2) * u, y + 30, f'{EXTRA / 1e3:.1f}', INK, size=20)
    return b + lab(250, 440, f'{N["need"] / 1e3:.1f} km/s', PAPER, size=36) + lab(250, 474, 'in all', PAPER)


FULL, EMPTY = N['v0'] * 1000 / N['m0'], N['v1'] * 1000 / N['empty1']  # gain in speed from burning one tonne, m/s


def pair(xs, base, s, p, y0, size=18):
    b = ''
    for i, (cx, t, T, g, c) in enumerate(((xs[0], 0, P['T0'], FULL, DOWN), (xs[1], 145.5, P['Tv'], EMPTY, UP))):
        b += burn(f'{p}{i}', cx, base, s, t, T)[0]
        b += lab(cx + 40, y0, ('Full', 'Almost empty')[i], PAPER, 'start', size + 2) + lab(cx + 40, y0 + 28, (f'{N["m0"] / 1e3:.0f} t', f'{N["empty1"] / 1e3:.0f} t')[i], GAS, 'start', 24)
        b += lab(cx + 40, y0 + 76, '1 t of fuel gives', PAPER, 'start', size) + lab(cx + 40, y0 + 108, f'+{g:.0f} m/s', c, 'start', 28) + bar(cx + 40, y0 + 122, g * 6, 16, c)
    return b


def step2():
    return bg('q2', NIGHT, NIGHT2) + stars(50, 1000, 440, 13) + pair((190, 610), 350, 5.4, 'q', 130)


def tall2():
    return bg('r2', NIGHT, NIGHT2, 500, 560) + stars(40, 500, 560, 13) + pair((60, 290), 440, 6, 'r', 170, 15)


def doubling(x, base, w, h, small):
    """Full weight 1, 2, 4 and 8 for the same empty rocket; every doubling adds the same speed."""
    o, d, u = '', w / 4, h / 8
    for i, m in enumerate((1, 2, 4, 8)):
        cx = x + d * (i + .5)
        bw = d * .5
        o += f'<g class="grow">{rect(cx - bw / 2, base - m * u, bw, (m - 1) * u, FUEL, INK, 1.5) if m > 1 else ""}{rect(cx - bw / 2, base - u, bw, u, STEEL, INK, 1.5)}</g>'
        o += lab(cx, base - m * u - 10, f'{m} t', PAPER, size=19) + lab(cx, base + 30, f'{N["v1"] * math.log(m) / 1e3:.1f}', UP, size=24 if not small else 22)
    return o


def step3():
    b = bg('q3', NIGHT, NIGHT2) + stars(50, 1000, 440, 23) + path('M250 330 H790', stroke=PAPER, w=2) + doubling(250, 330, 540, 270, False)
    b += lab(232, 362, 'Speed gained, km/s', UP, 'end') + rect(60, 150, 22, 22, FUEL) + lab(94, 168, 'Fuel and oxygen', PAPER, 'start', 17) + rect(60, 188, 22, 22, STEEL) + lab(94, 206, 'Empty rocket', PAPER, 'start', 17)
    return b + lab(520, 412, 'Twice as heavy when full: always the same extra speed', PAPER)


def tall3():
    b = bg('r3', NIGHT, NIGHT2, 500, 560) + stars(40, 500, 560, 23) + path('M30 390 H470', stroke=PAPER, w=2) + doubling(30, 390, 440, 290, True)
    b += rect(34, 40, 20, 20, FUEL) + lab(64, 57, 'Fuel and oxygen', PAPER, 'start', 17) + rect(34, 74, 20, 20, STEEL) + lab(64, 91, 'Empty rocket', PAPER, 'start', 17)
    return b + lab(250, 456, 'Speed gained, km/s', UP) + lab(250, 506, 'Twice as heavy when full:', PAPER) + lab(250, 532, 'always the same extra speed', PAPER)


FN = {'kerosene': ('Kerosene', FUEL), 'methane': ('Methane', '#C9A7E8'), 'hydrogen': ('Hydrogen', LOX)}


def fuels(x, y, col, k, size):
    o = ''
    for i, (n, v, vol) in enumerate(N['fuels']):
        name, c = FN[n]
        cx = x + col * (i + .5)
        r = k * 13
        h = vol / (math.pi * 2.2 ** 2) * k * 5.2 + r * .5    # one width, so the length shows the room it takes
        o += rect(cx - r, y - h, 2 * r, h, c, INK, 1.6, r * .5) + lab(cx, y + 28, name, PAPER, size=size) + lab(cx, y + 62, KM(v), GAS, size=24) + lab(cx, y + 92, f'{vol:.0f} m³', c, size=20)
    return o


def step4():
    b = bg('q4', NIGHT, NIGHT2) + stars(50, 1000, 440, 33) + fuels(300, 306, 210, 2.5, 20)
    b += lab(270, 368, 'Speed of the gas', GAS, 'end') + lab(270, 398, 'Room for 100 tonnes', PAPER, 'end')
    return b


def tall4():
    b = bg('r4', NIGHT, NIGHT2, 500, 560) + stars(40, 500, 560, 33) + fuels(10, 376, 160, 3, 20)
    return b + lab(250, 512, 'Speed of the gas', GAS, size=18) + lab(250, 538, 'Room for 100 tonnes', PAPER, size=18)


SHARE = [N['prop'] / N['m0'] * 100, N['dry'] / N['m0'] * 100, N['payload'] / N['m0'] * 100]


def hundred(x, y, s):
    """A hundred squares: the weight on the pad."""
    o = ''
    for i in range(100):
        c = FUEL if i < 93 else STEEL if i < 98 else UP
        o += rect(x + (i % 10) * s, y + (i // 10) * s, s - 3, s - 3, c, None, rx=2)
    return o + rect(x + 8 * s, y + 9 * s, (s - 3) / 2, s - 3, STEEL, None, rx=1)   # 5.2% rocket and 1.5% payload: half a square each


def legend(x, y, gap):
    o = ''
    for i, (s, n, c) in enumerate(((f'{SHARE[0]:.0f}%', 'Fuel and oxygen', FUEL), (f'{SHARE[1]:.0f}%', 'The rocket itself', STEEL), (f'{SHARE[2]:.1f}%', 'Payload', UP))):
        o += lab(x, y + i * gap, s, c, 'start', 34) + lab(x + 106, y - 3 + i * gap, n, PAPER, 'start', 20)
    return o


def step5():
    return bg('q5', NIGHT, NIGHT2) + stars(50, 1000, 440, 43) + hundred(150, 50, 34) + legend(570, 130, 88)


def tall5():
    return bg('r5', NIGHT, NIGHT2, 500, 560) + stars(40, 500, 560, 43) + hundred(100, 30, 30) + legend(80, 398, 56)


def scales(cx, y, w, left, right, k=1):
    """A balance in balance."""
    o = path(f'M{f(cx)} {f(y)} V{f(y + 120 * k)} M{f(cx - 40 * k)} {f(y + 120 * k)} H{f(cx + 40 * k)}', stroke=STEEL, w=6) + path(f'M{f(cx - w)} {f(y)} H{f(cx + w)}', stroke=STEEL, w=6) + circ(cx, y, 8, ORANGE)
    for sx, (n, c) in ((cx - w, left), (cx + w, right)):
        o += path(f'M{f(sx)} {f(y)} L{f(sx - 44 * k)} {f(y + 70 * k)} H{f(sx + 44 * k)} Z', stroke=STEEL, w=2) + rect(sx - 48 * k, y + 70 * k, 96 * k, 7, STEEL)
        q = 14 * k
        for i in range(n):
            o += rect(sx - 2.5 * q + (i % 5) * q, y + 70 * k - q * (i // 5 + 1), q - 1.5, q - 1.5, c, None, rx=2)
    return o


def step6():
    n = round(N['swap'])
    b = bg('q6', NIGHT, NIGHT2) + stars(50, 1000, 440, 53) + scales(260, 110, 110, (n, STEEL), (1, UP), 1.2) + scales(740, 110, 110, (1, STEEL), (1, UP), 1.2)
    for cx, s, m in ((260, 'First stage', n), (740, 'Second stage', 1)):
        b += lab(cx, 60, s, PAPER, size=22) + lab(cx - 110, 230, f'{m} kg', STEEL, size=24) + lab(cx + 110, 230, '1 kg', UP, size=24) + lab(cx - 110, 256, 'lighter', PAPER, size=17) + lab(cx + 110, 256, 'more payload', PAPER, size=17)
    return b + lab(500, 372, 'What is carried furthest costs most', PAPER, size=21)


def tall6():
    n = round(N['swap'])
    b = bg('r6', NIGHT, NIGHT2, 500, 560) + stars(40, 500, 560, 53) + scales(250, 70, 110, (n, STEEL), (1, UP)) + scales(250, 322, 110, (1, STEEL), (1, UP))
    for y, s, m in ((36, 'First stage', n), (288, 'Second stage', 1)):
        b += lab(250, y, s, PAPER, size=21) + lab(140, y + 142, f'{m} kg', STEEL, size=23) + lab(360, y + 142, '1 kg', UP, size=23) + lab(140, y + 166, 'lighter', PAPER, size=17) + lab(360, y + 166, 'more payload', PAPER, size=17)
    return b + lab(250, 530, 'What is carried furthest costs most', PAPER, size=18)


if __name__ == '__main__':
    publish_lesson('equation', (step1, step2, step3, step4, step5, step6), (tall1, tall2, tall3, tall4, tall5, tall6))
