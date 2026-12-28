"""Falcon 9: four drawings, its numbered parts and its facts. Lengths of the single parts are simplified; the whole sizes are published.

    python3 tools/drawings/falcon.py
"""
from rocketkit import *

T = {
    1: ('Fairing', 'The nose cone, 5.2 m wide. It protects the payload from the air on the way up, then opens in two halves. The halves glide down on parachutes, are fished out of the sea and used again.'),
    2: ('Payload', 'What the rocket is for. Often it is a whole stack of flat satellites. On other flights a capsule with cargo or people stands here instead, without the fairing.'),
    3: ('Payload adapter', 'The ring between the rocket and its payload. In orbit it lets the payload go.'),
    4: ('Upper oxygen tank', 'Liquid oxygen for the second stage, cooled far below its boiling point. So more of it fits into the same tank.'),
    5: ('Upper kerosene tank', 'Kerosene for the second stage. The two tanks share one wall between them, which saves weight.'),
    6: ('Second-stage engine', 'A single engine of the same family as the nine below, but with a much larger nozzle for empty space. It can start again in orbit. This stage is used only once.'),
    7: ('Ring between the stages', 'Covers the upper engine and holds the stages together. Pushers inside it move them apart, without any explosives. It stays on the first stage and comes back with it.'),
    8: ('Grid fins', 'Four fins like metal waffles. They lie flat on the way up, and fold out for the way down to steer the falling stage.'),
    9: ('Gas thrusters', 'Small jets of cold gas. They turn the stage around above the air, where fins do nothing.'),
    10: ('Oxygen tank', 'Liquid oxygen for the first stage. Oxygen is the larger and heavier part of what the rocket carries.'),
    11: ('Kerosene tank', 'Kerosene for the first stage. Like the oxygen, it is cooled before the launch, so that more of it fits in.'),
    12: ('Oxygen pipe', 'Runs from the oxygen tank straight through the kerosene to the engines.'),
    13: ('Helium bottles', 'Hold helium under very high pressure. It fills the space in the tanks as they empty. In June 2015 a strut that held such a bottle in the second stage broke, and the rocket was lost.'),
    14: ('Nine engines', 'Eight in a circle and one in the middle. With nine, the rocket can lose one and carry on: in October 2012 it reached orbit with only eight.'),
    15: ('Middle engine', 'The engine that lands the stage. Even at its lowest it pushes harder than the empty stage weighs, so the stage cannot hover.'),
    16: ('Landing legs', 'Four legs of carbon fibre and aluminium. They lie against the stage and fold out just before the landing.'),
    17: ('Engine frame', 'Holds the nine engines and passes their push on to the tanks. Walls between the engines protect them from each other, and from the heat on the way back.'),
}
S = Sheets('falcon')
R, RF = 1.83, 2.6
RING = [(1.35 * math.cos(math.radians(a)), 1.35 * math.sin(math.radians(a))) for a in range(0, 360, 45)]
NOSE = [(56.9, R), (58.1, RF), (64, RF)] + curve([(64, RF), (66, 2.5), (67.6, 2.1), (69, 1.3), (69.7, .6), (70, 0)], 5)[1:]
BLACK = '#25313B'


def legs(B, sgn):
    return B.flat([(1.7, sgn * R), (2, sgn * (R + .5)), (4, sgn * (R + .42)), (10.6, sgn * (R + .15)), (11.4, sgn * R)], '#33424E')


def first(B):
    o = ''.join(B.motor(0, 2.6, .46, y, False, 'mt') for y in (1.35, -1.35, .95, -.95, 0))
    o += B.turned([(2, R), (4.1, R)], BLACK) + B.turned([(4.1, R), (41, R)], B.g('wh')) + B.seams([8, 12, 18.5, 24, 29.5, 35], R)
    o += rect(B.X(4.3), B.Y(.14), 36.5 * B.s, .28 * B.s, '#C9CDCA', '#7E8A90', .8, 1)
    o += legs(B, 1) + legs(B, -1) + B.flat([(2, .7), (4, .62), (11.2, .15), (11.2, -.15), (4, -.62), (2, -.7)], '#1A2630', w=1)
    return o + ring(B)


def ring(B):
    o = B.turned([(41, R), (47.7, R)], '#33424E') + B.seams([42.4, 47.2], R, '#5C6B75')
    for y in (1.05, -1.05):  # two of the four fins, half turned away
        o += B.flat([(44, y + .75), (46, y + .75), (46, y - .75), (44, y - .75)], '#5C6B75', w=1) + path(' '.join(f'M{f(B.X(44 + i * .4))} {f(B.Y(y + .75))} V{f(B.Y(y - .75))}' for i in range(1, 5)) + ' ' + ' '.join(f'M{f(B.X(44))} {f(B.Y(y + d))} H{f(B.X(46))}' for d in (-.37, 0, .37)), stroke='#1B2A36', w=.8)
    return o + rect(B.X(46.5), B.Y(.25), .6 * B.s, .5 * B.s, PAPER, sw=.9)


def second(B):
    return B.turned([(47.7, R), (56.9, R)], B.g('wh')) + B.seams([51.5, 55.8], R)


def nose(B):
    return B.turned(NOSE, B.g('wh')) + path(f'M{f(B.X(56.9))} {f(B.Y(0))} H{f(B.X(70))}', stroke='#7E8A90', w=.9) + B.seams([58.1, 64], RF)


def load(B, m=58.2):
    """A stack of flat satellites."""
    o = ''.join(rect(B.X(m + i * .42), B.Y(1.6), .3 * B.s, 3.2 * B.s, '#D9B25A' if i % 2 else '#C7CFD3', sw=.8) for i in range(16))
    return o + ''.join(rect(B.X(m), B.Y(y + .08), 6.6 * B.s, .16 * B.s, '#59666F', None) for y in (1.1, -1.1))


def outside():
    v, k = 'out', 13
    B = Body(k, 42, 152, 'fo')
    X, Y = B.X, B.Y
    b = defs('fo') + hall('fo', 268) + '<ellipse cx="490" cy="284" rx="450" ry="8" fill="#141B27" opacity=".5"/>'
    for m, r in ((14, R), (37, R), (54, R)):
        b += path(f'M{f(X(m) - 16)} 286 L{f(X(m) - 11)} {f(Y(-r * .5))} H{f(X(m) + 11)} L{f(X(m) + 16)} 286 Z', '#39465A')
    b += first(B) + second(B) + nose(B) + person(976, 316, 1.75 * k)
    h = R * k
    S.spot(v, 1, [X(56.9), 152 - 34, 13.1 * k, 68], (X(62), 152))
    S.spot(v, 4, [X(51.5), 152 - h, 5.4 * k, 2 * h], (X(54.2), 152))
    S.spot(v, 5, [X(47.7), 152 - h, 3.8 * k, 2 * h], (X(49.8), 152))
    S.spot(v, 7, [X(41), 152 - h, 6.7 * k, 2 * h], (X(42.2), 212), (X(42.5), 170))
    S.spot(v, 8, [X(44), 152 - h, 2 * k, 2 * h], (X(45), 84), (X(45), 138))
    S.spot(v, 9, [X(46.4), 152 - 5, .9 * k, 10], (X(47.6), 212), (X(46.8), 152))
    S.spot(v, 10, [X(18.5), 152 - h, 22.5 * k, 2 * h], (X(29), 152))
    S.spot(v, 11, [X(4.1), 152 - h, 14.4 * k, 2 * h], (X(14.6), 152))
    S.spot(v, 14, [X(0), 152 - h, 2 * k, 2 * h], (24, 92), (X(1), 134))
    S.spot(v, 15, [X(0), 152 - 6, 1.6 * k, 12], (20, 206), (X(.5), 152))
    S.spot(v, 16, [X(1.7), 152 - 31, 9.7 * k, 62], (X(7), 92), (X(6), 126))
    S.spot(v, 17, [X(2), 152 - h, 2.1 * k, 2 * h], (X(3), 212), (X(3), 170))
    S.svg(v, 340, b)


def cut():
    v, k = 'cut', 19.6
    L, U = Body(k, 34, 322, 'fc'), Body(k, -430, 112, 'fc')
    b = defs('fc') + plan_grid('fc') + text(24, 38, 'Second stage and payload', 15, '#E9C9A8') + text(24, 238, 'First stage', 15, '#E9C9A8')
    for i, (c, n) in enumerate(((LOX, 'Liquid oxygen'), (FUEL, 'Kerosene'), (HELIUM, 'Helium'))):
        b += rect(24, 62 + i * 26, 15, 15, c, PAPER, 1, 3) + text(48, 75 + i * 26, n, 15, PAPER)
    X, Y = U.X, U.Y
    # second stage with its engine
    b += U.motor(43.4, 4.3, 1.5, 0, True, 'mt', .3) + U.turned([(47.7, R), (56.9, R)], U.g('wh'))
    b += U.tank(48, 51.6, 1.7, 'fu', bow=-.4, level=1, bow1=.4) + U.tank(51.6, 56.4, 1.7, 'lx', bow=.4, level=.93, bow1=.2)
    b += rect(X(47.5), Y(.1), 4.4 * k, .2 * k, U.g('mt'), sw=.9)
    b += U.turned(NOSE, U.g('wh')) + U.turned([(57.1, 1.75)] + [(m, r - .14) for m, r in NOSE[1:-1]] + [(69.75, 0)], '#152534', '#0B1722', 1)
    b += U.turned([(56.9, 1.4), (58.1, .9)], U.g('mt')) + load(U)
    # first stage
    X, Y = L.X, L.Y
    b += L.turned([(2, R), (4.1, R)], '#33424E') + rect(X(2.2), Y(1.7), 1.8 * k, 3.4 * k, '#152534', '#0B1722', 1)
    b += ''.join(L.motor(0, 2.8, .46, y, True, 'mt') for y in (1.35, 0, -1.35))
    b += L.turned([(4.1, R), (41, R)], L.g('wh')) + L.tank(4.6, 18.5, 1.7, 'fu', bow=-.4, level=1, bow1=.4) + L.tank(18.5, 40.6, 1.7, 'lx', bow=.4, level=.96, bow1=.2)
    b += rect(X(2.9), Y(.2), 16.2 * k, .4 * k, L.g('mt'), sw=1.1)
    for m in (34.6, 36.9):
        for y in (.95, -.95):
            b += f'<ellipse cx="{f(X(m))}" cy="{f(Y(y))}" rx="{f(.8 * k)}" ry="{f(.4 * k)}" fill="{HELIUM}" stroke="{INK}" stroke-width="1.2"/>'
    b += legs(L, 1) + legs(L, -1)
    b += L.turned([(41, R), (47.7, R)], '#33424E') + rect(X(41.1), Y(1.7), 6.6 * k, 3.4 * k, '#152534', '#0B1722', 1)
    for s in (1, -1):
        b += L.flat([(44, s * R), (46, s * R), (46, s * (R + .3)), (44, s * (R + .3))], '#8E9CA5', w=1)
    b += rect(X(46.5), Y(1.75), .7 * k, .55 * k, PAPER, sw=.9) + path(f'M{f(X(47.7))} {f(Y(R))} V{f(Y(-R))}', stroke=ORANGE, w=2.6, extra='stroke-dasharray="6 5"')
    h = R * k
    X, Y = U.X, U.Y
    S.spot(v, 1, [X(56.9), 112 - 51, 13 * k, 102], (X(67.4), 40), (X(67.4), 112 - 36))
    S.spot(v, 2, [X(58.1), 112 - 33, 6.8 * k, 66], (X(61.5), 112))
    S.spot(v, 3, [X(56.9), 112 - 28, 1.2 * k, 56], (X(57.6), 196), (X(57.5), 124))
    S.spot(v, 4, [X(51.6), 112 - h, 5 * k, 2 * h], (X(54), 112))
    S.spot(v, 5, [X(47.8), 112 - h, 3.8 * k, 2 * h], (X(49.7), 90))
    S.spot(v, 6, [X(43.4), 112 - 31, 4.3 * k, 62], (X(44.6), 112))
    X, Y = L.X, L.Y
    S.spot(v, 7, [X(41), 322 - h, 6.7 * k, 2 * h], (X(43), 322))
    S.spot(v, 8, [X(44), 322 - h - 7, 2 * k, 10], (X(45), 258), (X(45), 322 - h - 3))
    S.spot(v, 9, [X(46.4), 322 - h, .9 * k, 14], (X(47.4), 236), (X(46.8), 322 - 29))
    S.spot(v, 10, [X(18.9), 322 - h, 21.7 * k, 2 * h], (X(27), 322))
    S.spot(v, 11, [X(4.3), 322 - h, 14.2 * k, 2 * h], (X(13), 306))
    S.spot(v, 12, [X(4.2), 322 - 5, 14.6 * k, 10], (X(9), 322))
    S.spot(v, 13, [X(33.7), 322 - 28, 4.1 * k, 20], (X(35.8), 252), (X(35), 303))
    S.spot(v, 14, [X(0), 322 - h, 2.3 * k, 2 * h], (24, 266), (X(.8), 298))
    S.spot(v, 15, [X(0), 322 - 10, 2.6 * k, 20], (20, 322), (X(.6), 322))
    S.spot(v, 16, [X(1.7), 322 + h - 1, 9.7 * k, 12], (X(7), 404), (X(6), 322 + h + 4))
    S.spot(v, 17, [X(2), 322 - h, 2.1 * k, 2 * h], (X(3.4), 258), (X(3.4), 294))
    S.svg(v, 440, b)


def base():
    v, cx, cy, s = 'base', 330, 220, 82
    b = '<defs><radialGradient id="fbn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#120E0C"/><stop offset=".32" stop-color="#2A1F19"/><stop offset=".36" stop-color="#59524C"/><stop offset=".9" stop-color="#B4B8B8"/><stop offset="1" stop-color="#5C6264"/></radialGradient>' + shade('fbbg', [(0, '#101F36'), (1, '#22344F')]) + '</defs>' + rect(0, 0, 1000, 440, 'url(#fbbg)', None) + stars(60, 1000, 440, 9)
    for a in (45, 135, 225, 315):
        b += f'<g transform="rotate({a} {cx} {cy})">' + rect(cx - 62, cy - R * s - 24, 124, 24, '#5C6B75') + path(''.join(f'M{cx - 62 + i * 15.5} {f(cy - R * s - 24)} v24 ' for i in range(1, 8)) + f'M{cx - 62} {f(cy - R * s - 12)} h124', w=1.2, stroke='#1B2A36') + '</g>'
    for a in (0, 90, 180, 270):
        b += f'<g transform="rotate({a} {cx} {cy})">' + path(f'M{cx - 54} {f(cy - 1.78 * s)} L{cx - 40} {f(cy - 2.34 * s)} H{cx + 40} L{cx + 54} {f(cy - 1.78 * s)} Z', '#2A3640') + '</g>'
    b += circ(cx, cy, R * s, '#C9CCC8', sw=2) + circ(cx, cy, 1.76 * s, '#2F3A43', sw=1.4)
    E = [(cx, cy)] + [(cx + x * s, cy + y * s) for x, y in RING]
    b += path(' '.join(f'M{f(cx + .56 * s * math.cos(q))} {f(cy + .56 * s * math.sin(q))} L{f(cx + 1.74 * s * math.cos(q))} {f(cy + 1.74 * s * math.sin(q))}' for q in (math.radians(a + 22.5) for a in range(0, 360, 45))), stroke='#8E9CA5', w=2.2)
    for x, y in E:
        b += circ(x, y, .46 * s, 'url(#fbn)', sw=1.5) + circ(x, y, .13 * s, '#080606', '#B4B8B8', 1)
    b += text(610, 62, 'Which engines burn?', 18, PAPER)
    for i, (name, on) in enumerate((('Launch: all nine', range(9)), ('Slowing down: three', (0, 1, 5)), ('Landing: one', (0,)))):
        y = 128 + i * 112
        b += circ(660, y, 46, '#2F3A43', '#8FA0AC', 1.5)
        for j in range(9):
            q = math.radians((j - 1) * 45)
            x1, y1 = (660, y) if j == 0 else (660 + 32 * math.cos(q), y + 32 * math.sin(q))
            b += circ(x1, y1, 10, '#F5A03C' if j in on else '#141A1F', '#B4B8B8', 1.2) + (circ(x1, y1, 4.5, '#FFF0C8', None) if j in on else '')
        b += text(726, y + 6, name, 17, PAPER)
    S.spot(v, 14, [cx - 1.8 * s, cy - 1.8 * s, 3.6 * s, 3.6 * s], (E[4][0], E[4][1]))
    S.spot(v, 15, [cx - 38, cy - 38, 76, 76], (cx, cy))
    S.spot(v, 17, [cx - 1.76 * s, cy - 1.76 * s, 3.52 * s, 3.52 * s], (cx + 232, cy - 100), (cx + 1.5 * s, cy - .62 * s))
    S.spot(v, 16, [cx + 1.78 * s, cy - 54, .58 * s, 108], (cx + 232, cy), (cx + 2.2 * s, cy))
    q = 1.98 * s * math.sqrt(.5)
    S.spot(v, 8, [cx - q - 46, cy - q - 46, 84, 84], (cx - q - 60, cy - q + 4), (cx - q, cy - q))
    S.svg(v, 440, b)


def apart():
    v, s, y = 'apart', 10.6, 140
    b = defs('fa') + space('fa')
    A, B, C, D = (Body(s, 24 + g, y, 'fa') for g in (0, 62, 88, 140))
    b += first(A) + path(f'M{f(A.X(46.8))} {f(A.Y(2))} l-7 -20 h14 Z M{f(A.X(46.8))} {f(A.Y(-2))} l-7 20 h14 Z', '#DCEBF2', None, extra='opacity=".7"')
    b += B.motor(43.4, 4.3, 1.5, 0, False, 'mt', .3) + second(B) + C.turned([(56.9, 1.4), (58.1, .9)], C.g('mt')) + load(C)
    for sg, rot in ((1, -8), (-1, 8)):
        o = D.flat([(56.9, 0)] + [(m, sg * r) for m, r in NOSE], D.g('wh')) + path(f'M{f(D.X(56.9))} {y} H{f(D.X(70))}', stroke='#5C6B75', w=2)
        b += f'<g transform="translate(0 {-sg * 52}) rotate({rot} {f(D.X(63))} {y})">{o}</g>'
    b += text(A.X(22), 246, 'First stage: flies back and lands', 15, PAPER, 'middle') + text(B.X(51), 246, 'Second stage', 15, PAPER, 'middle') + text(D.X(63), 262, 'Fairing', 15, PAPER, 'middle')
    h = R * s
    S.spot(v, 10, [A.X(18.5), y - h, 22.5 * s, 2 * h], (A.X(29), y))
    S.spot(v, 11, [A.X(4.1), y - h, 14.4 * s, 2 * h], (A.X(14.6), y))
    S.spot(v, 16, [A.X(1.7), y - 25, 9.7 * s, 50], (A.X(7), 84), (A.X(6), y - 21))
    S.spot(v, 14, [A.X(0), y - h, 2 * s, 2 * h], (18, 86), (A.X(1), y - 14))
    S.spot(v, 7, [A.X(41), y - h, 6.7 * s, 2 * h], (A.X(42), 200), (A.X(42.4), y + 14))
    S.spot(v, 8, [A.X(44), y - h, 2 * s, 2 * h], (A.X(44), 80), (A.X(45), y - 12))
    S.spot(v, 9, [A.X(46), y - 40, 1.6 * s, 80], (A.X(49.4), 88), (A.X(46.8), y - 30))
    S.spot(v, 6, [B.X(43.4), y - 16, 4.3 * s, 32], (B.X(45), 190), (B.X(45), y + 8))
    S.spot(v, 5, [B.X(47.7), y - h, 3.8 * s, 2 * h], (B.X(49.6), y))
    S.spot(v, 4, [B.X(51.5), y - h, 5.4 * s, 2 * h], (B.X(54.4), y))
    S.spot(v, 3, [C.X(56.9), y - 15, 1.2 * s, 30], (C.X(57.4), 190), (C.X(57.4), y + 8))
    S.spot(v, 2, [C.X(58.1), y - 18, 6.8 * s, 36], (C.X(61.5), y))
    S.spot(v, 1, [D.X(56.9), y - 88, 13.1 * s, 50], (D.X(62), y - 62))
    S.svg(v, 340, b)


if __name__ == '__main__':
    for draw in (outside, cut, base, apart):
        draw()
    S.publish(T, group='real', label='Falcon 9', title='Falcon 9', kicker='United States, since 2010. Flying today',
              intro='The first rocket whose first stage came back from a flight to orbit and landed, in December 2015. Since then landing has become normal, and the same stages fly again and again.',
              facts=[('Length', '70 m'), ('Width', '3.7 m, fairing 5.2 m'), ('Weight at launch', '549 t'), ('Thrust at launch', '7,600 kN'), ('Payload to low orbit', 'up to 22.8 t; less if the first stage lands'), ('Stages', '2, the first one lands and flies again'), ('Fuel', 'Kerosene and liquid oxygen'), ('First flight', '4 June 2010'), ('Most flights of one first stage', '37 (August 2026)')],
              story='history/landing', sources=[['SpaceX: Falcon 9', 'https://www.spacex.com/vehicles/falcon-9/'], ['AIAA: How Falcon 9 is built', 'https://aiaa.org/vehicle-guide/vehicles/falcon/vehicle-design'], ['Wikipedia: Falcon 9', 'https://en.wikipedia.org/wiki/Falcon_9'], ['UPI: The 37th flight of one booster', 'https://www.upi.com/Top_News/US/2026/08/25/Falcon-9-booster-sets-reuse-record/7011787681645/']])
