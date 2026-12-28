"""Starship: four drawings, its numbered parts and its facts. The whole sizes and the engines are published; the tanks inside are worked out and simplified.

    python3 tools/drawings/starship.py
"""
from rocketkit import *

T = {
    1: ('Nose', 'The tip of the ship. On the way back the air presses hard on it, so a part of it is covered with heat shield tiles.'),
    2: ('Front flaps', 'Two flaps near the nose. On the way back the ship falls flat on its belly, and these flaps move to keep it level, like the arms of a skydiver.'),
    3: ('Payload bay', 'The space for the load. In 2026 it carried its first real satellites. One day people are to live here, on the way to the Moon or to Mars.'),
    4: ('Payload door', 'A slot in the side. The flat satellites slide out through it one by one.'),
    5: ('Landing tanks', 'Small tanks that keep the last fuel and oxygen for the landing. What is left in the large tanks sloshes about, and the engines would swallow gas.'),
    6: ('Methane tank of the ship', 'Liquid methane, the fuel. It burns with very little soot, so an engine can be used again soon.'),
    7: ('Oxygen tank of the ship', 'Liquid oxygen for the six engines of the ship.'),
    8: ('Rear flaps', 'Two larger flaps at the back. Together with the front ones they steer the fall. Just before the landing the ship swings upright.'),
    9: ('Heat shield', 'Thousands of black tiles cover the side that meets the air first. The other side is bare steel.'),
    10: ('Engines of the ship', 'Three with a small nozzle that can swivel, for the landing. Three with a large nozzle, for empty space.'),
    11: ('Ring between the stages', 'Open at the sides. The ship starts its engines while it still stands on the lower part, and the flames escape through the gaps.'),
    12: ('Grid fins', 'Three large fins of steel, like shelves full of holes. The air rushes through them, and by turning they steer the lower part as it falls back to the launch tower.'),
    13: ('Catch points', 'Strong pins under the fins. The two arms of the launch tower close below them, and the whole stage hangs on them. So it needs no legs.'),
    14: ('Methane tank', 'Liquid methane for the 33 engines. It stands above the oxygen.'),
    15: ('Methane pipe', 'Leads the methane straight through the oxygen tank down to the engines. It is as wide as a small rocket.'),
    16: ('Oxygen tank', 'The largest tank of all. Oxygen makes up most of the weight of the rocket at launch.'),
    17: ('Outer engines', 'Twenty engines in a ring. They cannot swivel, they only push.'),
    18: ('Inner engines', 'Thirteen engines that can swivel and so steer the rocket. A few of them brake the stage at the end, until the arms catch it.'),
}
S = Sheets('starship')
R, Z = 4.5, 72
NOSE = [(107 - Z, R)] + curve([(107 - Z, R), (112 - Z, 4.2), (116.5 - Z, 3.35), (120.3 - Z, 2.15), (123 - Z, .95), (124 - Z, 0)], 5)[1:]
TILE = '#26313A'


def booster(B):
    o = ''.join(B.motor(0, 3, .62, y, False, 'mt') for y in (3.7, 2.2, .75, -.75, -2.2, -3.7)) + B.turned([(1.2, R), (4, R)], '#59666F') + B.turned([(4, R), (66, R)], B.g('mt'))
    o += B.seams([8 + i * 4.5 for i in range(13)], R, '#6D7A83') + rect(B.X(4.2), B.Y(.3), 60 * B.s, .6 * B.s, '#C9D1D5', '#7E8A90', .8, 1)
    return o + ring(B) + fins(B)


def fins(B):
    """Three fins like flat shelves: two at the edges, one towards us. The air passes through them from end to end."""
    o = B.flat([(61.4, 2), (62.7, 2), (62.7, -2), (61.4, -2)], '#59666F', w=1.2) + path(' '.join(f'M{f(B.X(61.4))} {f(B.Y(y))} H{f(B.X(62.7))}' for y in (1.33, .67, 0, -.67, -1.33)), stroke='#1B2A36', w=.9)
    return o + fin(B, 1) + fin(B, -1)


def fin(B, s):
    o = B.flat([(61.4, s * R), (62.7, s * R), (62.7, s * (R + 3)), (61.4, s * (R + 3))], '#59666F', w=1.2) + path(' '.join(f'M{f(B.X(61.4))} {f(B.Y(s * (R + q)))} H{f(B.X(62.7))}' for q in (.6, 1.2, 1.8, 2.4)), stroke='#1B2A36', w=.9)
    return o + rect(B.X(58.6), B.Y(s * (R + .25)) - .45 * B.s, 1.3 * B.s, .9 * B.s, '#E07B2A', sw=1)


def ring(B):
    o = B.turned([(66, R), (72, R)], '#22303B')
    for i in range(6):
        y = R - .75 - i * 1.5
        o += path(f'M{f(B.X(66.4))} {f(B.Y(y))} L{f(B.X(71.6))} {f(B.Y(y + .75))} M{f(B.X(66.4))} {f(B.Y(y))} L{f(B.X(71.6))} {f(B.Y(y - .75))}', stroke='#A9B4BA', w=2)
    return o


def flaps(B, s):
    """The flaps on one edge: on the belly side they stand out."""
    return B.flat([(1, s * R), (1.6, s * (R + 3)), (8, s * (R + 3)), (14, s * R)], TILE) + B.flat([(37.5, s * 4.35), (38.5, s * 6.2), (42.5, s * 5.6), (44.6, s * 3.4)], TILE)


def shell(B):
    b = B.turned([(0, R)] + NOSE, B.g('mt')) + B.seams([3 + i * 4 for i in range(9)], R, '#6D7A83')
    X, Y = B.X, B.Y
    return b + path('M' + ' L'.join(f'{f(X(m))} {f(Y(-r))}' for m, r in [(0, R)] + NOSE) + f' L{f(X(46))} {f(Y(-1.2))} L{f(X(0))} {f(Y(-1.2))} Z', TILE) + path(' '.join(f'M{f(X(1 + i * 1.5))} {f(Y(-1.4))} V{f(Y(-R + .1))}' for i in range(23)) + ' ' + ' '.join(f'M{f(X(.2))} {f(Y(-y))} H{f(X(35))}' for y in (2, 2.8, 3.6)), stroke='#4A5761', w=.6)


def outside():
    v, k, y = 'out', 7.4, 146
    B, U = Body(k, 32, y, 'so'), Body(k, 32 + Z * k, y, 'so')
    X, h = B.X, R * k
    b = defs('so') + hall('so', 268) + '<ellipse cx="490" cy="284" rx="460" ry="8" fill="#141B27" opacity=".5"/>'
    for m in (14, 50, 92):
        b += path(f'M{f(X(m) - 20)} 286 L{f(X(m) - 12)} {f(y + h - 3)} H{f(X(m) + 12)} L{f(X(m) + 20)} 286 Z', '#39465A')
    b += booster(B) + flaps(U, 1) + flaps(U, -1) + shell(U) + rect(U.X(32.4), y - 26, 3 * k, 6, '#59666F', sw=1) + person(978, 316, 1.75 * k)
    S.spot(v, 1, [U.X(44), y - 27, 8 * k, 54], (U.X(47), y - 4))
    S.spot(v, 2, [U.X(37.5), y - 47, 7.2 * k, 94], (U.X(41), 70), (U.X(41), y - 39))
    S.spot(v, 4, [U.X(32.2), y - 28, 3.4 * k, 10], (U.X(33.5), 82), (U.X(33.8), y - 24))
    S.spot(v, 8, [U.X(1), y - 57, 13 * k, 114], (U.X(6), 66), (U.X(5), y - 48))
    S.spot(v, 9, [U.X(0), y + 7, 46 * k, 27], (U.X(20), y + 20))
    S.spot(v, 11, [X(66), y - h, 6 * k, 2 * h], (X(69), 84), (X(69), y - 28))
    S.spot(v, 12, [X(61.2), y - 56, 1.7 * k, 112], (X(62), 72), (X(62), y - 48))
    S.spot(v, 13, [X(58.4), y - 40, 1.8 * k, 12], (X(56), 82), (X(59), y - 35))
    S.spot(v, 14, [X(41), y - h, 25 * k, 2 * h], (X(51), y))
    S.spot(v, 16, [X(3.6), y - h, 37 * k, 2 * h], (X(22), y))
    S.spot(v, 17, [X(0), y - h, 3 * k, 2 * h], (16, 88), (X(1), y - 27))
    S.svg(v, 340, b)


def cut():
    v, k = 'cut', 12.9
    U, B = Body(k, 36, 118, 'sc'), Body(k, 36, 322, 'sc')
    b = defs('sc') + plan_grid('sc') + text(790, 60, 'The ship', 15, '#E9C9A8') + text(24, 236, 'The lower part', 15, '#E9C9A8')
    for i, (c, n) in enumerate(((LOX, 'Liquid oxygen'), ('#C9A7E8', 'Liquid methane'))):
        b += rect(790, 82 + i * 26, 15, 15, c, PAPER, 1, 3) + text(814, 95 + i * 26, n, 15, PAPER)
    violet = lambda t: t.replace('url(#scfu)', '#C9A7E8')
    b += flaps(U, 1) + flaps(U, -1) + shell(U) + U.turned([(.4, 4.2), (32.2, 4.2)], '#152534', '#0B1722', 1) + ''.join(U.motor(.3, 3.6, r, y, True, 'mt', .3) for r, y in ((1.15, 2.8), (.6, .9), (.6, -.9), (1.15, -2.8)))
    b += U.tank(5.2, 20, 4.15, 'lx', bow=1, level=.95, bow1=1) + violet(U.tank(20, 31.4, 4.15, 'fu', bow=-1, level=.94, bow1=.6)) + rect(U.X(4), U.Y(.3), 16.8 * k, .6 * k, U.g('mt'), sw=1)
    b += U.turned([(33, 4.2), (35, 4.2), (39.5, 3.95), (43.6, 3.2)], '#152534', '#0B1722', 1) + ''.join(rect(U.X(33.6 + i * .8), U.Y(3.1), .55 * k, 6.2 * k, '#D9B25A' if i % 2 else '#C7CFD3', sw=.8) for i in range(9)) + rect(U.X(32.9), U.Y(4.6), 1.6 * k, .55 * k, '#E07B2A', sw=1)
    b += f'<ellipse cx="{f(U.X(46.6))}" cy="{f(U.Y(0))}" rx="{f(1.7 * k)}" ry="{f(1.5 * k)}" fill="{LOX}" stroke="{INK}" stroke-width="1.6"/><ellipse cx="{f(U.X(22.4))}" cy="{f(U.Y(0))}" rx="{f(1.3 * k)}" ry="{f(1.3 * k)}" fill="#C9A7E8" stroke="{INK}" stroke-width="1.6"/>'
    b += B.turned([(1.2, R), (4, R)], '#59666F') + rect(B.X(1.4), B.Y(4.2), 3 * k, 8.4 * k, '#152534', '#0B1722', 1) + ''.join(B.motor(0, 3.2, .62, y, True, 'mt') for y in (3.7, 2.2, .75, -.75, -2.2, -3.7))
    b += B.turned([(4, R), (66, R)], B.g('mt')) + B.tank(5.2, 41, 4.2, 'lx', bow=1, level=.97, bow1=1) + violet(B.tank(41, 65, 4.2, 'fu', bow=-1, level=.96, bow1=.7)) + rect(B.X(3.6), B.Y(.55), 38.4 * k, 1.1 * k, '#C9A7E8', sw=1.4)
    b += ring(B) + fin(B, 1) + fin(B, -1)
    X, h = U.X, R * k
    S.spot(v, 1, [X(44), 118 - 47, 8 * k, 94], (X(50), 60), (X(49.4), 118 - 18))
    S.spot(v, 2, [X(37.5), 118 - 81, 7.2 * k, 162], (X(41), 22), (X(41), 118 - 68))
    S.spot(v, 3, [X(33), 118 - 55, 10.6 * k, 110], (X(38.6), 118))
    S.spot(v, 4, [X(32.8), 118 - 61, 1.9 * k, 10], (X(33.6), 28), (X(33.7), 118 - 56))
    S.spot(v, 5, [X(44.8), 118 - 21, 3.6 * k, 42], (X(46.6), 118))
    S.spot(v, 6, [X(20), 118 - h, 11.4 * k, 2 * h], (X(27), 118))
    S.spot(v, 7, [X(5.2), 118 - h, 14.8 * k, 2 * h], (X(13), 90))
    S.spot(v, 8, [X(1), 118 - 98, 13 * k, 196], (X(5), 36), (X(5), 118 - 80))
    S.spot(v, 9, [X(0), 118 + h - 5, 35 * k, 9], (X(20), 200), (X(19), 118 + h - 1))
    S.spot(v, 10, [X(.3), 118 - 52, 3.6 * k, 104], (20, 118), (X(1), 118 - 11))
    X = B.X
    S.spot(v, 11, [X(66), 322 - h, 6 * k, 2 * h], (X(69), 322))
    S.spot(v, 12, [X(61.2), 322 - 98, 1.7 * k, 196], (X(65.4), 236), (X(62), 322 - 84))
    S.spot(v, 13, [X(58.4), 322 - 68, 1.8 * k, 13], (X(56.4), 236), (X(59.2), 322 - 62))
    S.spot(v, 14, [X(41.4), 322 - h, 24 * k, 2 * h], (X(52), 322))
    S.spot(v, 15, [X(3.6), 322 - 9, 38.4 * k, 18], (X(24), 322))
    S.spot(v, 16, [X(5.2), 322 - h, 36.6 * k, 2 * h], (X(33), 294))
    S.spot(v, 17, [X(0), 322 - 57, 3.2 * k, 18], (20, 262), (X(1), 322 - 47))
    S.spot(v, 18, [X(0), 322 - 40, 3.2 * k, 80], (18, 322), (X(.8), 322 - 9))
    S.svg(v, 440, b)


def base():
    v, cy, F = 'base', 236, 92
    b = '<defs><radialGradient id="sbn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#120E0C"/><stop offset=".32" stop-color="#2A1F19"/><stop offset=".36" stop-color="#59524C"/><stop offset=".9" stop-color="#B4B8B8"/><stop offset="1" stop-color="#5C6264"/></radialGradient>' + shade('sbbg', [(0, '#101F36'), (1, '#22344F')]) + '</defs>' + rect(0, 0, 1000, 440, 'url(#sbbg)', None) + stars(60, 1000, 440, 9)
    s, a, c = 30, 290, 740

    def bells(cx, n, r, q, off=0, k=s):
        return ''.join(circ(cx + r * k * math.cos(math.radians(off + i * 360 / n)), cy + r * k * math.sin(math.radians(off + i * 360 / n)), q * k, 'url(#sbn)', sw=1.3) for i in range(n))
    for q in (-90, 30, 150):
        b += f'<g transform="rotate({q + 90} {a} {cy})">' + rect(a - 70, cy - R * s - F, 140, F, '#8E9CA5') + path(''.join(f'M{a - 70 + i * 17.5:.1f} {f(cy - R * s - F)} v{F} ' for i in range(1, 8)) + ''.join(f'M{a - 70} {f(cy - R * s - F * j / 5)} h140 ' for j in range(1, 5)), w=3, stroke='#2A3640') + '</g>'
    b += circ(a, cy, R * s, '#A9B4BA', sw=2) + circ(a, cy, 4.35 * s, '#2F3A43', sw=1.2) + bells(a, 20, 3.62, .55) + bells(a, 10, 2.3, .55, 18) + bells(a, 3, .8, .55, 30)
    b += path(f'M{c - R * s - 6} {cy} A{R * s + 6} {R * s + 6} 0 0 0 {c + R * s + 6} {cy} Z', TILE) + circ(c, cy, R * s, '#A9B4BA', sw=2) + circ(c, cy, 4.3 * s, '#2F3A43', sw=1.2) + bells(c, 3, 2.75, 1.2, 90) + bells(c, 3, .95, .6, 30)
    b += text(a, 424, 'The lower part: 33 engines', 16, PAPER, 'middle') + text(c, 424, 'The ship: 6 engines', 16, PAPER, 'middle')
    S.spot(v, 17, [a - 4.2 * s, cy - 4.2 * s, 8.4 * s, 8.4 * s], (a, cy - 3.62 * s))
    S.spot(v, 18, [a - 2.9 * s, cy - 2.9 * s, 5.8 * s, 5.8 * s], (a, cy))
    S.spot(v, 12, [a - 70, 9, 140, 90], (a + 110, 40), (a + 52, 52))
    S.spot(v, 10, [c - 3.9 * s, cy - 3.6 * s, 7.8 * s, 7.6 * s], (c, cy))
    S.spot(v, 9, [c - R * s - 6, cy + 60, 2 * R * s + 12, R * s - 53], (c + 180, 350), (c + 98, cy + 97))
    S.svg(v, 440, b)


def apart():
    v, k, y = 'apart', 7, 158
    B, U = Body(k, 26, y, 'sa'), Body(k, 26 + 80 * k, y, 'sa')
    X, h = B.X, R * k
    b = defs('sa') + space('sa') + booster(B) + ''.join(U.motor(-.6 if r > 1 else .2, 3.4, r, q, False, 'mt', .3) for r, q in ((1.15, 2.8), (.6, .9), (.6, -.9), (1.15, -2.8))) + flaps(U, 1) + flaps(U, -1) + shell(U) + rect(U.X(32.4), y - 25, 3 * k, 6, '#59666F', sw=1)
    b += ''.join(rect(U.X(30 - i * 5), 62 - i * 9, 26, 3.4, '#D9B25A' if i % 2 else '#C7CFD3', sw=.8) for i in range(4))
    b += text(X(34), 262, 'The lower part flies back to the tower', 15, PAPER, 'middle') + text(U.X(26), 262, 'The ship goes on to orbit', 15, PAPER, 'middle')
    S.spot(v, 1, [U.X(44), y - 26, 8 * k, 52], (U.X(47), y - 4))
    S.spot(v, 2, [U.X(37.5), y - 45, 7.2 * k, 90], (U.X(42), 88), (U.X(41), y - 37))
    S.spot(v, 4, [U.X(32.2), y - 27, 3.4 * k, 10], (U.X(35), 100), (U.X(33.8), y - 22))
    S.spot(v, 8, [U.X(1), y - 54, 13 * k, 108], (U.X(3), 76), (U.X(5), y - 46))
    S.spot(v, 9, [U.X(0), y + 7, 46 * k, 26], (U.X(20), y + 19))
    S.spot(v, 10, [U.X(-.6), y - 29, 3.4 * k, 58], (U.X(-3), 226), (U.X(.4), y + 20))
    S.spot(v, 11, [X(66), y - h, 6 * k, 2 * h], (X(69.5), 96), (X(69), y - 26))
    S.spot(v, 12, [X(61.2), y - 53, 1.7 * k, 106], (X(62), 80), (X(62), y - 46))
    S.spot(v, 13, [X(58.4), y - 38, 1.8 * k, 12], (X(55), 94), (X(59), y - 33))
    S.spot(v, 14, [X(41), y - h, 25 * k, 2 * h], (X(51), y))
    S.spot(v, 16, [X(3.6), y - h, 37 * k, 2 * h], (X(22), y))
    S.spot(v, 17, [X(0), y - h, 3 * k, 2 * h], (16, 96), (X(1), y - 26))
    S.svg(v, 340, b)


if __name__ == '__main__':
    for draw in (outside, cut, base, apart):
        draw()
    S.publish(T, group='real', label='Starship', title='Starship', kicker='United States, since 2023. Flying today, and still being developed',
              intro='The largest and strongest rocket that has flown. Both parts are meant to come back and fly again. On 21 and 22 December 2026 the arms of the launch tower caught first the lower part and then the ship.',
              facts=[('Length', '124 m'), ('Width', '9 m'), ('Weight at launch', 'about 5,000 t'), ('Thrust at launch', '80,800 kN'), ('Payload to low orbit', 'more than 100 t, if both parts come back (the maker’s figure)'), ('Stages', '2, both are meant to fly again'), ('Fuel', 'Methane and liquid oxygen'), ('First flight', '20 April 2023'), ('First time in orbit', '28 September 2026')],
              story='history/starship', sources=[['SpaceX: Starship', 'https://www.spacex.com/vehicles/starship/'], ['The Next Web: Flight 16', 'https://thenextweb.com/news/starship-flight-16-booster-catch-ship-tuesday-operational'], ['CNN: Flight 14 reaches orbit', 'https://www.cnn.com/2026/09/28/science/live-news/spacex-starship-flight-14-launch'], ['Teslarati: What is new in the third version', 'https://www.teslarati.com/spacex-unveils-sweeping-starship-v3-upgrades-ahead-may-19-launch/'], ['Wikipedia: SpaceX Starship', 'https://en.wikipedia.org/wiki/SpaceX_Starship']])
