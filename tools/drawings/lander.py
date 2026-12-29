"""The lander of the Apollo flights, simplified: two drawings and its numbered parts.

Metres as in tools/m3d/lander.js: z up from the soles of its feet, y forwards (the ladder and the windows), x to its right.

    python3 tools/drawings/lander.py
"""
from rocketkit import *

T = {
    1: ('Cabin', 'Room for two, not much larger than a telephone box for each. Its metal walls were made thinner wherever that was possible, to save weight. They could be thin because in space no wind presses on them.'),
    2: ('Windows', 'Two small triangles that look forwards and down, and a small one above for docking. Marks on the glass showed the commander where the computer wanted to land.'),
    3: ('Hatch', 'The door to the Moon. The crew let the air out of the cabin and crawled out backwards, on hands and knees.'),
    4: ('Ladder', 'Nine rungs on the front leg. The lowest is about 80 cm above the foot, so the last step down was a jump.'),
    5: ('Legs', 'Folded for the launch. Inside is a honeycomb of aluminium that is crushed at touchdown and so softens the blow. It works only once, but once is enough.'),
    6: ('Feet and feelers', 'Wide plates that keep the lander from sinking into the dust. Thin rods, 1.7 m long, hang below three of them. When one touches the ground, a blue light in the cabin says: engine off.'),
    7: ('Descent engine', 'Pushes with up to 45 kN. It was one of the first large rocket engines that could be turned down, to a tenth of its thrust. Without that nobody could land softly.'),
    8: ('Descent tanks', 'Four tanks with 8.2 t of fuel and oxidiser, more than half the weight of the lander. The two burn as soon as they meet, so the engine needs no spark.'),
    9: ('Ascent engine', 'The way home. It has no pump and hardly any moving parts, because it had to start: there was no second one.'),
    10: ('Ascent tanks', 'Two tanks with 2.4 t for the flight back up. The fuel is lighter than the oxidiser, so its tank sits further out. That keeps the balance, and gives the lander its crooked face.'),
    11: ('Small thrusters', 'Sixteen, in groups of four. They turn the lander and keep it upright.'),
    12: ('Docking hatch', 'Here the lander was joined to the main ship. Through this opening the crew moved over, and back again after the landing.'),
    13: ('Antennas', 'The dish at the side talks to the Earth. The one in front is a radar that finds the main ship again on the way back.'),
    14: ('Gold foil', 'Many thin layers of plastic with a trace of metal on them. They keep out the heat of the Sun and the cold of the shadow.'),
    15: ('Luggage', 'Tools and measuring instruments, to be unpacked on the Moon. On the last three flights a small electric car was folded up on the side.'),
    16: ('The crew', 'They stood, held by straps. Seats would have been heavy, and standing they were closer to the windows and could see more.'),
}
S = Sheets('lander')
K, FLOOR = 58, 446
FOIL, FOIL2, SOIL = '#D09A3C', '#B97F2C', '#8B8D8E'


def moon(p, h=500):
    """Black sky, the Earth, and grey ground."""
    b = rect(0, 0, 1000, h, '#0B1320', None) + stars(60, 1000, 400, 5)
    b += circ(884, 74, 30, '#4F9BD0', None) + path('M868 56 q12 -8 20 2 q-4 12 -14 10 q-8 6 -10 -4 Z M884 80 q14 -6 20 4 q-4 14 -14 14 q-8 -6 -6 -18 Z', '#DDE9E2', None) + path('M884 44 a30 30 0 0 1 0 60 a44 44 0 0 0 0 -60 Z', '#0B1320', None, extra='opacity=".55"')
    b += path(f'M0 {FLOOR - 8} q120 -16 260 2 q240 18 470 -4 q140 -12 270 6 V{h} H0 Z', SOIL, None)
    for x, y, w in ((90, 468, 60), (310, 482, 34), (640, 478, 46), (905, 466, 54)):
        b += f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .16:.0f}" fill="#6F7173"/><path d="M{x - w} {y} a{w} {w * .16:.0f} 0 0 1 {2 * w} 0" fill="none" stroke="#B9BABA" stroke-width="2"/>'
    return b


def quad(x, y, s):
    """Four small thrusters."""
    return path(f'M{f(x - 7)} {f(y)} H{f(x + 7)} M{f(x)} {f(y - 9)} V{f(y + 9)}', stroke=INK, w=2) + rect(x - 7, y - 7, 14, 14, PAPER, INK, 1.6, 2) + path(f'M{f(x - 3)} {f(y - 7)} l-4 -10 h14 l-4 10 Z M{f(x - 3)} {f(y + 7)} l-4 10 h14 l-4 -10 Z M{f(x + s * 7)} {f(y - 3)} l{s * 10} -4 v14 l{-s * 10} -4 Z', '#5E6B73', INK, 1.4)


def foot(x):
    return path(f'M{f(x - 27)} {f(FLOOR - 11)} q27 22 54 0 l-6 9 q-21 12 -42 0 Z', FOIL, INK, 1.8)


def front():
    """Seen from the front, the side with the ladder."""
    v = 'out'
    X, Y = lambda x: 500 + x * K, lambda z: FLOOR - z * K
    b = defs('la') + moon('la')
    # the legs left and right, then the lower part
    for s in (-1, 1):
        b += path(f'M{f(X(s * 2.1))} {f(Y(3))} L{f(X(s * 3.55))} {f(Y(1.42))}', stroke=INK, w=17) + path(f'M{f(X(s * 2.1))} {f(Y(3))} L{f(X(s * 3.55))} {f(Y(1.42))}', stroke=FOIL, w=13) + path(f'M{f(X(s * 2.05))} {f(Y(1.6))} L{f(X(s * 3.72))} {f(Y(1.22))}', stroke=INK, w=10) + path(f'M{f(X(s * 2.05))} {f(Y(1.6))} L{f(X(s * 3.72))} {f(Y(1.22))}', stroke=FOIL2, w=7)
        b += path(f'M{f(X(s * 3.45))} {f(Y(1.53))} L{f(X(s * 4.68))} {f(Y(.2))}', stroke=INK, w=12) + path(f'M{f(X(s * 3.45))} {f(Y(1.53))} L{f(X(s * 4.68))} {f(Y(.2))}', stroke=STEEL, w=8) + foot(X(s * 4.7)) + path(f'M{f(X(s * 5.1))} {f(Y(.1))} q{s * 40} 10 {s * 84} 2', stroke=INK, w=3)
    b += path(f'M{f(X(-.35))} {f(Y(1.6))} L{f(X(-.76))} {f(Y(.5))} H{f(X(.76))} L{f(X(.35))} {f(Y(1.6))} Z', '#8D6D52')
    b += path(f'M{f(X(-2.1))} {f(Y(1.5))} H{f(X(2.1))} V{f(Y(3.2))} H{f(X(-2.1))} Z', FOIL) + rect(X(-2.1), Y(3.2), 1.23 * K, 1.7 * K, FOIL2) + rect(X(.87), Y(3.2), 1.23 * K, 1.7 * K, FOIL2)
    for x0, x1 in ((-2.1, -.87), (-.87, .87), (.87, 2.1)):
        b += path(' '.join(f'M{f(X(x0 + (x1 - x0) * i / 5))} {f(Y(3.15))} l{4 if i % 2 else -5} {f(.8 * K)} l{-6 if i % 2 else 7} {f(.8 * K)}' for i in range(1, 5)), stroke='#7A5526', w=1.2, extra='opacity=".7"')
    b += rect(X(1.05), Y(2.95), 44, 72, '#C9CFD2', INK, 1.6, 2) + rect(X(1.05) + 6, Y(2.95) + 7, 32, 26, '#3E6A94', INK, 1, 2) + rect(X(1.05) + 6, Y(2.95) + 39, 32, 24, ORANGE, INK, 1, 2)
    # the upper part
    b += rect(X(-1.5), Y(3.42), 3 * K, .22 * K, '#3E4549')
    b += circ(X(-1.5), Y(4.2), .62 * K, '#D5D8D2') + circ(X(1.74), Y(4.2), .64 * K, '#D5D8D2') + path(f'M{f(X(-1.95))} {f(Y(4.75))} l22 -30 h20 M{f(X(1.95))} {f(Y(4.75))} l-22 -30 h-20', stroke=INK, w=2)
    b += path(f'M{f(X(-.95))} {f(Y(3.5))} V{f(Y(6.05))} H{f(X(.95))} V{f(Y(3.5))} Z', '#B9BEBA') + circ(X(0), Y(4.75), 1.17 * K, PAPER) + path(f'M{f(X(-.86))} {f(Y(5.5))} L{f(X(-1.1))} {f(Y(4.6))} L{f(X(-.7))} {f(Y(3.8))} H{f(X(.7))} L{f(X(1.1))} {f(Y(4.6))} L{f(X(.86))} {f(Y(5.5))} Z', '#D5D8D2', INK, 1.8)
    for s in (-1, 1):
        b += path(f'M{f(X(s * .2))} {f(Y(5.42))} H{f(X(s * .88))} L{f(X(s * .3))} {f(Y(4.86))} Z', '#16242F', INK, 1.6) + path(f'M{f(X(s * .34))} {f(Y(5.34))} L{f(X(s * .56))} {f(Y(5.34))}', stroke='#6FA9D6', w=3)
        b += path(f'M{f(X(s * 1.05))} {f(Y(5.05))} H{f(X(s * 1.85))}', stroke=INK, w=5) + path(f'M{f(X(s * 1.05))} {f(Y(5.05))} H{f(X(s * 1.85))}', stroke=STEEL, w=2.6) + quad(X(s * 1.95), Y(5.05), s) + path(f'M{f(X(s * .7))} {f(Y(6.0))} L{f(X(s * 1.0))} {f(Y(7.04))}', stroke=STEEL, w=2.4)
    b += rect(X(-.41), Y(4.66), .82 * K, .8 * K, '#8E9CA5', INK, 1.8, 3) + rect(X(.2), Y(4.32), 8, 9, INK, None, rx=2)
    b += path(f'M{f(X(-.62))} {f(Y(6.05))} L{f(X(-.46))} {f(Y(6.3))} V{f(Y(6.64))} H{f(X(.46))} V{f(Y(6.3))} L{f(X(.62))} {f(Y(6.05))} Z', '#8E9CA5')
    b += path(f'M{f(X(0))} {f(Y(5.92))} V{f(Y(6.25))}', stroke=STEEL, w=5) + circ(X(0), Y(6.32), .28 * K, FOIL) + circ(X(0), Y(6.32), 4, INK, None) + path(f'M{f(X(-.9))} {f(Y(5.85))} L{f(X(-1.4))} {f(Y(6.4))}', stroke=INK, w=5) + circ(X(-1.45), Y(6.5), .34 * K, PAPER) + circ(X(-1.45), Y(6.5), 5, INK, None)
    # the front leg with the ladder, and somebody next to it for the size
    b += path(f'M{f(X(0))} {f(Y(3))} V{f(Y(.2))}', stroke=INK, w=13) + path(f'M{f(X(0))} {f(Y(3))} V{f(Y(.2))}', stroke=FOIL, w=9) + rect(X(-.55), Y(3.2), 1.1 * K, 10, STEEL, INK, 1.6)
    b += path(f'M{f(X(-.27))} {f(Y(3.1))} V{f(Y(.8))} M{f(X(.27))} {f(Y(3.1))} V{f(Y(.8))} ' + ' '.join(f'M{f(X(-.27))} {f(Y(3 - i * .272))} H{f(X(.27))}' for i in range(9)), stroke=INK, w=5) + path(f'M{f(X(-.27))} {f(Y(3.1))} V{f(Y(.8))} M{f(X(.27))} {f(Y(3.1))} V{f(Y(.8))} ' + ' '.join(f'M{f(X(-.27))} {f(Y(3 - i * .272))} H{f(X(.27))}' for i in range(9)), stroke=PAPER, w=2.6) + foot(X(0))
    b += suit(X(-6.4), FLOOR + 6, 1.9 * K) + path(f'M930 {f(Y(0))} V{f(Y(7.04))} M922 {f(Y(0))} h16 M922 {f(Y(7.04))} h16', stroke=PAPER, w=1.8) + text(918, f_(Y(3.4)), '7 m', 17, PAPER, 'end')
    b += path(f'M{f(X(-4.7))} 484 H{f(X(4.7))} M{f(X(-4.7))} 477 v14 M{f(X(4.7))} 477 v14', stroke=PAPER, w=1.8) + rect(466, 473, 68, 22, SOIL, None) + text(500, 490, '9.4 m', 17, PAPER, 'middle')
    q = lambda x0, z0, x1, z1: [X(x0), Y(z1), (x1 - x0) * K, (z1 - z0) * K]
    S.spot(v, 1, q(-1.17, 3.58, 1.17, 5.92), (X(-3.1), Y(4.5)), (X(-1), Y(4.9)))
    S.spot(v, 2, q(-.88, 4.86, .88, 5.42), (X(-3.1), Y(5.6)), (X(-.7), Y(5.32)))
    S.spot(v, 3, q(-.41, 3.86, .41, 4.66), (X(0), Y(4.24)))
    S.spot(v, 4, q(-.55, .8, .55, 3.2), (X(1.5), Y(.9)), (X(.26), Y(1.4)))
    S.spot(v, 5, q(2.1, .2, 4.7, 3.1), (X(4.1), Y(2.4)), (X(3.3), Y(1.75)))
    S.spot(v, 6, q(-5.2, 0, -4.2, .35), (X(-4.7), Y(1.3)), (X(-4.7), Y(.2)))
    S.spot(v, 7, q(-.76, .5, .76, 1.6), (X(-1.7), Y(.8)), (X(-.55), Y(.85)))
    S.spot(v, 10, q(.93, 3.58, 2.2, 4.85), (X(3.1), Y(4.3)), (X(2), Y(4.2)))
    S.spot(v, 11, q(1.75, 4.7, 2.4, 5.4), (X(3.1), Y(5.3)), (X(2.15), Y(5.05)))
    S.spot(v, 12, q(-.62, 6.05, .62, 6.66), (X(1.5), Y(7)), (X(.4), Y(6.5)))
    S.spot(v, 13, q(-1.8, 6.1, -1.1, 6.85), (X(-2.8), Y(6.8)), (X(-1.7), Y(6.5)))
    S.spot(v, 14, q(-2.1, 1.5, -.87, 3.2), (X(-1.5), Y(2.35)))
    S.spot(v, 15, q(1.05, 1.7, 1.82, 2.95), (X(1.43), Y(2.35)))
    S.svg(v, 500, b)


f_ = lambda v: round(v, 1)


def suit(x, y, h, c=PAPER):
    """Somebody in a space suit; x the middle, y the soles, h the height."""
    k = h / 100
    return (f'<g transform="translate({f(x)} {f(y)}) scale({k:.3f})">' + rect(-23, -80, 12, 42, '#C9CFD2', INK, 2, 3) + path('M-7 -40 L-9 -6 M8 -40 L11 -6', stroke=INK, w=19, extra='stroke-linecap="round"') + path('M-7 -40 L-9 -6 M8 -40 L11 -6', stroke=c, w=15, extra='stroke-linecap="round"')
            + rect(-15, -78, 30, 42, c, INK, 2, 9) + path('M10 -70 L25 -52 L22 -40', stroke=INK, w=13, extra='stroke-linecap="round" stroke-linejoin="round"') + path('M10 -70 L25 -52 L22 -40', stroke=c, w=9, extra='stroke-linecap="round" stroke-linejoin="round"') + rect(-6, -66, 15, 11, '#8E9CA5', INK, 1.4, 2) + circ(1, -89, 13, c, INK, 2) + path('M2 -99 a10 10 0 0 1 11 10 a10 9 0 0 1 -11 8 Z', '#D9A24A', INK, 1.6) + '</g>')


def cut():
    """From its right side, cut open; the front is on the right."""
    v = 'cut'
    X, Y = lambda y: 480 + y * K, lambda z: FLOOR - z * K
    b = defs('lc') + moon('lc')
    for s in (-1, 1):
        b += path(f'M{f(X(s * 2.1))} {f(Y(3))} L{f(X(s * 3.55))} {f(Y(1.42))}', stroke=INK, w=17) + path(f'M{f(X(s * 2.1))} {f(Y(3))} L{f(X(s * 3.55))} {f(Y(1.42))}', stroke=FOIL, w=13) + path(f'M{f(X(s * 2.05))} {f(Y(1.6))} L{f(X(s * 3.72))} {f(Y(1.22))}', stroke=INK, w=10) + path(f'M{f(X(s * 2.05))} {f(Y(1.6))} L{f(X(s * 3.72))} {f(Y(1.22))}', stroke=FOIL2, w=7)
        b += path(f'M{f(X(s * 3.45))} {f(Y(1.53))} L{f(X(s * 4.68))} {f(Y(.2))}', stroke=INK, w=12) + path(f'M{f(X(s * 3.45))} {f(Y(1.53))} L{f(X(s * 4.68))} {f(Y(.2))}', stroke=STEEL, w=8) + foot(X(s * 4.7))
    b += path(f'M{f(X(-5.1))} {f(Y(.1))} q-40 10 -84 2', stroke=INK, w=3)
    b += path(f'M{f(X(2.1))} {f(Y(3.2))} H{f(X(2.98))} L{f(X(4.34))} {f(Y(.86))}', stroke=INK, w=6, extra='stroke-linejoin="round"') + path(f'M{f(X(2.1))} {f(Y(3.2))} H{f(X(2.98))} L{f(X(4.34))} {f(Y(.86))}', stroke=PAPER, w=3, extra='stroke-linejoin="round"') + path(' '.join(f'M{f(X(2.9 + i * .168))} {f(Y(3.02 - i * .28))} l12 7' for i in range(9)), stroke=PAPER, w=3) + path(f'M{f(X(2.1))} {f(Y(3.7))} H{f(X(2.9))} V{f(Y(3.2))}', stroke=STEEL, w=2.6)
    # the lower part: tanks left and right of the engine
    b += rect(X(-2.1), Y(3.2), 4.2 * K, 1.7 * K, '#1C2B3A') + path(f'M{f(X(-2.1))} {f(Y(3.2))} V{f(Y(1.5))} H{f(X(-.5))} M{f(X(.5))} {f(Y(1.5))} H{f(X(2.1))} V{f(Y(3.2))}', stroke=FOIL, w=7) + rect(X(-2.1), Y(3.27), 4.2 * K, 9, STEEL, INK, 1.4)
    for y0, c in ((-1.88, '#6FA9D6'), (.72, '#6FA9D6')):
        b += rect(X(y0), Y(3.04), 1.16 * K, 1.42 * K, c, INK, 2, 24) + path(f'M{f(X(y0) + 12)} {f(Y(2.75))} V{f(Y(2))}', stroke=PAPER, w=4, extra='opacity=".5" stroke-linecap="round"')
    b += rect(X(-.62), Y(3.04), 1.24 * K, .5 * K, '#E3A95B', INK, 2, 12)
    b += path(f'M{f(X(-.22))} {f(Y(2.48))} H{f(X(.22))} L{f(X(.25))} {f(Y(2.15))} L{f(X(.15))} {f(Y(1.85))} L{f(X(.45))} {f(Y(1.4))} L{f(X(.76))} {f(Y(.5))} H{f(X(-.76))} L{f(X(-.45))} {f(Y(1.4))} L{f(X(-.15))} {f(Y(1.85))} L{f(X(-.25))} {f(Y(2.15))} Z', '#8D6D52') + path(f'M{f(X(-.62))} {f(Y(.56))} H{f(X(.62))} L{f(X(.36))} {f(Y(1.36))} L{f(X(.08))} {f(Y(1.8))} H{f(X(-.08))} L{f(X(-.36))} {f(Y(1.36))} Z', '#3A2C22', None)
    # the upper part
    b += rect(X(-2.15), Y(5.5), .78 * K, 1.95 * K, '#3E4549', INK, 2, 4) + ''.join(rect(X(-2.05), Y(5.35 - i * .6), .56 * K, .45 * K, c, INK, 1, 2) for i, c in enumerate(('#8FA9B8', '#C9D8C8', '#8FA9B8')))
    b += path(f'M{f(X(-1.38))} {f(Y(3.45))} V{f(Y(6.05))} H{f(X(.1))} L{f(X(.1))} {f(Y(5.92))} H{f(X(1.55))} L{f(X(1.95))} {f(Y(5.55))} L{f(X(1.95))} {f(Y(3.95))} L{f(X(1.6))} {f(Y(3.45))} Z', PAPER) + path(f'M{f(X(-1.28))} {f(Y(3.57))} V{f(Y(5.93))} H{f(X(0))} L{f(X(.1))} {f(Y(5.8))} H{f(X(1.5))} L{f(X(1.84))} {f(Y(5.48))} V{f(Y(4))} L{f(X(1.54))} {f(Y(3.57))} Z', '#27435A', INK, 1.2)
    b += path(f'M{f(X(1.84))} {f(Y(5.45))} L{f(X(1.95))} {f(Y(5.45))} V{f(Y(4.9))} H{f(X(1.84))} Z', '#8FD0F2', INK, 1.4) + path(f'M{f(X(1.9))} {f(Y(4.62))} V{f(Y(3.98))}', stroke='#8E9CA5', w=9) + path(f'M{f(X(1.9))} {f(Y(5.2))} L{f(X(4.9))} {f(Y(3.4))} M{f(X(1.9))} {f(Y(5))} L{f(X(3.6))} {f(Y(2.6))}', stroke='#8FD0F2', w=2, extra='stroke-dasharray="5 7" opacity=".7"')
    b += circ(X(-.62), Y(4.25), .55 * K, '#E3A95B', INK, 2, 'opacity=".55"') + path(f'M{f(X(-.8))} {f(Y(4.62))} H{f(X(-.4))} L{f(X(-.44))} {f(Y(4))} L{f(X(-.24))} {f(Y(3.3))} H{f(X(-.96))} L{f(X(-.76))} {f(Y(4))} Z', ORANGE)
    b += path(f'M{f(X(-1.12))} {f(Y(6.05))} L{f(X(-1))} {f(Y(6.3))} V{f(Y(6.64))} H{f(X(-.1))} V{f(Y(6.3))} L{f(X(.02))} {f(Y(6.05))} Z', '#8E9CA5') + rect(X(-.95), Y(6.56), .8 * K, .5 * K, '#27435A', INK, 1)
    b += suit(X(.85), Y(3.6), 1.82 * K) + path(f'M{f(X(1.62))} {f(Y(3.7))} V{f(Y(4.75))} L{f(X(1.42))} {f(Y(4.85))}', stroke='#8E9CA5', w=7, extra='stroke-linejoin="round"') + circ(X(1.42), Y(4.85), 4, '#7BD88F') + path(f'M{f(X(.72))} {f(Y(5.75))} L{f(X(.72))} {f(Y(4.7))}', stroke=ORANGE, w=2.6)
    b += path(f'M{f(X(1.3))} {f(Y(5.9))} L{f(X(1.78))} {f(Y(6.46))}', stroke=STEEL, w=5) + path(f'M{f(X(1.62))} {f(Y(6.62))} q22 -8 14 -36 Z', FOIL) + path(f'M{f(X(.4))} {f(Y(5.95))} L{f(X(.68))} {f(Y(6.72))}', stroke=STEEL, w=4) + path(f'M{f(X(.5))} {f(Y(6.85))} q26 -8 12 -42 Z', PAPER) + path(f'M{f(X(-1.3))} {f(Y(6.0))} L{f(X(-1.6))} {f(Y(7.04))}', stroke=STEEL, w=2.4)
    b += path(f'M{f(X(-1.4))} {f(Y(5.05))} H{f(X(-2.45))}', stroke=STEEL, w=4) + quad(X(-2.5), Y(5.75), -1) + path(f'M{f(X(-2.5))} {f(Y(5.6))} V{f(Y(5.05))}', stroke=STEEL, w=4)
    # what flies home again, and what stays
    b += path(f'M60 {f(Y(3.32))} H{f(X(-2.5))}', stroke='#7BD88F', w=2, extra='stroke-dasharray="7 6"') + text(60, f_(Y(3.32) - 12), 'This part flies up again', 16, '#7BD88F') + text(60, f_(Y(3.32) + 26), 'This part stays there', 16, PAPER)
    q = lambda y0, z0, y1, z1: [X(y0), Y(z1), (y1 - y0) * K, (z1 - z0) * K]
    S.spot(v, 1, q(-1.38, 3.45, 1.95, 6.05), (X(.2), Y(7.1)), (X(.28), Y(5.6)))
    S.spot(v, 2, q(1.8, 4.9, 2, 5.45), (X(3), Y(5.9)), (X(1.95), Y(5.3)))
    S.spot(v, 3, q(1.78, 3.98, 2, 4.62), (X(3), Y(4.5)), (X(1.95), Y(4.25)))
    S.spot(v, 4, q(2.1, .86, 4.4, 3.7), (X(4.4), Y(2.3)), (X(3.6), Y(2.1)))
    S.spot(v, 5, q(-4.7, .2, -2.1, 3.1), (X(-4), Y(2.1)), (X(-3.4), Y(1.7)))
    S.spot(v, 6, q(-5.2, 0, -4.2, .35), (X(-5.4), Y(1.1)), (X(-4.8), Y(.2)))
    S.spot(v, 7, q(-.76, .5, .76, 2.4), (X(1.4), Y(.9)), (X(.5), Y(1.0)))
    S.spot(v, 8, q(-1.88, 1.62, 1.88, 3.04), (X(-1.3), Y(2.3)))
    S.spot(v, 9, q(-.96, 3.3, -.24, 4.62), (X(-.6), Y(3.85)))
    S.spot(v, 10, q(-1.17, 3.7, -.07, 4.8), (X(-3.2), Y(4.4)), (X(-1.05), Y(4.45)))
    S.spot(v, 12, q(-1.12, 6.05, .02, 6.66), (X(-.55), Y(6.32)))
    S.spot(v, 13, q(1.3, 5.9, 2, 6.7), (X(2.8), Y(6.9)), (X(1.75), Y(6.4)))
    S.spot(v, 16, q(.5, 3.6, 1.3, 5.4), (X(.72), Y(4.35)))
    S.svg(v, 500, b)


front()
cut()
S.publish(T, group='craft', label='Moon lander', title='Apollo Moon lander', kicker='United States, 1969 to 1972',
          intro='The first craft for people that was made only for space. It never had to fly through air, so it could look like this: thin walls, crooked and on four legs. Six of them brought two people each to the Moon and back up again. In the exercise “Land on the Moon” you fly it.',
          facts=[('Height', '7 m'), ('Width, from foot to foot', '9.4 m'), ('Weight with fuel', '15.1 t'), ('Weight on the Moon, tanks almost empty', 'like 1.2 t on the Earth'), ('Crew', '2 people'), ('Descent engine', '45 kN'), ('Ascent engine', '16 kN'), ('First landing', '20 July 1969'), ('Landings', '6')], story='history/apollo11',
          sources=[('NASA: Apollo 11 lunar module', 'https://nssdc.gsfc.nasa.gov/nmc/spacecraft/display.action?id=1969-059C'), ('Wikipedia: Apollo Lunar Module', 'https://en.wikipedia.org/wiki/Apollo_Lunar_Module'), ('Wikipedia: Descent propulsion system', 'https://en.wikipedia.org/wiki/Descent_propulsion_system'), ('NASA: Apollo 11, one small step', 'https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.step.html'), ('NASA: how the lunar module was built (PDF)', 'https://ntrs.nasa.gov/api/citations/19730010174/downloads/19730010174.pdf')])
