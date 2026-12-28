"""Falcon Heavy: four drawings, its numbered parts and its facts. It is made of the pieces of falcon.py.

    python3 tools/drawings/heavy.py
"""
from rocketkit import *
from falcon import FUEL, LOX, NOSE, R, RING, first, load, nose, second

GAP, CONE = 3.92, [(47.7, R), (49, 1.72), (50.4, 1.35), (51.6, .8), (52.3, .3), (52.5, 0)]
T = {
    1: ('Fairing', 'The same nose cone as on a Falcon 9. Because the rocket can lift so much, a load often fills the space before it reaches the weight.'),
    2: ('Payload', 'Heavy satellites that must go very high, or probes on their way to other planets. In October 2024 it was Europa Clipper, on its way to a moon of Jupiter.'),
    3: ('Second stage', 'The same stage as on a Falcon 9, with one engine. It can start several times, hours apart. It is not used again.'),
    4: ('Second-stage engine', 'One engine with a very large nozzle, made for empty space.'),
    5: ('Middle stage', 'It looks like the first stage of a Falcon 9, but it is much stronger, because the two outer stages push on it. It is the hardest one to bring back, as it flies the farthest and fastest.'),
    6: ('Side stages', 'Two first stages, one on each side. They let go after about two and a half minutes. If enough fuel is left they fly back and land next to each other.'),
    7: ('Cones on the side stages', 'They lead the air around the tops of the side stages, where a Falcon 9 carries its second stage.'),
    8: ('Struts', 'They hold the three stages together, at the bottom and at the top. After the work is done they let go, and pushers move the side stages away.'),
    9: ('Grid fins', 'Four on each stage that comes back, twelve in all. They steer it as it falls through the air.'),
    10: ('Oxygen tanks', 'Liquid oxygen, one large tank in each of the three stages.'),
    11: ('Kerosene tanks', 'Kerosene, one tank in each of the three stages, just above the engines.'),
    12: ('27 engines', 'Nine under each stage. All of them must start together and push evenly. Together they push with about 22,800 kN, as hard as 2,300 tonnes weigh.'),
    13: ('Landing legs', 'Four on each stage that lands. They stay folded on the way up.'),
}
S = Sheets('heavy')


def side(B):
    return first(B) + B.turned(CONE, B.g('wh'))


def strut(A, B, ms=(3, 46.9)):
    """Links between two stages that lie next to each other."""
    y0, y1 = sorted((A.y0, B.y0))
    return ''.join(rect(A.X(m) - 4, y0 + R * A.s - 3, 8, y1 - y0 - 2 * R * A.s + 6, '#E07B2A', sw=1.2, rx=2) for m in ms)


def outside():
    v, k, y = 'out', 13, 150
    U, M, L = (Body(k, 42, y + d * GAP * k, 'ho') for d in (-1, 0, 1))
    X, h = M.X, R * k
    b = defs('ho') + hall('ho', 268) + '<ellipse cx="490" cy="284" rx="450" ry="8" fill="#141B27" opacity=".5"/>'
    for m in (14, 37):
        b += path(f'M{f(X(m) - 20)} 286 L{f(X(m) - 12)} 215 H{f(X(m) + 12)} L{f(X(m) + 20)} 286 Z', '#39465A')
    b += side(U) + side(L) + first(M) + second(M) + nose(M) + strut(U, M) + strut(M, L) + person(976, 316, 1.75 * k)
    S.spot(v, 1, [X(56.9), y - 34, 13.1 * k, 68], (X(62), y))
    S.spot(v, 3, [X(47.7), y - h, 9.2 * k, 2 * h], (X(54), y))
    S.spot(v, 5, [X(0), y - h, 47.7 * k, 2 * h], (X(27), y))
    S.spot(v, 6, [X(0), U.y0 - h, 52.5 * k, 2 * h], (X(27), U.y0))
    S.spot(v, 7, [X(47.7), U.y0 - h, 4.8 * k, 2 * h], (X(50.6), 52), (X(49.4), U.y0 - 8))
    S.spot(v, 8, [X(46.9) - 6, U.y0 + h - 4, 12, (GAP - 2 * R) * k + 9], (X(43), 250), (X(46.9), U.y0 + h + 1))
    S.spot(v, 9, [X(44), U.y0 - h, 2 * k, 2 * h], (X(45), 46), (X(45), U.y0 - 14))
    S.spot(v, 12, [X(0), U.y0 - h, 2 * k, 2 * h + 2 * GAP * k], (18, 60), (X(.8), U.y0 - 17))
    S.spot(v, 13, [X(1.7), U.y0 - 31, 9.7 * k, 62], (X(7), 44), (X(6), U.y0 - 26))
    S.svg(v, 340, b)


def cut():
    v, k, y = 'cut', 13.2, 190
    U, M, L = (Body(k, 34, y + d * 74, 'hc') for d in (-1, 0, 1))
    X, h = M.X, R * k
    b = defs('hc') + plan_grid('hc', 380)
    for i, (c, n) in enumerate(((LOX, 'Liquid oxygen'), (FUEL, 'Kerosene'))):
        b += rect(760 + 0 * i, 292 + i * 26, 15, 15, c, PAPER, 1, 3) + text(784, 305 + i * 26, n, 15, PAPER)
    for B in (U, L, M):
        b += ''.join(B.motor(0, 2.8, .46, q, True, 'mt') for q in (1.35, 0, -1.35)) + B.turned([(2.6, R), (4.1, R)], '#33424E') + B.turned([(4.1, R), (41, R)], B.g('wh'))
        b += B.tank(4.6, 18.5, 1.62, 'fu', bow=-.4, level=1, bow1=.4) + B.tank(18.5, 40.6, 1.62, 'lx', bow=.4, level=.96, bow1=.2) + rect(B.X(3), B.Y(.2), 16 * k, .4 * k, B.g('mt'), sw=.9)
        b += B.turned([(41, R), (47.7, R)], '#33424E') + ''.join(B.flat([(44, s * R), (46, s * R), (46, s * (R + .3)), (44, s * (R + .3))], '#8E9CA5', w=1) for s in (1, -1))
        b += ''.join(B.flat([(1.7, s * R), (2, s * (R + .5)), (10.6, s * (R + .15)), (11.4, s * R)], '#5C6B75', w=1) for s in (1, -1))
        if B is not M:
            b += B.turned(CONE, B.g('wh'))
    b += rect(X(41.1), y - 1.6 * k, 6.5 * k, 3.2 * k, '#152534', '#0B1722', 1) + M.motor(43.4, 4.3, 1.4, 0, True, 'mt', .3) + M.turned([(47.7, R), (56.9, R)], M.g('wh')) + M.tank(48, 51.6, 1.62, 'fu', bow=-.4, level=1, bow1=.4) + M.tank(51.6, 56.4, 1.62, 'lx', bow=.4, level=.93, bow1=.2)
    b += M.turned(NOSE, M.g('wh')) + M.turned([(57.1, 1.7)] + [(m, r - .16) for m, r in NOSE[1:-1]] + [(69.75, 0)], '#152534', '#0B1722', 1) + M.turned([(56.9, 1.4), (58.1, .9)], M.g('mt')) + load(M)
    b += strut(U, M) + strut(M, L)
    S.spot(v, 1, [X(56.9), y - 35, 13.1 * k, 70], (X(67.4), 130), (X(67.2), y - 25))
    S.spot(v, 2, [X(58.1), y - 23, 6.8 * k, 46], (X(61.5), y))
    S.spot(v, 3, [X(47.7), y - h, 9.2 * k, 2 * h], (X(53), 132), (X(53), y - 20))
    S.spot(v, 4, [X(43.4), y - 19, 4.3 * k, 38], (X(44.5), y))
    S.spot(v, 5, [X(0), y - h, 47.7 * k, 2 * h], (X(22), y))
    S.spot(v, 6, [X(0), U.y0 - h, 52.5 * k, 2 * h], (X(38), U.y0))
    S.spot(v, 7, [X(47.7), U.y0 - h, 4.8 * k, 2 * h], (X(50.2), 70), (X(49.6), U.y0 - 14))
    S.spot(v, 8, [X(46.9) - 6, U.y0 + h - 5, 12, 74 - 2 * h + 10], (X(40), 153), (X(46.9), 153))
    S.spot(v, 9, [X(44), L.y0 - h - 5, 2 * k, 2 * h + 10], (X(45), 324), (X(45), L.y0 + h + 2))
    S.spot(v, 10, [X(18.9), U.y0 - h, 21.7 * k, 2 * h], (X(28), U.y0))
    S.spot(v, 11, [X(4.3), U.y0 - h, 14.2 * k, 2 * h], (X(12), 104))
    S.spot(v, 12, [X(0), U.y0 - h, 2.8 * k, 148 + 2 * h], (18, 66), (X(.7), U.y0 - 17))
    S.spot(v, 13, [X(1.7), L.y0 + h - 2, 9.7 * k, 12], (X(7), 324), (X(5), L.y0 + h + 4))
    S.svg(v, 380, b)


def base():
    v, cy, s = 'base', 176, 58
    b = '<defs><radialGradient id="hbn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#120E0C"/><stop offset=".32" stop-color="#2A1F19"/><stop offset=".36" stop-color="#59524C"/><stop offset=".9" stop-color="#B4B8B8"/><stop offset="1" stop-color="#5C6264"/></radialGradient>' + shade('hbbg', [(0, '#101F36'), (1, '#22344F')]) + '</defs>' + rect(0, 0, 1000, 340, 'url(#hbbg)', None) + stars(60, 1000, 340, 9)
    C = [500 + d * 232 for d in (-1, 0, 1)]
    for x in (384, 616):
        b += rect(x - 14, cy - 12, 28, 24, '#E07B2A')
    for cx in C:
        for a in (0, 90, 180, 270) if cx != 500 else (45, 135, 225, 315):
            b += f'<g transform="rotate({a + (45 if cx != 500 else 0)} {cx} {cy})">' + path(f'M{cx - 36} {f(cy - 1.78 * s)} L{cx - 26} {f(cy - 2.2 * s)} H{cx + 26} L{cx + 36} {f(cy - 1.78 * s)} Z', '#2A3640') + '</g>'
        b += circ(cx, cy, R * s, '#C9CCC8', sw=2) + circ(cx, cy, 1.76 * s, '#2F3A43', sw=1.4)
        for x, y in [(0, 0)] + RING:
            b += circ(cx + x * s, cy + y * s, .46 * s, 'url(#hbn)', sw=1.4)
    b += text(C[0], 320, 'Side stage: 9', 16, PAPER, 'middle') + text(500, 320, 'Middle stage: 9', 16, PAPER, 'middle') + text(C[2], 320, 'Side stage: 9', 16, PAPER, 'middle')
    r = R * s
    S.spot(v, 12, [C[0] - r, cy - r, 464 + 2 * r, 2 * r], (500, 28), (500, cy - 1.35 * s))
    S.spot(v, 5, [500 - r, cy - r, 2 * r, 2 * r], (500, cy))
    S.spot(v, 6, [C[0] - r, cy - r, 2 * r, 2 * r], (C[0], cy))
    S.spot(v, 8, [368, cy - 14, 32, 28], (384, 40), (384, cy - 6))
    q = 2 * s * math.sqrt(.5)
    S.spot(v, 13, [C[2] + q - 34, cy - q - 34, 68, 68], (C[2] + q + 60, cy - q - 20), (C[2] + q, cy - q))
    S.svg(v, 340, b)


def apart():
    v, s, y = 'apart', 10.4, 172
    U, M, L, N = (Body(s, x, yy, 'ha') for x, yy in ((30, 66), (40, y), (30, 278), (150, y)))
    P = Body(s, 200, y, 'ha')
    b = defs('ha') + space('ha') + side(U) + side(L) + first(M) + N.motor(43.4, 4.3, 1.5, 0, False, 'mt', .3) + second(N) + P.turned([(56.9, 1.4), (58.1, .9)], P.g('mt')) + load(P)
    for sg, rot in ((1, -8), (-1, 8)):
        o = P.flat([(56.9, 0)] + [(m, sg * r) for m, r in NOSE], P.g('wh')) + path(f'M{f(P.X(56.9))} {y} H{f(P.X(70))}', stroke='#5C6B75', w=2)
        b += f'<g transform="translate(0 {-sg * 56}) rotate({rot} {f(P.X(63))} {y})">{o}</g>'
    h, X = R * s, M.X
    S.spot(v, 6, [U.X(0), 66 - h, 52.5 * s, 2 * h], (U.X(28), 66))
    S.spot(v, 7, [U.X(47.7), 66 - h, 4.8 * s, 2 * h], (U.X(55), 40), (U.X(50.4), 60))
    S.spot(v, 9, [U.X(44), 66 - h, 2 * s, 2 * h], (U.X(45), 24), (U.X(45), 58))
    S.spot(v, 13, [U.X(1.7), 66 - 25, 9.7 * s, 50], (U.X(7), 18), (U.X(6), 45))
    S.spot(v, 5, [X(0), y - h, 47.7 * s, 2 * h], (X(28), y))
    S.spot(v, 12, [X(0), y - h, 2 * s, 2 * h], (20, 130), (X(1), y - 14))
    S.spot(v, 4, [N.X(43.4), y - 16, 4.3 * s, 32], (N.X(45), 222), (N.X(45), y + 8))
    S.spot(v, 3, [N.X(47.7), y - h, 9.2 * s, 2 * h], (N.X(52.5), y))
    S.spot(v, 2, [P.X(58.1), y - 18, 6.8 * s, 36], (P.X(61.5), y))
    S.spot(v, 1, [P.X(56.9), y - 92, 13.1 * s, 50], (P.X(62), y - 66))
    S.svg(v, 340, b)


if __name__ == '__main__':
    for draw in (outside, cut, base, apart):
        draw()
    S.publish(T, group='real', label='Falcon Heavy', title='Falcon Heavy', kicker='United States, since 2018. Flying today',
              intro='Three first stages of the Falcon 9 side by side, and one second stage on top. It lifts almost three times as much as a Falcon 9, and the outer stages can fly home and land together.',
              facts=[('Length', '70 m'), ('Width', '12.2 m'), ('Weight at launch', '1,420 t'), ('Thrust at launch', '22,800 kN'), ('Payload to low orbit', 'up to 63.8 t, if no stage comes back'), ('Stages', '2, the first one made of three parts'), ('Fuel', 'Kerosene and liquid oxygen'), ('First flight', '6 February 2018')],
              story='history/heavy', sources=[['SpaceX: Falcon Heavy', 'https://www.spacex.com/vehicles/falcon-heavy/'], ['Wikipedia: Falcon Heavy', 'https://en.wikipedia.org/wiki/Falcon_Heavy'], ['NASA: Europa Clipper', 'https://science.nasa.gov/mission/europa-clipper/']])
