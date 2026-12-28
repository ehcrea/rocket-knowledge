"""One of the seven engines of our rocket's first stage: outside and cut open, its numbered parts and its facts.

    python3 tools/drawings/motor.py

In metres: along from the end of the nozzle, up from its centre line. tools/m3d/motor.js uses the same metres and numbers.
"""
from lessonkit import N, pipe
from rocketkit import *

T = {
    1: ('Swivel joint', 'The engine hangs from this joint and can tilt a few degrees to every side. That is how the rocket is steered. All the thrust goes through it into the rocket.'),
    2: ('Steering cylinders', 'Two strong cylinders that push and pull the engine to the side. The flight computers command them many times a second.'),
    3: ('Fuel inlet', 'Kerosene comes down from the tank through this wide pipe, at only about 3 bar.'),
    4: ('Oxygen inlet', 'Liquid oxygen arrives here at about −183 °C. The pipe has a flexible piece, so that the engine can move.'),
    5: ('Fuel pump', 'A wheel with curved blades that spins many thousand times a minute. It throws the kerosene outward and so raises its pressure to more than 125 bar.'),
    6: ('Oxygen pump', 'Does the same for the oxygen. It sits on the same shaft as the fuel pump, so one turbine drives both.'),
    7: ('Turbine', 'A wheel with blades, spun by hot gas. It gives the pumps 9,800 kW, as much as about 130 small cars.'),
    8: ('Gas generator', 'A small chamber of its own. A little fuel burns here with too little oxygen, so that the gas stays cool enough for the turbine.'),
    9: ('Turbine exhaust', 'The gas from the turbine leaves through this pipe. It still gives a little push, but much less than the main jet.'),
    10: ('Main valves', 'One for the fuel and one for the oxygen. They open in exactly the right order at the start, and they close to stop the engine.'),
    11: ('Oxygen dome', 'Spreads the oxygen evenly over the whole injector below it.'),
    12: ('Injector', 'A plate full of small holes. It breaks fuel and oxygen into fine jets that meet, mix and burn.'),
    13: ('Combustion chamber', 'Here it is about 3,400 °C, at a pressure of 125 bar. Every second 393 kg of fuel and oxygen burn in it.'),
    14: ('Throat', 'The narrowest place. The gas reaches the speed of sound here, and the wall gets hotter than anywhere else.'),
    15: ('Cooling channels', 'The wall is hollow. Kerosene flows through narrow channels in it before it is burned, and carries the heat away.'),
    16: ('Nozzle', 'Gets wider towards the end, so that the gas spreads out and becomes faster still: 3.0 km/s. At the end it is 1.0 m wide.'),
}
assert round(N['q']) == 393 and round(N['pump'] / 1e5) * 100 == 9800 and round(N['d1'], 1) == 1.0 and round(N['end']['v'] / 1e3, 1) == 3.0
S = Sheets('motor')
K, X0, Y0 = 268, 150, 283
WALL = curve([(0, .52), (.3, .46), (.6, .35), (.9, .22), (1.07, .15), (1.15, .134), (1.24, .16), (1.36, .21), (1.75, .21)], 6)
P = .66  # the shaft of the pumps, metres above the centre line
HOT = '#F08A3C'


def rad(m):
    for (a, p), (b, q) in zip(WALL, WALL[1:]):
        if a <= m <= b:
            return p + (q - p) * (m - a) / (b - a)
    return .21


class Eng(Body):
    def off(self, m0, m1, y0, y1, fill, rx=3, w=1.4):
        return rect(self.X(m0), self.Y(y1), (m1 - m0) * self.s, (y1 - y0) * self.s, fill, INK, w, rx)

    def tubes(self, pts, c, w):
        return pipe('M' + ' L'.join(f'{f(self.X(a))} {f(self.Y(b))}' for a, b in pts), c, w * self.s)


def ground(p):
    b = defs(p) + plan_grid(p) + '<defs>' + shade(p + 'cu', [(0, '#6B4230'), (.25, '#D79A6E'), (.55, '#A8694A'), (1, '#4A2B1E')]) + shade(p + 'hg', [(0, '#F2793A'), (.5, '#FFD58A'), (1, '#F2793A')]) + '</defs>'
    x = X0
    return b + path(f'M{x} 24 V36 M{x} 30 H{x + K} M{x + K} 24 V36', stroke=PAPER, w=1.6) + text(x + K / 2, 20, '1 m', 15, PAPER, 'middle')


def around(B, cut):
    """Everything around the nozzle; behind it comes the frame of the rocket."""
    g = B.g
    o = B.off(2.13, 2.2, -.45, .98, g('mt'), 2)
    # wide pipes from the tanks, with a flexible piece in the oxygen pipe
    o += B.tubes([(2.13, .83), (1.62, .83), (1.62, .7)], LOX, .13) + B.tubes([(2.13, .45), (1.86, .45), (1.86, .33), (1.44, .33), (1.44, .5)], FUEL, .085)
    o += path(' '.join(f'M{f(B.X(m))} {f(B.Y(.905))} V{f(B.Y(.755))}' for m in (1.84, 1.88, 1.92, 1.96)), stroke=INK, w=2.4)
    # from the pumps to the engine
    o += B.tubes([(1.3, .52), (1.05, .5), (.72, .53), (.2, .56), (.12, .53)], FUEL, .06)
    o += B.tubes([(.94, .7), (.62, .8), (.1, .8)], '#8E9CA5', .11)
    # pumps on one shaft
    if cut:
        o += B.off(1.52, 1.76, P - .17, P + .17, g('mt'), 9) + B.off(1.55, 1.73, P - .14, P + .14, LOX, 7, 1) + B.off(1.25, 1.49, P - .17, P + .17, g('mt'), 9) + B.off(1.28, 1.46, P - .14, P + .14, FUEL, 7, 1) + B.off(.9, 1.16, P - .15, P + .15, g('mt'), 8) + B.off(.93, 1.13, P - .12, P + .12, HOT, 5, 1)
        o += B.off(.92, 1.74, P - .018, P + .018, '#DDE4E7', 2, 1)
        for m in (1.62, 1.36):
            o += B.flat([(m - .05, P + .11), (m + .04, P + .04), (m + .04, P - .04), (m - .05, P - .11)], '#F3F0E8', w=1.1)
        for m in (.98, 1.07):
            o += B.off(m - .015, m + .015, P - .11, P + .11, '#F3F0E8', 1, 1)
    else:
        for a, b, c in ((1.52, 1.76, 'mt'), (1.25, 1.49, 'mt'), (.9, 1.16, 'bz')):
            o += B.off(a, b, P - .17, P + .17, g(c), 10) + path(f'M{f(B.X(a) + 8)} {f(B.Y(P + .15))} V{f(B.Y(P - .15))} M{f(B.X(b) - 8)} {f(B.Y(P + .15))} V{f(B.Y(P - .15))}', stroke='#59666F', w=1.2)
        o += B.off(1.16, 1.25, P - .09, P + .09, g('mt'), 2) + B.off(1.49, 1.52, P - .09, P + .09, g('mt'), 1)
    # the gas generator above the turbine
    o += B.tubes([(1.14, .95), (1.03, .95), (1.03, .82)], '#B98A5E', .07) + B.off(1.12, 1.34, .875, 1.005, g('bz') if not cut else '#8D9AA2', 9)
    if cut:
        o += B.off(1.15, 1.31, .9, .98, HOT, 7, 1)
    return o


def ahead(B):
    """Drawn over the nozzle: oxygen to the dome, valves, joint and steering cylinder."""
    g = B.g
    o = B.tubes([(1.7, .52), (1.7, .4), (1.86, .28), (1.86, .13)], LOX, .075)
    for m, y in ((1.7, .4), (.72, .53)):
        o += circ(B.X(m), B.Y(y), .062 * K, g('nv'), INK, 1.5) + path(f'M{f(B.X(m) - 9)} {f(B.Y(y) - 9)} l18 18 m0 -18 l-18 18', stroke=PAPER, w=2)
    o += B.off(1.92, 2.0, -.09, .09, g('mt'), 3) + circ(B.X(2.03), B.Y(0), .055 * K, STEEL, INK, 1.6) + B.off(2.06, 2.13, -.12, .12, g('mt'), 2)
    o += path(f'M{f(B.X(1.3))} {f(B.Y(-.2))} L{f(B.X(2.13))} {f(B.Y(-.38))}', stroke=INK, w=22) + path(f'M{f(B.X(1.3))} {f(B.Y(-.2))} L{f(B.X(2.13))} {f(B.Y(-.38))}', stroke='#DDE4E7', w=8) + path(f'M{f(B.X(1.62))} {f(B.Y(-.27))} L{f(B.X(2.1))} {f(B.Y(-.373))}', stroke='#7F8C94', w=19)
    return o


def outside():
    v, B = 'out', Eng(K, X0, Y0, 'eo')
    X, Y = B.X, B.Y
    b = ground('eo') + around(B, False) + B.turned(WALL, B.g('cu')) + B.turned([(1.75, .235), (1.82, .235), (1.9, .12), (1.92, .07)], B.g('mt')) + B.seams([.2, .4, .6, .8], rad, '#4A2B1E', 1.2)
    b += B.off(.08, .16, -.545, .545, B.g('mt'), 7) + B.off(1.34, 1.4, -.235, .235, B.g('mt'), 3) + B.off(1.72, 1.78, -.25, .25, B.g('mt'), 3) + ahead(B)
    spots(v, B, False)
    S.svg(v, 440, b)


def cut():
    v, B = 'cut', Eng(K, X0, Y0, 'ec')
    X, Y = B.X, B.Y
    b = ground('ec') + around(B, True)
    outer = [(m, r + .034) for m, r in WALL]
    b += B.off(.08, .16, -.565, .565, B.g('mt'), 7) + B.turned(outer, '#8D9AA2') + B.turned([(m, r + .024) for m, r in WALL], FUEL, INK, 1) + B.turned([(m, r + .009) for m, r in WALL], '#C27B50', INK, 1) + B.turned(WALL, 'url(#echg)', INK, 1.1)
    b += B.turned([(1.75, .245), (1.83, .245), (1.91, .13), (1.93, .07)], '#8D9AA2') + B.turned([(1.79, .21), (1.82, .21), (1.89, .1)], LOX, w=1) + B.off(1.735, 1.79, -.21, .21, '#5C6B75', 0, 1.2)
    b += path(' '.join(f'M{f(X(1.73))} {f(Y(i * .033))} H{f(X(1.795))}' for i in range(-5, 6)), stroke='#DDE4E7', w=2.4) + path(' '.join(f'M{f(X(1.7))} {f(Y(i * .066))} H{f(X(1.62))}' for i in range(-2, 3)), stroke='#FFF3CF', w=3, extra='opacity=".9"')
    b += path(f'M{f(X(1.0))} {f(Y(0))} H{f(X(.16))} M{f(X(.6))} {f(Y(.14))} L{f(X(.14))} {f(Y(.27))} M{f(X(.6))} {f(Y(-.14))} L{f(X(.14))} {f(Y(-.27))}', stroke='#FFFFFF', w=2.4, extra='opacity=".7" stroke-dasharray="14 9"') + ahead(B)
    for i, (c, n) in enumerate(((LOX, 'Liquid oxygen'), (FUEL, 'Kerosene'), (HOT, 'Hot gas'))):
        b += rect(790, 336 + i * 28, 15, 15, c, PAPER, 1, 3) + text(814, 349 + i * 28, n, 15, PAPER)
    spots(v, B, True)
    S.svg(v, 440, b)


def spots(v, B, cut):
    X, Y = B.X, B.Y
    box = lambda a, b, lo, hi: [X(a), Y(hi), (b - a) * K, (hi - lo) * K]
    at = lambda m, y: (X(m), Y(y))
    S.spot(v, 1, box(1.92, 2.13, -.12, .12), (X(2.2) + 44, Y(0)), at(2.04, 0))
    S.spot(v, 2, box(1.3, 2.13, -.42, -.18), at(1.6, -.42), at(1.72, -.29))
    S.spot(v, 3, box(1.4, 2.13, .28, .52), (X(2.2) + 44, Y(.45)), at(2.05, .45))
    S.spot(v, 4, box(1.56, 2.13, .72, .9), (X(2.2) + 44, Y(.83)), at(2.05, .83))
    S.spot(v, 5, box(1.25, 1.49, P - .17, P + .17), at(1.37, P))
    S.spot(v, 6, box(1.52, 1.76, P - .17, P + .17), at(1.64, P))
    S.spot(v, 7, box(.9, 1.16, P - .17, P + .17), at(1.03, P))
    S.spot(v, 8, box(1.12, 1.34, .87, 1.01), at(1.45, .97), at(1.3, .94))
    S.spot(v, 9, box(.1, .9, .73, .87), at(.4, .8))
    S.spot(v, 10, box(1.63, 1.77, .33, .47), at(1.57, .4), at(1.66, .4))
    S.spot(v, 11, box(1.79 if cut else 1.78, 1.92, -.24, .24), at(1.99, .2), at(1.86, .12))
    S.spot(v, 13, box(1.24, 1.73, -.21, .21), at(1.5, 0))
    S.spot(v, 14, box(1.05, 1.25, -.17, .17), at(1.15, -.3), at(1.15, -.13)) if not cut else S.spot(v, 14, box(1.05, 1.25, -.13, .13), at(1.15, 0))
    S.spot(v, 16, box(0, 1.07, -.52, .52), at(.36, 0))
    if cut:
        S.spot(v, 12, box(1.73, 1.8, -.21, .21), at(1.93, -.21), at(1.77, -.12))
        S.spot(v, 15, box(.1, .7, -.56, -.33), at(.72, -.46), at(.6, -.375))


for draw in (outside, cut):
    draw()
S.publish(T, group='part', label='Rocket engine', title='Rocket engine', kicker='Our own design',
          intro='One of the seven engines of our first stage. It is not much taller than a person, and yet it could lift 110 tonnes: almost three full trucks. Follow the fuel from the pipe to the flame.',
          facts=[('Length', '2.1 m'), ('Width of the nozzle', '1.0 m'), ('Thrust at launch', '1,086 kN'), ('Fuel and oxygen', '393 kg every second'), ('Pressure in the chamber', '125 bar'), ('Heat in the chamber', 'about 3,400 °C'), ('Speed of the gas', '3.0 km/s at the end of the nozzle'), ('Fuel', 'Kerosene and liquid oxygen')])
