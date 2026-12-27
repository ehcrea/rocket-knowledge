"""The lesson "Inside a rocket engine" (id engine)."""
from lessonkit import *


def fire(cx, top, k, p, n=20):
    e, (y1, y2, y3) = engine(cx, top, k, p)
    pipes = pipe(f'M{f(cx - 150 * k)} {f(top - 34 * k)} H{f(cx - 24 * k)} V{f(top + 4 * k)}', LOX, 13 * k) + pipe(f'M{f(cx + 150 * k)} {f(top - 34 * k)} H{f(cx + 24 * k)} V{f(top + 4 * k)}', FUEL, 13 * k)
    return pipes + e + gas(cx, top, k, n, y3)


def step1():
    b = bg('e1', NIGHT, NIGHT2) + stars(40, 1000, 440, 9) + fire(420, 86, 1.05, 'e1')
    b += lab(250, 56, 'Liquid oxygen', LOX, 'end') + lab(590, 56, 'Fuel', FUEL, 'start')
    b += ''.join(person(690 + i * 54, 250, 118) for i in range(5))
    return b + lab(798, 300, f'{N["q"]:.0f} kg', GAS, size=28) + lab(798, 330, 'every second, in one engine:', PAPER) + lab(798, 356, 'as heavy as five adults', PAPER)


def tall1():
    b = bg('f1', NIGHT, NIGHT2, 500, 560) + stars(30, 500, 560, 9) + fire(250, 84, .84, 'f1')
    b += lab(118, 32, 'Liquid oxygen', LOX) + lab(382, 32, 'Fuel', FUEL)
    b += ''.join(person(44 + i * 38, 480, 92) for i in range(5))
    return b + lab(236, 432, f'{N["q"]:.0f} kg', GAS, 'start', 27) + lab(236, 460, 'every second, in one engine:', PAPER, 'start', 17) + lab(236, 484, 'as heavy as five adults', PAPER, 'start', 17)


def tank(x, y, w, h, c):
    return rect(x, y, w, h, PAPER, rx=18) + rect(x + 5, y + h * .22, w - 10, h * .78 - 5, c, None, rx=13)


def step2():
    b = bg('e2', NIGHT, NIGHT2) + stars(40, 1000, 440, 17)
    b += pipe('M230 180 H790', FUEL, 20) + tank(90, 80, 150, 200, FUEL) + wheel(470, 180, 62, ORANGE)
    b += rect(740, 100, 150, 160, 'url(#e2gas)', INK, 9, 14)
    b += lab(165, 316, 'Tank', PAPER, size=21) + lab(470, 316, 'Pump', PAPER, size=21) + lab(815, 316, 'Combustion chamber', PAPER, size=21)
    b += lab(165, 352, 'about 3 bar', DOWN, size=25) + lab(815, 352, f'{N["pc"]:.0f} bar', GAS, size=25)
    return b + bar(90, 374, 4, 26, DOWN) + bar(690, 374, 250, 26, GAS)


def tall2():
    b = bg('f2', NIGHT, NIGHT2, 500, 560) + stars(30, 500, 560, 17)
    b += pipe('M120 130 V420', FUEL, 18) + tank(50, 24, 140, 130, FUEL) + wheel(120, 250, 50, ORANGE) + rect(56, 370, 128, 130, 'url(#f2gas)', INK, 8, 14)
    b += lab(222, 80, 'Tank', PAPER, 'start', 21) + lab(222, 110, 'about 3 bar', DOWN, 'start', 25) + bar(222, 122, 4, 22, DOWN)
    b += lab(222, 257, 'Pump', PAPER, 'start', 21)
    return b + lab(222, 418, 'Combustion chamber', PAPER, 'start', 21) + lab(222, 448, f'{N["pc"]:.0f} bar', GAS, 'start', 25) + bar(222, 460, 250, 22, GAS)


def step3():
    b = bg('e3', NIGHT, NIGHT2) + stars(40, 1000, 440, 23)
    b += rect(150, 172, 640, 16, STEEL) + pipe('M120 60 V110 H250 V130', GAS, 18) + rect(70, 40, 100, 74, 'url(#e3gas)', INK, 7, 12)
    b += wheel(250, 180, 62, GAS, 14) + wheel(520, 180, 62, LOX) + wheel(750, 180, 62, FUEL)
    b += pipe('M520 111 V52', LOX, 16) + pipe('M750 111 V52', FUEL, 16)
    b += lab(190, 66, 'Small fire', GAS, 'start') + lab(250, 284, 'Turbine', PAPER, size=21) + lab(520, 284, 'Oxygen pump', LOX, size=21) + lab(750, 284, 'Fuel pump', FUEL, size=21)
    return b + lab(500, 356, f'{round(N["pump"] / 1e5) * 100:,.0f} kW', UP, size=30) + lab(500, 390, 'as strong as about 130 small cars', PAPER)


def tall3():
    b = bg('f3', NIGHT, NIGHT2, 500, 560) + stars(30, 500, 560, 23)
    b += rect(143, 90, 14, 330, STEEL) + pipe('M330 80 H214', GAS, 16) + rect(320, 44, 96, 72, 'url(#f3gas)', INK, 7, 12)
    b += wheel(150, 80, 50, GAS, 14) + wheel(150, 246, 50, LOX) + wheel(150, 400, 50, FUEL) + pipe('M94 246 H20', LOX, 14) + pipe('M94 400 H20', FUEL, 14)
    b += lab(368, 32, 'Small fire', GAS) + lab(222, 132, 'Turbine', PAPER, 'start', 20) + lab(222, 253, 'Oxygen pump', LOX, 'start', 20) + lab(222, 407, 'Fuel pump', FUEL, 'start', 20)
    return b + lab(250, 506, f'{round(N["pump"] / 1e5) * 100:,.0f} kW', UP, size=29) + lab(250, 536, 'as strong as about 130 small cars', PAPER, size=18)


def spray(x, y, w, h, n, p):
    """The injector plate cut through: jets of oxygen and fuel that meet and burn."""
    o = rect(x, y + 34, w, h, f'url(#{p}gas)', INK, 6) + rect(x - 8, y - 6, w + 16, 40, STEEL)
    d = w / n
    for i in range(n):
        cx, c = x + d * (i + .5), LOX if i % 2 else FUEL
        s = -1 if i % 2 else 1
        o += rect(cx - 5, y - 26, 10, 60, c) + path(f'M{f(cx)} {f(y + 36)} l{f(s * d * .42)} 52', stroke=c, w=6, extra='class="run" stroke-dasharray="7 4"')
    for i in range(n // 2):
        cx = x + d * (2 * i + 1)
        o += flame(cx, y + 78, d * 1.1, h * .62)
    return o


def step4():
    b = bg('e4', NIGHT, NIGHT2) + spray(240, 100, 520, 270, 12, 'e4')
    return b + lab(222, 88, 'Injector', PAPER, 'end', 21) + lab(222, 124, 'a plate full of holes', PAPER, 'end', 17) + lab(790, 96, 'Fuel', FUEL, 'start') + lab(790, 124, 'Liquid oxygen', LOX, 'start') + lab(790, 270, 'Mixed well,', PAPER, 'start') + lab(790, 295, 'burns evenly', PAPER, 'start')


def tall4():
    b = bg('f4', NIGHT, NIGHT2, 500, 560) + spray(60, 130, 380, 290, 10, 'f4')
    return b + lab(250, 44, 'Injector', PAPER, size=21) + lab(250, 72, 'a plate full of holes', PAPER, size=17) + lab(60, 500, 'Fuel', FUEL, 'start') + lab(60, 528, 'Liquid oxygen', LOX, 'start') + lab(440, 500, 'Mixed well,', PAPER, 'end') + lab(440, 528, 'burns evenly', PAPER, 'end')


def wall(x, y, h, p):
    """Part of the chamber wall, much enlarged: outer skin, channels with fuel, thin inner wall, fire."""
    o = rect(x + 118, y, 250, h, f'url(#{p}hot)', None) + rect(x, y, 34, h, STEEL) + rect(x + 100, y, 18, h, '#C98A5B')
    o += rect(x + 34, y, 66, h, FUEL) + path(f'M{f(x + 34)} {f(y)} V{f(y + h)} M{f(x + 100)} {f(y)} V{f(y + h)} M{f(x + 118)} {f(y)} V{f(y + h)}', w=2)
    return o + ''.join(arrow(x + 67, y + h - 16 - i * h / 3, y + h - 74 - i * h / 3, PAPER, 10) for i in range(3))


HOTDEF = lambda p: '<defs>' + shade(p + 'hot', [(0, '#F2793A'), (.35, '#FFC56B'), (1, '#FFF1C9')], x2=1, y2=0) + '</defs>'


def step5():
    b = bg('e5', NIGHT, NIGHT2) + HOTDEF('e5') + wall(350, 40, 300, 'e5')
    b += lab(600, 180, 'Fire', INK, size=22) + lab(600, 216, f'about {round(N["Tc"], -2):,.0f} °C', INK, size=24)
    b += lab(330, 120, 'Cool fuel flows', FUEL, 'end') + lab(330, 146, 'through the wall', FUEL, 'end') + path('M338 132 H408', stroke=FUEL, w=2)
    b += lab(740, 180, 'Steel melts at', PAPER, 'start') + lab(740, 212, 'about 1,500 °C', DOWN, 'start', 24)
    return b + lab(500, 386, 'The wall of the chamber, much enlarged', PAPER, size=17)


def tall5():
    b = bg('f5', NIGHT, NIGHT2, 500, 560) + HOTDEF('f5') + wall(66, 90, 330, 'f5')
    b += lab(309, 236, 'Fire', INK, size=22) + lab(309, 270, f'about {round(N["Tc"], -2):,.0f} °C', INK, size=23)
    b += lab(66, 38, 'Cool fuel flows', FUEL, 'start') + lab(66, 64, 'through the wall', FUEL, 'start')
    return b + lab(434, 458, 'Steel melts at', PAPER, 'end') + lab(434, 488, 'about 1,500 °C', DOWN, 'end', 23) + lab(250, 532, 'The wall of the chamber, much enlarged', PAPER, size=17)


def seven(cx, cy, R, r):
    import math
    pts = [(0, 0)] + [(R * math.cos(i * math.pi / 3 + .52), R * math.sin(i * math.pi / 3 + .52)) for i in range(6)]
    o = circ(cx, cy, R + r * 1.35, '#22384A', STEEL, 3)
    for i, (x, y) in enumerate(pts):
        o += circ(cx + x, cy + y, r, '#8D6D52') + f'<g class="pl">{circ(cx + x, cy + y, r * .72, HOT, None)}</g>' + check(cx + x + r * .62, cy + y - r * .62, r * .36)
    return o


def held(cx, base, s, p):
    o = flame(cx, base - 2, 4.6 * s, 11 * s) + upright(cx, base, s, p)
    for d in (-1, 1):  # the arms that hold it
        o += path(f'M{f(cx + d * 9 * s)} {f(base + 9 * s)} V{f(base - 3.4 * s)} H{f(cx + d * 2.7 * s)}', stroke=ORANGE, w=1.5 * s)
    return o


def step6():
    b = '<defs>' + shade('e6bg', [(0, '#0B1730'), (.6, '#2B3B63'), (1, '#B4715E')]) + '</defs>' + defs('e6') + rect(0, 0, 1000, 440, 'url(#e6bg)', None) + stars(40, 1000, 240, 41) + path('M0 400 H1000 V440 H0 Z', '#1F2A36', None)
    b += held(250, 352, 5.3, 'e6') + lab(330, 318, 'Held down', '#FFC08A', 'start') + lab(330, 344, 'for a moment', '#FFC08A', 'start')
    return b + seven(700, 170, 88, 40) + lab(700, 338, 'All seven running well?', PAPER, size=21) + lab(700, 372, 'Then let go!', UP, size=24)


def tall6():
    b = '<defs>' + shade('f6bg', [(0, '#0B1730'), (.6, '#2B3B63'), (1, '#B4715E')]) + '</defs>' + defs('f6') + rect(0, 0, 500, 560, 'url(#f6bg)', None) + stars(30, 500, 300, 41) + path('M0 520 H500 V560 H0 Z', '#1F2A36', None)
    b += held(96, 470, 6.2, 'f6') + lab(172, 442, 'Held down', '#FFC08A', 'start') + lab(172, 468, 'for a moment', '#FFC08A', 'start')
    return b + seven(338, 150, 72, 33) + lab(338, 306, 'All seven running well?', PAPER, size=19) + lab(338, 340, 'Then let go!', UP, size=24)


if __name__ == '__main__':
    publish_lesson('engine', (step1, step2, step3, step4, step5, step6), (tall1, tall2, tall3, tall4, tall5, tall6))
