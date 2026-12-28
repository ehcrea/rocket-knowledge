"""The V-2 of 1944: three drawings, its numbered parts and its facts. It has one stage, so there is no "Stages apart".

    python3 tools/drawings/v2.py
"""
from rocketkit import *

T = {
    1: ('Warhead', 'Almost a tonne of explosives. This is what the rocket was built for: it was a weapon, fired at cities.'),
    2: ('Control compartment', 'Held spinning gyroscopes, which keep pointing the same way. They noticed when the rocket began to lean, and steering corrected it. Every large rocket since then has needed something like this.'),
    3: ('Alcohol tank', 'The fuel was alcohol mixed with water. The water made the fire less hot, so that the engine could survive it.'),
    4: ('Liquid oxygen tank', 'Oxygen, kept liquid at about −183 °C. Because the rocket carries its own oxygen, the engine also works above the air.'),
    5: ('Outer skin', 'A shell of thin steel over a frame. The tanks hung inside it. Later rockets saved much weight by letting the tank wall itself be the outside.'),
    6: ('Fuel pipe', 'Brought the alcohol from the upper tank, straight through the oxygen tank, down to the pump.'),
    7: ('Turbopump', 'Two pumps turned by one steam turbine. In about a minute they moved almost 9 tonnes of alcohol and oxygen. A pump like this is still the heart of most large rocket engines.'),
    8: ('Combustion chamber', 'Here alcohol and oxygen burned at more than 2,500 °C. It was the first large liquid-fuel rocket engine in the world, with a thrust of 25 tonnes.'),
    9: ('Cooled wall', 'The engine had a double wall. The alcohol flowed through the gap first and carried heat away, and only then was it burned. Engines still use this idea.'),
    10: ('Nozzle', 'Turned the hot gas into a fast jet. After about a minute the engine stopped, and the rocket flew on like a thrown stone.'),
    11: ('Tail fins', 'Four fins kept the nose pointing forwards in the air, like the feathers of an arrow. Without air they do nothing.'),
    12: ('Rudders on the fins', 'Small flaps at the tips of the fins. They only help when air flows past fast enough.'),
    13: ('Jet vanes', 'Four small vanes of graphite, right in the hot jet. They turned the jet a little, and so steered the rocket when it was still too slow for its fins. Today the whole engine is usually turned instead.'),
}
S = Sheets('v2')
SKIN = curve([(.35, .62), (1.6, .68), (3.2, .755), (4.9, .82), (6.6, .825), (8.2, .81), (9.8, .74), (11.2, .59), (12.5, .36), (13.5, .13), (14, 0)])


def rad(m):
    for (a, p), (b, q) in zip(SKIN, SKIN[1:]):
        if a <= m <= b:
            return p + (q - p) * (m - a) / (b - a)
    return .62


def upto(a, b, dr=0):
    return [(a, rad(a) - dr)] + [(m, max(0, r - dr)) for m, r in SKIN if a < m < b] + [(b, max(0, rad(b) - dr))]


FIN = [(4.15, .8), (3, 1.05), (1.7, 1.56), (1.1, 1.78), (0, 1.78), (0, .8), (.35, .62), (1.6, .66), (3.2, .74)]


def greens(p):
    return '<defs>' + shade(p + 'gr', [(0, '#6F7A66'), (.2, '#A9B49C'), (.5, '#7F8B73'), (1, '#3C4537')]) + shade(p + 'fn', [(0, '#8A957D'), (1, '#5A6450')]) + '</defs>'


def shell(B, whole=True):
    o = B.flat(FIN, B.g('fn')) + B.flat([(m, -y) for m, y in FIN], B.g('fn'))
    for s in (1, -1):
        o += B.flat([(-.06, s * 1.3), (.42, s * 1.3), (.42, s * 1.76), (-.06, s * 1.76)], '#4A5343', w=1.1)
    if whole:
        o += B.bell(.25, 1.2, .14, .37, B.g('bz')) + B.turned(SKIN, B.g('gr'))
        o += B.flat([(4.05, .05), (1.7, .07), (0, .09), (0, -.09), (1.7, -.07), (4.05, -.05)], '#4F5947', w=1)
        o += B.seams([2, 3.4, 4.5, 7.4, 10.4, 11.8], rad, '#2F382B', 1)
    return o


def outside():
    v, B = 'out', Body(61, 72, 152, 'vo')
    X, Y = B.X, B.Y
    b = defs('vo') + greens('vo') + hall('vo', 276)
    b += '<ellipse cx="480" cy="296" rx="420" ry="9" fill="#141B27" opacity=".5"/>'
    for m in (5.2, 9.2):
        b += path(f'M{f(X(m) - 30)} 298 L{f(X(m) - 20)} {f(Y(-.55))} Q{f(X(m))} {f(Y(-1.05))} {f(X(m) + 20)} {f(Y(-.55))} L{f(X(m) + 30)} 298 Z', '#39465A')
    b += shell(B) + person(968, 318, 1.75 * 61)
    S.spot(v, 1, [X(11.8), Y(.5), 2.2 * 61, 61], (X(12.5), 152))
    S.spot(v, 2, [X(10.4), Y(.7), 1.4 * 61, 85], (X(11.1), 152))
    S.spot(v, 5, [X(4.5), Y(.83), 5.9 * 61, 101], (X(6.6), 152))
    S.spot(v, 11, [X(0), Y(1.78), 4.15 * 61, 66], (X(1.9), Y(1.2)))
    S.spot(v, 12, [X(-.06), Y(1.76), .48 * 61, 28], (26, 40), (X(.15), Y(1.55)))
    S.spot(v, 10, [X(.2), Y(.38), 12, 46], (28, 152), (X(.3), 152))
    S.svg(v, 340, b)


def cut():
    v, B = 'cut', Body(63, 58, 220, 'vc')
    X, Y = B.X, B.Y
    b = defs('vc') + greens('vc') + plan_grid('vc')
    b += shell(B, False) + B.turned(SKIN, B.g('gr')) + B.turned(upto(.5, 13.9, .055), '#1A2836', '#0B1722', 1)
    # warhead and control compartment
    b += B.turned(upto(11.8, 13.75, .09), '#7B4A3A') + B.turned(upto(10.4, 11.72, .09), '#2D4152')
    for x, y in ((10.75, .3), (10.75, -.3), (11.25, .22), (11.25, -.22)):
        b += circ(X(x), Y(y), 9.5, '#C7CFD3') + circ(X(x), Y(y), 3, INK, None) + path(f'M{f(X(x) - 9)} {f(Y(y))} h18', w=1)
    b += B.tank(7.75, 10.15, .64, 'fu', bow=.18, bow1=.12) + B.tank(4.75, 7.35, .7, 'lx', bow=.18, bow1=.14)
    b += rect(X(3.5), Y(.075), X(7.75) - X(3.5), .15 * 63, B.g('mt'), sw=1)
    # pump with its steam turbine
    b += rect(X(2.9), Y(.42), .62 * 63, .84 * 63, B.g('mt'), rx=6) + circ(X(3.2), Y(.2), 10, FUEL) + circ(X(3.2), Y(-.2), 10, LOX) + circ(X(3.2), Y(0), 6, PAPER)
    b += circ(X(4.05), Y(.42), 13, '#C7CFD3') + circ(X(4.05), Y(-.42), 13, '#C7CFD3')
    # engine with its double wall
    out = curve([(.3, .37), (.8, .28), (1.25, .17), (1.5, .24), (1.9, .43), (2.3, .47), (2.62, .36), (2.72, 0)], 6)
    b += B.turned([(m, r + (.05 if r else 0)) for m, r in out], FUEL) + B.turned(out, '#F08A3C', w=1) + B.turned([(m, r * .72) for m, r in out], '#FFD58A', None)
    for i in (-2, -1, 0, 1, 2):
        b += circ(X(2.68 - abs(i) * .035), Y(i * .13), 4.4, STEEL, sw=1)
    for s in (1, -1):
        b += B.flat([(-.02, s * .16), (.24, s * .16), (.24, s * .3), (-.02, s * .3)], '#23282D', PAPER, 1)
    for i, (c, n) in enumerate(((LOX, 'Liquid oxygen'), (FUEL, 'Alcohol and water'))):
        b += rect(700, 352 + i * 28, 15, 15, c, PAPER, 1, 3) + text(724, 365 + i * 28, n, 15, PAPER)
    S.spot(v, 1, [X(11.8), Y(.5), 2 * 63, 63], (X(12.5), 220))
    S.spot(v, 2, [X(10.4), Y(.66), 1.32 * 63, 83], (X(11), 128), (X(11), Y(.42)))
    S.spot(v, 3, [X(7.6), Y(.64), 2.7 * 63, 81], (X(9), 220))
    S.spot(v, 4, [X(4.6), Y(.7), 2.9 * 63, 88], (X(6), 196))
    S.spot(v, 5, [X(4.5), Y(.83), 5.9 * 63, 105], (X(7.6), 120), (X(7.6), Y(.79)))
    S.spot(v, 6, [X(3.5), Y(.1), 4.3 * 63, 13], (X(5.2), 312), (X(5.2), 220))
    S.spot(v, 7, [X(2.85), Y(.46), .72 * 63, 58], (X(4), 118), (X(3.35), Y(.3)))
    S.spot(v, 8, [X(1.4), Y(.53), 1.35 * 63, 67], (X(2.05), 220))
    S.spot(v, 9, [X(1.7), Y(.53), 1 * 63, 9], (X(2.55), 84), (X(2.2), Y(.49)))
    S.spot(v, 10, [X(.25), Y(.43), 1.05 * 63, 54], (X(.72), 220))
    S.spot(v, 11, [X(0), Y(1.78), 4.15 * 63, 66], (X(1.5), Y(1.25)))
    S.spot(v, 12, [X(-.06), Y(1.76), .48 * 63, 29], (24, 72), (X(.12), Y(1.5)))
    S.spot(v, 13, [X(-.05), Y(.31), 19, 39], (24, 270), (X(.1), Y(-.23)))
    S.svg(v, 440, b)


def base():
    v, cx, cy, s = 'base', 500, 220, 108
    b = '<defs><radialGradient id="vbn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#120E0C"/><stop offset=".3" stop-color="#2A1F19"/><stop offset=".36" stop-color="#6B4F3B"/><stop offset=".92" stop-color="#C9A27E"/><stop offset="1" stop-color="#6E543F"/></radialGradient></defs>' + defs('vb') + greens('vb') + plan_grid('vb')
    for a in range(0, 360, 90):
        b += f'<g transform="rotate({a} {cx} {cy})">' + rect(cx - 9, cy - 1.78 * s, 18, 1.2 * s, '#7F8B73') + rect(cx - 6, cy - 1.76 * s, 12, .46 * s, '#4A5343') + '</g>'
    b += circ(cx, cy, .825 * s, '#8C987F', sw=2) + circ(cx, cy, .62 * s, '#3C4537') + circ(cx, cy, .37 * s, 'url(#vbn)', sw=1.8) + circ(cx, cy, .13 * s, '#080606', '#C9A27E', 1)
    for a in range(0, 360, 90):
        b += f'<g transform="rotate({a} {cx} {cy})">' + rect(cx - 4, cy - .5 * s, 8, .28 * s, '#23282D', PAPER, 1) + '</g>'
    S.spot(v, 11, [cx + .8 * s, cy - 12, 1 * s, 24], (cx + 1.15 * s, cy))
    S.spot(v, 12, [cx - 9, cy - 1.78 * s, 18, 52], (cx + 78, cy - 178), (cx, cy - 1.55 * s))
    S.spot(v, 5, [cx - .83 * s, cy - .83 * s, 1.66 * s, 1.66 * s], (cx + 128, cy + 108), (cx + 54, cy + 54))
    S.spot(v, 10, [cx - 40, cy - 40, 80, 80], (cx, cy))
    S.spot(v, 13, [cx - .5 * s, cy - 6, .29 * s, 12], (cx - 128, cy + 92), (cx - .38 * s, cy))
    S.svg(v, 440, b)


for draw in (outside, cut, base):
    draw()
S.publish(T, group='real', label='V-2', title='V-2', kicker='Germany, 1944',
          intro='The first large rocket with liquid fuel, and the first object made by people to reach space, in a test in June 1944. It was also a weapon of Nazi Germany. Prisoners of a concentration camp were forced to build it, and more people died making it than were killed by it.',
          facts=[('Length', '14 m'), ('Width', '1.65 m, 3.6 m with fins'), ('Weight at launch', '12.5 to 13 t'), ('Thrust at launch', '245 kN'), ('Stages', '1'), ('Fuel', 'Alcohol and liquid oxygen'), ('Highest speed', '1.6 km/s'), ('First successful flight', '3 October 1942')],
          story='history/v2', sources=[['Smithsonian: Wonder weapons and slave labor', 'https://airandspace.si.edu/stories/editorial/wonder-weapons-and-slave-labor'], ['US Holocaust Memorial Museum: Dora-Mittelbau', 'https://encyclopedia.ushmm.org/content/en/article/dora-mittelbau-overview'], ['Smithsonian: V-2 combustion chamber', 'https://www.si.edu/object/rocket-engine-combustion-chamber-v-2:nasm_A19601992000'], ['Directory of U.S. rockets: V-2', 'https://www.designation-systems.net/dusrm/app4/v-2.html']])
