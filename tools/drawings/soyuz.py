"""The Soyuz as it carries people: four drawings, its numbered parts and its facts.

    python3 tools/drawings/soyuz.py
"""
from rocketkit import *

T = {
    1: ('Escape tower', 'A small rocket on top that pulls the cabin away when something goes wrong. The crew of 1983 owed their lives to it.'),
    2: ('Fairing', 'A shell around the spacecraft that keeps the wind off. Once the air is thin enough, it splits in two and falls away.'),
    3: ('Orbital module', 'An extra room for the crew in orbit. It is thrown away before landing and burns up in the air.'),
    4: ('Descent module', 'Three people sit here, close together, during launch and landing. It is the only part that comes back to the ground.'),
    5: ('Service module', 'Carries the engine, the fuel and the solar panels of the spacecraft. The panels stay folded during launch.'),
    6: ('Folded grid fins', 'Four lattice fins, folded flat. They open only in an emergency, to keep the cabin steady while it is pulled away.'),
    7: ('Third-stage kerosene tank', 'The kerosene sits above the oxygen here, the other way round from the stages below.'),
    8: ('Third-stage oxygen tank', 'Liquid oxygen for the last four minutes of the flight to orbit.'),
    9: ('Third-stage engine', 'One engine with four chambers. It brings the spacecraft to orbit speed, almost nine minutes after launch.'),
    10: ('Open lattice', 'The third stage starts its engine while it is still attached. The hot gas escapes through the gaps in this lattice.'),
    11: ('Core oxygen tank', 'The widest part of the core. The upper ends of the four boosters lean against the narrower part below it.'),
    12: ('Core kerosene tank', 'The lower, narrow part of the core, with the four boosters around it.'),
    13: ('Core engine', 'Starts on the ground together with the boosters, but burns more than twice as long: almost five minutes.'),
    14: ('Boosters', 'Four boosters, each 19.6 m long. They burn for about two minutes. As they fall away together they draw a cross in the sky.'),
    15: ('Booster oxygen tank', 'Fills the narrow, pointed end of the booster.'),
    16: ('Booster kerosene tank', 'Fills the wide, lower part of the booster.'),
    17: ('Booster engine', 'One pump feeds four chambers. In the 1950s, one very large chamber burned too unevenly, and four smaller ones were the answer.'),
    18: ('Steering chambers', 'Twelve small chambers that can swivel. They steer the rocket, while the twenty large ones stand still.'),
    19: ('Booster fins', 'A small fin on each booster that helps with steering while there is air.'),
    20: ('Upper joint', 'The point of each booster rests in a socket on the core and pushes the rocket up from there. When the booster stops pushing, it slips out.'),
}
S = Sheets('soyuz')
CORE = [(1.6, 1.03), (13, 1.03), (18.4, 1.47), (20.4, 1.47), (26.6, 1.33)]
BOOST = [(1.5, 1.34), (8.3, 1.2), (15, .72), (18.9, .3), (19.6, .08)]
FAIR = [(34.4, 1.33), (35.4, 1.5), (40.2, 1.5), (42, 1.18), (43.4, .5)]
GREY, GREEN = '#C9CDC9', '#7E9088'
B0, TILT = 2.62, 3.0  # how far a booster's lower end stands from the middle, and how many degrees it leans inward


def tones(p):
    return '<defs>' + shade(p + 'gg', [(0, '#95A39B'), (.22, '#D3DAD3'), (.55, '#A3AFA8'), (1, '#4F5C56')]) + shade(p + 'or', [(0, '#C8662A'), (.25, '#F2A468'), (.6, '#DB7B38'), (1, '#8C4419')]) + '</defs>'


def booster(B, side, cut=False, lean=True):
    """side: 1 above, -1 below, 0 in front."""
    y = side * B0
    o = ''
    for q in (.62, -.62):
        o += B.motor(0, 1.75, .36, y + q, cut)
    o += B.motor(.2, 1.1, .17, y + side * 1.12 if side else y + 1.12, False)
    if side:
        o += B.flat([(.9, y + side * 1.2), (.9, side * 5.15), (1.9, side * 5.15), (3.3, y + side * 1.25)], B.g('gg'), w=1)
    body = B.turned(BOOST, B.g('gg'), y=y)
    if cut:
        body += B.turned([(a, max(.02, r - .06)) for a, r in BOOST], '#152534', '#0B1722', 1, y=y)
        body += B.turned([(2.6, 1.2), (8.2, 1.1)], B.g('fu'), y=y, w=1.3) + B.turned([(9, 1.05), (15, .63), (18.3, .28)], B.g('lx'), y=y, w=1.3)
    else:
        body += ''.join(path(f'M{f(B.X(m))} {f(B.Y(y + r))} V{f(B.Y(y - r))}', stroke='#4F5C56', w=.8) for m, r in ((2.5, 1.32), (8.3, 1.2), (12, .94), (15, .72)))
    o += body
    if not side:
        o += B.flat([(.9, .07), (3.3, .05), (3.3, -.05), (.9, -.07)], '#4F5C56', w=.8)
    if side and lean:
        return f'<g transform="rotate({f(side * TILT)} {f(B.X(0))} {f(B.Y(y))})">{o}</g>'
    return o


def core(B, cut=False):
    o = B.motor(0, 1.75, .36, .5, cut) + B.motor(0, 1.75, .36, -.5, cut)
    o += B.turned(CORE, B.g('gg'))
    if cut:
        o += B.turned([(m, r - .07) for m, r in CORE], '#152534', '#0B1722', 1)
        o += B.turned([(2.8, .93), (12.6, .93)], B.g('fu'), w=1.3) + B.turned([(13.6, 1), (18.4, 1.35), (20.4, 1.35), (25.6, 1.24)], B.g('lx'), w=1.3)
    else:
        o += B.seams([13, 20.4, 25.4], 1.2, '#4F5C56')
    return o


def lattice(B):
    X, Y = B.X, B.Y
    n = 6
    ys = [1.33 - 2.66 * i / n for i in range(n + 1)]
    return path(' '.join(f'M{f(X(26.6))} {f(Y(ys[i]))} L{f(X(27.9))} {f(Y(ys[i + 1]))} M{f(X(26.6))} {f(Y(ys[i + 1]))} L{f(X(27.9))} {f(Y(ys[i]))}' for i in range(n)), stroke='#D3DAD3', w=1.6)


def third(B, cut=False, engine=False):
    o = B.motor(26.7, 1.5, .33, .45, cut) + B.motor(26.7, 1.5, .33, -.45, cut) if engine or cut else ''
    o += B.turned([(27.9, 1.33), (34.4, 1.33)], B.g('gg'))
    if cut:
        o += B.turned([(28, 1.26), (34.3, 1.26)], '#152534', '#0B1722', 1) + B.tank(28.9, 31, 1.2, 'lx', bow=.25, level=1) + B.tank(31.7, 33.3, 1.2, 'fu', bow=.25, level=1)
        return o
    return o + B.seams([28.8, 31.4, 33.8], 1.33, '#4F5C56')


def tower(B):
    X, Y = B.X, B.Y
    o = B.turned([(43.4, .5), (44.6, .24), (48.6, .24), (49, .34), (49.5, 0)], B.g('wh'), w=1.1) + B.seams([45.6, 47.6], .24)
    for s in (1, -1):
        o += B.flat([(45.3, s * .24), (44.7, s * .55), (44.5, s * .42), (44.9, s * .2)], STEEL, w=1)
    return o


def craft(B):
    X, Y = B.X, B.Y
    o = B.bell(34.7, 35.2, .18, .4, B.g('mt')) + B.turned([(35.2, 1.25), (35.8, 1.2), (36.4, 1.08), (37.4, 1.05)], '#8E9CA5')
    for s in (1, -1):
        o += rect(X(35.5), Y(s * 1.27 + .06), 1.8 * B.s, .13 * B.s, '#2F5F8F', sw=.8)
    o += B.turned([(37.4, 1.05), (38, 1.06), (38.9, .82), (39.4, .42), (39.5, .4)], '#D5D8D4')
    o += B.turned(curve([(39.5, .42), (39.9, .92), (40.7, 1.1), (41.5, .92), (41.9, .42)], 5), '#8FB59A')
    return o


def fairing(B):
    o = B.turned(FAIR, B.g('wh')) + B.seams([35.4, 40.2], 1.45)
    X, Y = B.X, B.Y
    for s in (1, -1):
        o += rect(X(35.7), Y(s * 1.6 + .09), 2.2 * B.s, .18 * B.s, '#59666F', sw=.9)
    o += rect(X(35.7), Y(.55), 2.2 * B.s, 1.1 * B.s, '#59666F', sw=1) + path(' '.join(f'M{f(X(35.7 + i * .44))} {f(Y(.55))} V{f(Y(-.55))}' for i in range(1, 5)) + ' ' + ' '.join(f'M{f(X(35.7))} {f(Y(y))} H{f(X(37.9))}' for y in (-.18, .18)), stroke='#C9CFCF', w=.9)
    return o


def outside():
    v, k, y = 'out', 18.6, 146
    B = Body(k, 36, y, 'yo')
    X, Y = B.X, B.Y
    b = defs('yo') + tones('yo') + hall('yo', 276) + '<ellipse cx="450" cy="296" rx="420" ry="9" fill="#141B27" opacity=".5"/>'
    for m, r in ((4, 3.4), (22, 1.4), (33, 1.3)):
        b += path(f'M{f(X(m) - 20)} 298 L{f(X(m) - 13)} {f(Y(-r * .7))} H{f(X(m) + 13)} L{f(X(m) + 20)} 298 Z', '#39465A')
    b += core(B) + lattice(B) + B.motor(26.8, 1.1, .3, .45) + B.motor(26.8, 1.1, .3, -.45) + third(B) + fairing(B) + tower(B)
    b += booster(B, 1) + booster(B, -1) + booster(B, 0) + person(968, 318, 1.75 * k)
    S.spot(v, 14, [X(1.5), y - 1.34 * k, 18 * k, 2.68 * k], (X(9.6), y))
    S.spot(v, 17, [X(0), y - 1 * k, 1.7 * k, 2 * k], (24, 236), (X(.5), y + .62 * k))
    S.spot(v, 19, [X(.8), y - 5.3 * k, 2.7 * k, 1.5 * k], (X(5.4), 44), (X(2), y - 4.6 * k))
    S.spot(v, 20, [X(18.4), y - 1.9 * k, 1.8 * k, 12], (X(19.4), 84), (X(19.2), y - 1.6 * k))
    S.spot(v, 11, [X(19.8), y - 1.47 * k, 6.6 * k, 2.94 * k], (X(23), y))
    S.spot(v, 10, [X(26.6), y - 1.33 * k, 1.3 * k, 2.66 * k], (X(27.2), 84), (X(27.2), y - 1 * k))
    S.spot(v, 8, [X(28.8), y - 1.33 * k, 2.6 * k, 2.66 * k], (X(30.1), y))
    S.spot(v, 7, [X(31.4), y - 1.33 * k, 3 * k, 2.66 * k], (X(32.6), y))
    S.spot(v, 6, [X(35.7), y - .56 * k, 2.2 * k, 1.12 * k], (X(36.8), 206), (X(36.8), y + 5))
    S.spot(v, 2, [X(34.4), y - 1.5 * k, 9 * k, 3 * k], (X(39.8), y))
    S.spot(v, 1, [X(43.4), y - 10, 6.1 * k, 20], (X(46.6), 106), (X(46.6), y))
    S.svg(v, 340, b)


def cut():
    v, k, y = 'cut', 18.9, 214
    B = Body(k, 34, y, 'yc')
    X, Y = B.X, B.Y
    b = defs('yc') + tones('yc') + plan_grid('yc')
    b += lattice(B) + core(B, True) + third(B, True) + B.turned(FAIR, B.g('wh')) + B.turned([(34.5, 1.26), (35.4, 1.43), (40.2, 1.43), (41.95, 1.12), (43.2, .5)], '#152534', '#0B1722', 1) + craft(B) + tower(B)
    for s in (1, -1):
        b += rect(X(35.7), Y(s * 1.6 + .09), 2.2 * k, .18 * k, '#59666F', sw=.9)
    b += booster(B, 1, True) + booster(B, -1, True)
    for i, (c, n) in enumerate(((LOX, 'Liquid oxygen'), (FUEL, 'Kerosene'))):
        b += rect(700, 352 + i * 28, 15, 15, c, PAPER, 1, 3) + text(724, 365 + i * 28, n, 15, PAPER)
    lo = y + B0 * k
    S.spot(v, 14, [X(1.5), lo - 1.6 * k, 18 * k, 3.1 * k], (X(13), 330), (X(11), lo + .55 * k))
    S.spot(v, 15, [X(9), y - (B0 + 1.1) * k, 9.4 * k, 2.6 * k], (X(11.4), y - (B0 - .62) * k))
    S.spot(v, 16, [X(2.6), y - (B0 + 1.3) * k, 5.7 * k, 2.6 * k], (X(5.4), y - (B0 - .28) * k))
    S.spot(v, 17, [X(0), y - (B0 + 1) * k, 1.8 * k, 2.1 * k], (22, 96), (X(.6), y - (B0 + .58) * k))
    S.spot(v, 18, [X(.1), lo + .9 * k, 1.3 * k, .5 * k], (22, 332), (X(.8), lo + 1.1 * k))
    S.spot(v, 19, [X(.8), lo + 1 * k, 2.7 * k, 1.7 * k], (X(5), 338), (X(2), lo + 2 * k))
    S.spot(v, 13, [X(0), y - .9 * k, 1.8 * k, 1.8 * k], (X(1), y))
    S.spot(v, 12, [X(2.7), y - 1 * k, 10 * k, 2 * k], (X(7.4), y))
    S.spot(v, 11, [X(13.6), y - 1.4 * k, 12.1 * k, 2.8 * k], (X(21.6), y))
    S.spot(v, 20, [X(18.4), y - 1.95 * k, 1.8 * k, 14], (X(20), 146), (X(19.2), y - 1.6 * k))
    S.spot(v, 10, [X(26.6), y - 1.33 * k, 1.3 * k, 2.66 * k], (X(26.4), 146), (X(27.2), y - 1.1 * k))
    S.spot(v, 9, [X(26.6), y - .8 * k, 1.7 * k, 1.6 * k], (X(27.4), 284), (X(27.4), y + .5 * k))
    S.spot(v, 8, [X(28.7), y - 1.2 * k, 2.6 * k, 2.4 * k], (X(30), y))
    S.spot(v, 7, [X(31.4), y - 1.2 * k, 2.2 * k, 2.4 * k], (X(32.5), y))
    S.spot(v, 5, [X(34.7), y - 1.3 * k, 2.7 * k, 2.6 * k], (X(36.2), y))
    S.spot(v, 4, [X(37.4), y - 1.1 * k, 2.1 * k, 2.2 * k], (X(38.2), y))
    S.spot(v, 3, [X(39.5), y - 1.1 * k, 2.4 * k, 2.2 * k], (X(40.7), y))
    S.spot(v, 2, [X(34.4), y - 1.5 * k, 9 * k, 3 * k], (X(41.6), 146), (X(41), y - 1.32 * k))
    S.spot(v, 6, [X(35.7), y - 1.72 * k, 2.2 * k, 5], (X(36.8), 146), (X(36.8), y - 1.6 * k))
    S.spot(v, 1, [X(43.4), y - 11, 6.1 * k, 22], (X(46.6), 172), (X(46.6), y))
    S.svg(v, 440, b)


def base():
    v, cx, cy, s = 'base', 500, 220, 39
    b = '<defs><radialGradient id="ybn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#120E0C"/><stop offset=".3" stop-color="#2A1F19"/><stop offset=".36" stop-color="#6B4F3B"/><stop offset=".92" stop-color="#C9A27E"/><stop offset="1" stop-color="#6E543F"/></radialGradient></defs>' + defs('yb') + tones('yb') + plan_grid('yb')

    def bells(x, y, d, r=.36):
        return ''.join(circ(x + a * d * s, y + c * d * s, r * s, 'url(#ybn)', sw=1.4) for a in (1, -1) for c in (1, -1))

    def small(x, y):
        return circ(x, y, .16 * s, 'url(#ybn)', sw=1.2)

    for a in range(0, 360, 90):
        b += f'<g transform="rotate({a} {cx} {cy})">' + rect(cx - 3, cy - 5.15 * s, 6, 1.4 * s, '#93A39B') + circ(cx, cy - B0 * s, 1.34 * s, '#A9B4AC', sw=1.8) + circ(cx, cy - B0 * s, 1.24 * s, '#4F5C56', None) + bells(cx, cy - B0 * s, .46) + small(cx - .55 * s, cy - (B0 + 1) * s) + small(cx + .55 * s, cy - (B0 + 1) * s) + '</g>'
    b += circ(cx, cy, 1.18 * s, '#A9B4AC', sw=1.8) + circ(cx, cy, 1.1 * s, '#4F5C56', None) + bells(cx, cy, .4)
    for x, y in ((.95, 0), (-.95, 0), (0, .95), (0, -.95)):
        b += small(cx + x * s, cy + y * s)
    b += person(860, 330, 1.75 * s)
    S.spot(v, 13, [cx - .8 * s, cy - .8 * s, 1.6 * s, 1.6 * s], (cx, cy))
    S.spot(v, 14, [cx + (B0 - 1.34) * s, cy - 1.34 * s, 2.68 * s, 2.68 * s], (cx + 150, cy + 90), (cx + (B0 + .85) * s, cy + .9 * s))
    S.spot(v, 17, [cx - .85 * s, cy - (B0 + .85) * s, 1.7 * s, 1.7 * s], (cx, cy - B0 * s))
    S.spot(v, 18, [cx - .75 * s, cy - (B0 + 1.2) * s, .4 * s, .4 * s], (cx - 98, cy - 158), (cx - .55 * s, cy - (B0 + 1) * s))
    S.spot(v, 19, [cx - 5.15 * s, cy - 4, 1.2 * s, 8], (cx - 190, cy - 56), (cx - 4.7 * s, cy))
    S.svg(v, 440, b)


def apart():
    v, k, y = 'apart', 13.6, 166
    b = defs('ya') + tones('ya') + space('ya')
    at = lambda gap, yy=y: Body(k, 30 + gap, yy, 'ya')
    A, C, D, E = at(0), at(46), at(124), at(196)
    for s in (1, -1):  # the boosters fall outward
        b += f'<g transform="rotate({s * 13} {f(A.X(4))} {f(y - s * 82)})">' + booster(at(0, y - s * 78 + s * B0 * k), s, lean=False) + '</g>'
    b += core(C) + lattice(C) + third(D, engine=True)
    for s in (1, -1):
        b += f'<g transform="rotate({-s * 16} {f(E.X(34.6))} {f(E.Y(s * 2))})">' + E.flat([(34.6, s * 3.2), (35.4, s * 3.4), (40.2, s * 3.4), (42, s * 3.08), (43.4, s * 2.4), (43.4, s * 2), (34.6, s * 2)], E.g('wh')) + '</g>'
    b += craft(E) + tower(at(212))
    b += text(A.X(11), 26, 'Boosters', 15, PAPER, 'middle') + text(C.X(20), 132, 'Core', 15, PAPER, 'middle') + text(D.X(31), 126, 'Third stage', 15, PAPER, 'middle') + text(E.X(38), 284, 'Spacecraft', 15, PAPER, 'middle')
    H = at(212)
    S.spot(v, 14, [A.X(.5), 40, 19 * k, 84], (A.X(7.4), 82))
    S.spot(v, 17, [A.X(-1), 40, 3 * k, 60], (24, 118), (A.X(.2), 76))
    S.spot(v, 20, [A.X(17.6), 106, 2.6 * k, 40], (A.X(20.6), 96), (A.X(18.9), 126))
    S.spot(v, 13, [C.X(0), y - .9 * k, 1.8 * k, 1.8 * k], (C.X(-1.6), y), (C.X(.6), y - 5))
    S.spot(v, 12, [C.X(2), y - 1.03 * k, 11 * k, 2.06 * k], (C.X(7), y))
    S.spot(v, 11, [C.X(13), y - 1.47 * k, 13.5 * k, 2.94 * k], (C.X(20.4), y))
    S.spot(v, 10, [C.X(26.6), y - 1.33 * k, 1.3 * k, 2.66 * k], (C.X(27.4), 212), (C.X(27.2), y + 10))
    S.spot(v, 9, [D.X(26.6), y - .8 * k, 1.5 * k, 1.6 * k], (D.X(26.2), 122), (D.X(27.2), y - 6))
    S.spot(v, 8, [D.X(28.8), y - 1.33 * k, 2.6 * k, 2.66 * k], (D.X(30), y))
    S.spot(v, 7, [D.X(31.4), y - 1.33 * k, 3 * k, 2.66 * k], (D.X(32.8), y))
    S.spot(v, 2, [E.X(34.2), y - 6.6 * k, 9.6 * k, 5 * k], (E.X(39), y - 4 * k))
    S.spot(v, 5, [E.X(34.7), y - 1.3 * k, 2.7 * k, 2.6 * k], (E.X(36), 246), (E.X(36.2), y + 8))
    S.spot(v, 4, [E.X(37.4), y - 1.1 * k, 2.1 * k, 2.2 * k], (E.X(38.4), 246), (E.X(38.3), y + 8))
    S.spot(v, 3, [E.X(39.5), y - 1.1 * k, 2.4 * k, 2.2 * k], (E.X(40.9), 246), (E.X(40.7), y + 8))
    S.spot(v, 1, [H.X(43.4), y - 8, 6.1 * k, 16], (H.X(47), 122), (H.X(47), y))
    S.svg(v, 340, b)


for draw in (outside, cut, base, apart):
    draw()
S.publish(T, group='real', label='Soyuz', title='Soyuz', kicker='Soviet Union and Russia, since 1966',
          intro='No other family of rockets has flown so often. Soyuz grew out of the rocket that launched Sputnik in 1957, and it still carries people to the space station. The drawing shows it as it flies with a crew.',
          facts=[('Length', '49.5 m'), ('Width', '10.3 m with boosters'), ('Weight at launch', '310 t'), ('Thrust at launch', '4,150 kN'), ('Payload to low orbit', 'about 7 t'), ('Stages', '3, the first is four boosters'), ('Fuel', 'Kerosene and liquid oxygen'), ('First flight', '1966')],
          story='history/sputnik', sources=[['European Space Agency: Facts about the Soyuz', 'https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/PromISSe/Facts_about_the_Soyuz'], ['RussianSpaceWeb: Soyuz launch', 'https://www.russianspaceweb.com/soyuz_launch.html'], ['Wikipedia: Soyuz-FG', 'https://en.wikipedia.org/wiki/Soyuz-FG']])
