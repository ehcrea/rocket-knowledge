"""The Saturn V of the Apollo flights: four drawings, its numbered parts and its facts.

    python3 tools/drawings/saturn.py
"""
from rocketkit import *

T = {
    1: ('Escape tower', 'A small rocket of its own. In an emergency it would have pulled the cabin with the crew away from the big one. It was never needed, and was dropped soon after the second stage had started.'),
    2: ('Command module', 'The cabin for three astronauts, and the only part of the whole rocket that came back to Earth.'),
    3: ('Service module', 'Carried air, water, electricity and an engine for the flight to the Moon and back.'),
    4: ('Moon lander', 'Folded away behind the panels of the adapter. Two of the three astronauts landed with it. It never flew in air, so it did not need a smooth shape.'),
    5: ('Adapter', 'A cone that joined the wide rocket to the narrower spacecraft and protected the Moon lander. On the way to the Moon its four panels were thrown off.'),
    6: ('Instrument unit', 'A ring less than 1 m high with the computer and the gyroscopes that steered the whole rocket.'),
    7: ('Third-stage hydrogen tank', 'Liquid hydrogen at about −253 °C. It gives the fastest gas, but it is so light that it needs a large tank.'),
    8: ('Third-stage oxygen tank', 'It shares one insulated wall with the hydrogen tank above it. Oxygen is about 70 degrees warmer than hydrogen, and yet it is −183 °C.'),
    9: ('Third-stage engine', 'One engine that ran twice: first to reach an orbit around the Earth, and then, some hours later, to leave for the Moon.'),
    10: ('Upper interstage', 'Joins the second stage to the narrower third one and covers its engine.'),
    11: ('Second-stage hydrogen tank', 'Holds a thousand cubic metres of liquid hydrogen, enough to fill a small swimming pool three times over.'),
    12: ('Second-stage oxygen tank', 'A flat, wide tank under the hydrogen, again with one shared wall between them. That saved several tonnes and made the rocket shorter.'),
    13: ('Second-stage engines', 'Five hydrogen engines, together about 4,400 kN. They burned for about six minutes.'),
    14: ('Lower interstage', 'A ring between the first and the second stage. It dropped away by itself, a little later than the first stage, so that it could not hit the engines.'),
    15: ('First-stage oxygen tank', 'The largest tank of the rocket, with about 1,200 cubic metres of liquid oxygen. It was emptied in two and a half minutes.'),
    16: ('Wall between the tanks', 'A ring of ribbed metal between two separate tanks. The ribs keep the thin wall from buckling under the weight above.'),
    17: ('First-stage fuel tank', 'About 800 cubic metres of kerosene. Kerosene takes little room, which suits the first and heaviest stage.'),
    18: ('Oxygen pipes', 'Five pipes, one for each engine, straight through the fuel tank.'),
    19: ('Slosh rings', 'Rings on the inside of the wall that calm the liquid, so that it does not swing from side to side.'),
    20: ('Thrust structure', 'The heaviest part of the empty stage. It spread the push of five engines over the wall of the tank.'),
    21: ('First-stage engines', 'Five F-1 engines, together about 34,000 kN. The middle one stood still, and the four outer ones could turn to steer the rocket.'),
    22: ('Fins', 'Four small fins that helped to keep the rocket straight in the air. If the engines had failed, they would have given the crew a little more time to escape.'),
    23: ('Engine covers', 'Smooth cones that led the air around the outer engines.'),
}
S = Sheets('saturn')
R1, R3, RS = 5.05, 3.3, 1.95
WHEEL = [(3.5, R1), (42.1, R1)]


def tower(B, a=101.5):
    o = B.turned([(a, .6), (a + 3.1, .33)], 'none', '#C9CDCA', 1.2) + path(' '.join(f'M{f(B.X(a + i * .62))} {f(B.Y(s * (.6 - i * .054)))} L{f(B.X(a + i * .62 + .62))} {f(B.Y(-s * (.55 - i * .054)))}' for i in range(5) for s in (1, -1)), stroke='#C9CDCA', w=1)
    return o + B.turned([(a + 3.1, .5), (a + 3.7, .33), (a + 8.1, .33), (a + 9.1, 0)], B.g('wh'), w=1)


def outside_first(B):
    o = B.motor(0, 3.6, 1.8, 3.3) + B.motor(0, 3.6, 1.8, -3.3) + B.motor(0, 3.6, 1.8, 0)
    for s in (1, -1):
        o += B.flat([(3, s * 4.9), (3, s * 9), (5, s * 8.6), (9, s * 5)], '#C3C8C8', w=1.1) + B.flat([(1.6, s * 5.7), (9.6, s * 5.05), (1.6, s * 3.2)], B.g('wh'), w=1.1)
    o += B.turned([(3.4, R1), (42.1, R1)], B.g('wh')) + B.flat([(1.6, 1.3), (9.6, .05), (9.6, -.05), (1.6, -1.3)], '#DDDDD6', w=1.1)
    o += rect(B.X(18.6), B.Y(R1), 4 * B.s, 2 * R1 * B.s, '#1D2831', extra='opacity=".92"') + path(' '.join(f'M{f(B.X(18.6))} {f(B.Y(y))} H{f(B.X(22.6))}' for y in (-4, -2.6, -1.3, 0, 1.3, 2.6, 4)), stroke='#5C6B75', w=.8)
    o += rect(B.X(9.6), B.Y(R1), 9 * B.s, R1 * B.s * .75, '#1D2831', None, extra='opacity=".9"')
    return o + B.seams([9.6, 14, 27, 31, 35, 39.2], R1)


def outside_second(B, ring=True):
    o = B.turned([(42.1 if ring else 47.7, R1), (67, R1)], B.g('wh'))
    if ring:
        o += rect(B.X(42.1), B.Y(R1), 5.6 * B.s, 2 * R1 * B.s, '#1D2831', extra='opacity=".88"')
    return o + B.seams([47.7, 52, 58.5, 65], R1)


def outside_third(B, ring=True):
    o = (B.turned([(67, R1), (72.7, R3)], '#2A3640') if ring else '') + B.turned([(72.7, R3), (84.9, R3)], B.g('wh')) + rect(B.X(72.7), B.Y(R3), 1.8 * B.s, 2 * R3 * B.s, '#1D2831', extra='opacity=".88"')
    return o + B.seams([76.7, 83.6], R3) + B.turned([(84.9, R3), (85.8, R3)], '#1D2831', w=1)


def craft(B, cone=True, sm=True, cm=True, tw=True):
    o = ''
    if cone:
        o += B.turned([(85.8, R3), (94.3, RS)], B.g('wh')) + path(f'M{f(B.X(85.8))} {f(B.Y(0))} H{f(B.X(94.3))} M{f(B.X(88.2))} {f(B.Y(2.92))} V{f(B.Y(-2.92))}', stroke='#8E999E', w=.8)
    if sm:
        o += B.turned([(94.3, RS), (98.3, RS)], B.g('mt')) + B.seams([95.4, 97.6], RS, '#59666F')
    if cm:
        o += B.turned([(98.3, RS), (98.7, RS), (101.3, .55), (101.5, .5)], B.g('wh'))
    return o + (tower(B) if tw else '')


def outside():
    v, B = 'out', Body(8.35, 40, 150, 'so')
    X, Y = B.X, B.Y
    b = defs('so') + hall('so', 268) + '<ellipse cx="450" cy="284" rx="430" ry="8" fill="#141B27" opacity=".5"/>'
    for m, r in ((13, R1), (36, R1), (56, R1), (79, R3), (96, RS)):
        b += path(f'M{f(X(m) - 16)} 286 L{f(X(m) - 11)} {f(Y(-r * .6))} H{f(X(m) + 11)} L{f(X(m) + 16)} 286 Z', '#39465A')
    b += outside_first(B) + outside_second(B) + outside_third(B) + craft(B)
    b += person(968, 316, 1.75 * 8.35) + person(950, 314, 1.7 * 8.35, '#6FA0D8')
    k = 8.35
    S.spot(v, 1, [X(101.5), 150 - 6, 9.1 * k, 12], (X(107), 92), (X(107), 150))
    S.spot(v, 2, [X(98.3), 150 - 17, 3.2 * k, 34], (X(100), 212), (X(99.6), 158))
    S.spot(v, 3, [X(94.3), 150 - 17, 4 * k, 34], (X(96.3), 88), (X(96.3), 140))
    S.spot(v, 5, [X(85.8), 150 - 28, 8.5 * k, 56], (X(90.2), 150))
    S.spot(v, 6, [X(84.9), 150 - 28, .9 * k, 56], (X(85.35), 82), (X(85.35), 130))
    S.spot(v, 7, [X(76.7), 150 - 28, 7.2 * k, 56], (X(80.4), 150))
    S.spot(v, 10, [X(67), 150 - 43, 5.7 * k, 86], (X(70), 150))
    S.spot(v, 11, [X(52), 150 - 43, 13 * k, 86], (X(58.6), 150))
    S.spot(v, 14, [X(42.1), 150 - 43, 5.6 * k, 86], (X(44.9), 150))
    S.spot(v, 15, [X(22.7), 150 - 43, 16.3 * k, 86], (X(31), 150))
    S.spot(v, 16, [X(18.6), 150 - 43, 4 * k, 86], (X(20.6), 172))
    S.spot(v, 17, [X(9.6), 150 - 43, 9 * k, 86], (X(14), 172))
    S.spot(v, 21, [X(0), 150 - 43, 3.6 * k, 86], (20, 218), (X(1), 178))
    S.spot(v, 22, [X(3), 150 - 76, 6 * k, 34], (X(1), 60), (X(4.6), 86))
    S.spot(v, 23, [X(1.6), 150 - 48, 8 * k, 22], (X(12), 78), (X(6), 108))
    S.svg(v, 340, b)


def cut():
    v = 'cut'
    L, U = Body(14.1, 22, 322, 'sc'), Body(14.1, -594, 104, 'sc')
    b = defs('sc') + plan_grid('sc')
    b += text(24, 40, 'Third stage and spacecraft', 15, '#E9C9A8') + text(170, 238, 'First and second stage', 15, '#E9C9A8')
    HY = '#C9A8E8'
    b += '<defs>' + shade('schy', [(0, '#B48FD8'), (.3, '#DCC6F2'), (1, '#9F79C6')]) + '</defs>'
    for i, (c, n) in enumerate(((LOX, 'Liquid oxygen'), (FUEL, 'Kerosene'), (HY, 'Liquid hydrogen'))):
        b += rect(24, 64 + i * 26, 15, 15, c, PAPER, 1, 3) + text(48, 77 + i * 26, n, 15, PAPER)
    X, Y, k = L.X, L.Y, 14.1
    for s in (1, -1):
        b += L.flat([(3, s * 4.9), (3, s * 7.8), (5, s * 7.5), (9, s * 5)], '#C3C8C8', w=1.1) + L.flat([(1.6, s * 5.6), (9.6, s * 5.05), (1.6, s * 3.2)], L.g('wh'), w=1.1)
    for y in (3.3, 0, -3.3):
        b += L.motor(0, 5.6, 1.8, y, True)
    b += L.turned([(4, R1), (42.1, R1)], L.g('wh')) + rect(X(4.2), Y(4.85), 37.7 * k, 9.7 * k, '#152534', '#0B1722', 1)
    for y in (3.3, 0, -3.3):
        b += L.motor(0, 5.6, 1.8, y, True)
    b += path(f'M{f(X(9.2))} {f(Y(4.7))} L{f(X(5.9))} {f(Y(3.3))} L{f(X(9.2))} {f(Y(1.6))} L{f(X(5.9))} {f(Y(0))} L{f(X(9.2))} {f(Y(-1.6))} L{f(X(5.9))} {f(Y(-3.3))} L{f(X(9.2))} {f(Y(-4.7))}', stroke=STEEL, w=4)
    b += L.tank(10.2, 17.8, 4.75, 'fu', bow=.65, level=.95) + L.tank(23.6, 38.2, 4.75, 'lx', bow=.65, level=.96)
    for y in (3.3, 0, -3.3):
        b += rect(X(5.6), Y(y + .22), 17.6 * k, .44 * k, L.g('mt'), sw=1)
    for m in (11.5, 13.6, 15.7, 25.5, 28.5, 31.5, 34.5):
        for s in (1, -1):
            b += path(f'M{f(X(m))} {f(Y(s * 4.72))} v{f(s * 8)}', stroke='#4A5A66', w=3)
    # second stage
    b += L.turned([(42.1, R1), (67, R1)], L.g('wh')) + rect(X(42.3), Y(4.85), 24.5 * k, 9.7 * k, '#152534', '#0B1722', 1)
    for y in (2.7, 0, -2.7):
        b += L.motor(44.4, 3.5, 1, y, True, 'mt')
    b += L.tank(48.6, 51.6, 4.75, 'lx', bow=.55, level=1, bow1=.8)
    b += f'<g>{L.tank(51.9, 65, 4.75, "hy", bow=-.8, level=.96, bow1=.5)}</g>'
    b += path(f'M{f(X(42.1))} {f(Y(R1))} V{f(Y(-R1))} M{f(X(47.7))} {f(Y(R1))} V{f(Y(-R1))}', stroke=ORANGE, w=2.6, extra='stroke-dasharray="6 5"')
    # third stage
    X, Y = U.X, U.Y
    b += U.turned([(67, R1), (72.7, R3), (84.9, R3)], U.g('wh')) + U.turned([(67.2, 4.85), (72.8, 3.12), (84.7, 3.12)], '#152534', '#0B1722', 1)
    b += U.motor(70, 3.5, 1, 0, True, 'mt') + U.tank(74.6, 76.2, 3.05, 'lx', bow=.5, level=1, bow1=.55) + U.tank(76.5, 83.3, 3.05, 'hy', bow=-.55, level=.95, bow1=.35)
    b += path(f'M{f(X(72.7))} {f(Y(R3))} V{f(Y(-R3))}', stroke=ORANGE, w=2.6, extra='stroke-dasharray="6 5"')
    b += U.turned([(84.9, R3), (85.8, R3)], '#7FD08A', w=1.1) + rect(X(84.9), Y(2.4), .9 * k, 4.8 * k, '#152534', None)
    # adapter with the Moon lander
    b += U.turned([(85.8, R3), (94.3, RS)], U.g('wh')) + U.turned([(86, 3.1), (94.2, 1.78)], '#152534', '#0B1722', 1)
    for s in (1, -1):
        b += path(f'M{f(X(89.2))} {f(Y(s * 1.5))} L{f(X(87.2))} {f(Y(s * 2.5))} L{f(X(86.4))} {f(Y(s * 1.6))}', stroke='#D9B25A', w=2.4)
    b += rect(X(87.3), Y(1.75), 2 * k, 3.5 * k, '#D9B25A', rx=2) + U.flat([(89.3, 1.3), (90.2, 1.6), (91.4, .9), (91.4, -.9), (90.2, -1.6), (89.3, -1.3)], '#D5D8D4') + U.bell(86.4, 87.3, .2, .5, U.g('mt'))
    b += U.bell(92, 94.2, .35, 1, U.g('mt'))
    b += craft(U, False, True, False) + rect(X(94.7), Y(1.6), 3.2 * k, 3.2 * k, '#2D4152', sw=1) + ''.join(circ(X(m), Y(y), 7, c, sw=1) for m, y, c in ((95.6, .8, LOX), (97, .8, HY), (95.6, -.8, FUEL), (97, -.8, HELIUM)))
    b += U.turned([(98.3, RS), (98.7, RS), (101.3, .55), (101.5, .5)], U.g('wh')) + U.turned([(98.7, 1.65), (100.9, .55)], '#2D4152', w=1)
    for y in (.85, 0, -.85):
        b += path(f'M{f(X(98.95))} {f(Y(y + .3))} L{f(X(99.05))} {f(Y(y - .3))} h7', stroke='#F08A3C', w=3)
    X, Y = L.X, L.Y
    S.spot(v, 15, [X(22.8), 322 - 71, 16.2 * k, 142], (X(31), 322))
    S.spot(v, 16, [X(18.3), 322 - 71, 4.6 * k, 142], (X(20.8), 290))
    S.spot(v, 17, [X(9.6), 322 - 71, 9 * k, 142], (X(14.2), 300))
    S.spot(v, 18, [X(6), 322 - 6, 17.2 * k, 12], (X(17), 322))
    S.spot(v, 19, [X(25.2), 322 + 58, 9.6 * k, 12], (X(28.5), 420), (X(28.5), 384))
    S.spot(v, 20, [X(5.8), 322 - 71, 3.6 * k, 142], (X(8), 236), (X(7.6), 272))
    S.spot(v, 21, [X(-.1), 322 - 72, 5.7 * k, 144], (X(1.6), 322))
    S.spot(v, 22, [X(3), 322 - 111, 6 * k, 40], (30, 214 + 48), (X(3.8), 322 - 92))
    S.spot(v, 23, [X(1.6), 322 + 50, 8 * k, 30], (X(8), 424), (X(6), 392))
    S.spot(v, 14, [X(42.1), 322 - 71, 5.6 * k, 142], (X(43.4), 276))
    S.spot(v, 13, [X(44.3), 322 - 53, 3.7 * k, 106], (X(46.2), 322))
    S.spot(v, 12, [X(47.9), 322 - 68, 5.4 * k, 136], (X(50.6), 322))
    S.spot(v, 11, [X(52), 322 - 68, 14 * k, 136], (X(59), 322))
    X, Y = U.X, U.Y
    S.spot(v, 10, [X(67), 104 - 71, 5.7 * k, 142], (X(69), 72))
    S.spot(v, 9, [X(69.9), 104 - 15, 3.8 * k, 30], (X(72.2), 104))
    S.spot(v, 8, [X(74), 104 - 44, 3.2 * k, 88], (X(75.4), 82))
    S.spot(v, 7, [X(76.6), 104 - 44, 7.4 * k, 88], (X(80.4), 104))
    S.spot(v, 6, [X(84.9), 104 - 47, .9 * k, 94], (X(85.35), 178), (X(85.35), 142))
    S.spot(v, 4, [X(86.3), 104 - 36, 5.2 * k, 72], (X(88.4), 104))
    S.spot(v, 5, [X(85.8), 104 - 47, 8.5 * k, 94], (X(91.4), 40), (X(91.4), 104 - 32))
    S.spot(v, 3, [X(94.3), 104 - 28, 4 * k, 56], (X(96.3), 104))
    S.spot(v, 2, [X(98.3), 104 - 28, 3.2 * k, 56], (X(100), 50), (X(99.7), 94))
    S.spot(v, 1, [X(101.5), 104 - 9, 9.1 * k, 18], (X(107.4), 146), (X(107), 104))
    S.svg(v, 440, b)


def base():
    v, cx, cy, s = 'base', 500, 220, 22
    b = '<defs><radialGradient id="sbn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#120E0C"/><stop offset=".3" stop-color="#2A1F19"/><stop offset=".36" stop-color="#5A4A40"/><stop offset=".9" stop-color="#B9AFA6"/><stop offset="1" stop-color="#5F5650"/></radialGradient></defs>' + defs('sb') + plan_grid('sb')
    for a in range(45, 360, 90):
        b += f'<g transform="rotate({a} {cx} {cy})">' + rect(cx - 3.5, cy - 9.4 * s, 7, 4.4 * s, '#C3C8C8') + path(f'M{f(cx - 2.5 * s)} {f(cy - 4.3 * s)} Q{f(cx - 2.2 * s)} {f(cy - 6.9 * s)} {cx} {f(cy - 6.9 * s)} Q{f(cx + 2.2 * s)} {f(cy - 6.9 * s)} {f(cx + 2.5 * s)} {f(cy - 4.3 * s)} Z', '#DDDDD6') + '</g>'
    b += circ(cx, cy, R1 * s, '#E7E5DD', sw=2) + circ(cx, cy, 4.8 * s, '#4B5560', sw=1.5)
    E = [(cx, cy)] + [(cx + 4.62 * s * math.cos(math.radians(a)), cy + 4.62 * s * math.sin(math.radians(a))) for a in range(45, 360, 90)]
    for x, y in E:
        b += circ(x, y, 1.8 * s, 'url(#sbn)', sw=1.6) + circ(x, y, .5 * s, '#080606', '#B9AFA6', 1)
    # a person standing at the edge of one engine, to the same scale
    b += person(790, 320, 1.75 * s) + circ(850, 320 - 1.8 * s, 1.8 * s, 'url(#sbn)', sw=1.6) + text(820, 350, 'One engine is 3.7 m wide', 15, PAPER, 'middle')
    S.spot(v, 21, [cx - 5.2 * s, cy - 5.2 * s, 10.4 * s, 10.4 * s], E[0])
    q = math.sqrt(.5)
    S.spot(v, 22, [cx - 9.4 * s * q - 4, cy - 9.4 * s * q - 4, 46, 46], (cx - 9 * s * q - 40, cy - 9 * s * q + 30), (cx - 8.2 * s * q, cy - 8.2 * s * q))
    S.spot(v, 23, [cx + 5.3 * s * q, cy - 7.2 * s * q, 42, 42], (cx + 190, cy - 110), (cx + 6.65 * s * q, cy - 6.65 * s * q))
    S.spot(v, 20, [cx - 4.8 * s, cy - 4.8 * s, 9.6 * s, 9.6 * s], (cx - 190, cy + 24), (cx - 4 * s, cy))
    S.svg(v, 440, b)


def apart():
    v, s, y = 'apart', 6.3, 140
    b = defs('sa') + space('sa')
    at = lambda gap: Body(s, 34 + gap, y, 'sa')
    A, I, C, J, D, M, N, O, Q = at(0), at(22), at(52), at(74), at(104), at(134), at(148), at(158), at(176)
    b += outside_first(A)
    b += I.turned([(42.1, R1), (47.7, R1)], '#2A3640') + rect(I.X(47.3), I.Y(R1), 3, 2 * R1 * s, '#5C6B75', None)
    for yy in (2.7, 0, -2.7):
        b += C.motor(44.4, 3.5, 1, yy, False, 'mt')
    b += outside_second(C, False)
    b += J.turned([(67, R1), (72.7, R3)], '#2A3640')
    b += D.motor(69.3, 3.5, 1, 0, False, 'mt') + outside_third(D, False)
    for sg in (1, -1):  # the panels of the adapter swing away
        b += f'<g transform="rotate({-sg * 24} {f(M.X(86))} {f(M.Y(sg * R3))})">' + M.flat([(85.8, sg * R3), (94.3, sg * RS), (94.3, sg * .5), (85.8, sg * 1.2)], M.g('wh')) + '</g>'
    b += M.turned([(87.2, 1.6), (89.2, 1.6), (89.3, 1.2), (90.4, 1.4), (91.4, .8)], '#D9B25A', w=1.1)
    b += N.bell(92, 94.3, .35, 1, N.g('mt')) + craft(N, False, True, True, False) + tower(Q)
    k = R1 * s
    b += text(A.X(21), 236, 'First stage', 15, PAPER, 'middle') + text(C.X(57), 236, 'Second stage', 15, PAPER, 'middle') + text(D.X(78.5), 236, 'Third stage', 15, PAPER, 'middle') + text(N.X(96), 236, 'Spacecraft', 15, PAPER, 'middle')
    S.spot(v, 15, [A.X(22.7), y - k, 16.3 * s, 2 * k], (A.X(31), y))
    S.spot(v, 16, [A.X(18.6), y - k, 4 * s, 2 * k], (A.X(20.6), 74), (A.X(20.6), y - 14))
    S.spot(v, 17, [A.X(9.6), y - k, 9 * s, 2 * k], (A.X(14), y))
    S.spot(v, 21, [A.X(0), y - k, 3.6 * s, 2 * k], (A.X(.6), 202), (A.X(1), y + 20))
    S.spot(v, 22, [A.X(3), y - 57, 6 * s, 26], (A.X(1), 66), (A.X(4.6), y - 46))
    S.spot(v, 14, [I.X(42.1), y - k, 5.7 * s, 2 * k], (I.X(44.9), y))
    S.spot(v, 13, [C.X(44.3), y - 24, 3.7 * s, 48], (C.X(45), 74), (C.X(45.4), y - 17))
    S.spot(v, 12, [C.X(47.7), y - k, 4.3 * s, 2 * k], (C.X(49.9), y))
    S.spot(v, 11, [C.X(52), y - k, 13 * s, 2 * k], (C.X(59), y))
    S.spot(v, 10, [J.X(67), y - k, 5.7 * s, 2 * k], (J.X(70), y))
    S.spot(v, 9, [D.X(69.2), y - 8, 3.7 * s, 16], (D.X(69.6), 74), (D.X(70.4), y - 3))
    S.spot(v, 7, [D.X(76.7), y - 21, 7.2 * s, 42], (D.X(80), y))
    S.spot(v, 6, [D.X(84.9), y - 21, .9 * s + 1, 42], (D.X(85.35), 74), (D.X(85.35), y - 14))
    S.spot(v, 5, [M.X(85.8), y - 46, 8.9 * s, 38], (M.X(92), 60), (M.X(90), y - 28))
    S.spot(v, 4, [M.X(87.2), y - 11, 4.2 * s, 22], (M.X(89), 202), (M.X(89), y))
    S.spot(v, 3, [N.X(94.3), y - 13, 4 * s, 26], (N.X(94.8), 100), (N.X(96), y - 6))
    S.spot(v, 2, [N.X(98.3), y - 13, 3.2 * s, 26], (N.X(100.6), 100), (N.X(99.6), y - 5))
    S.spot(v, 1, [Q.X(101.5), y - 4, 9.1 * s, 8], (Q.X(107), 186), (Q.X(106), y))
    S.svg(v, 340, b)


for draw in (outside, cut, base, apart):
    draw()
S.publish(T, group='real', label='Saturn V', title='Saturn V', kicker='United States, 1967 to 1973',
          intro='The rocket that took people to the Moon. It flew 13 times. Nine of those flights carried astronauts to the Moon, and all of them came home.',
          facts=[('Length', '111 m'), ('Width', '10.1 m'), ('Weight at launch', 'about 2,900 t'), ('Thrust at launch', '34,000 kN'), ('Payload to the Moon', 'about 45 t'), ('Stages', '3'), ('Fuel', 'Kerosene, higher up hydrogen, with liquid oxygen'), ('First flight', '9 November 1967')],
          story='history/apollo11', sources=[['NASA Historical Data Book: Saturn V', 'https://www.nasa.gov/wp-content/uploads/static/history/SP-4012/vol3/table1.24.htm'], ['NASA: Stages to Saturn', 'https://www.nasa.gov/wp-content/uploads/static/history/SP-4206/ch4.htm'], ['Wikipedia: Saturn V', 'https://en.wikipedia.org/wiki/Saturn_V']])
