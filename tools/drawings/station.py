"""The International Space Station, simplified: two drawings and its numbered parts.

Metres as in tools/m3d/station.js: y the way it flies, from the rear port at 0; z up; x to its right, along the truss.

    python3 tools/drawings/station.py
"""
from rocketkit import *

T = {
    1: ('Main truss', 'The backbone, 109 m long. It carries the solar wings, the radiators, pumps and cables. The modules with air in them hang below its middle.'),
    2: ('Solar wings', 'Four pairs, each wing 34 m long and 12 m wide. Together they give 75 to 90 kW. The station is in the Earth’s shadow for up to 36 minutes of every orbit. Then batteries take over.'),
    3: ('Radiators', 'White panels that get rid of heat. There is no air to carry it away, so liquid ammonia brings the heat here, and the panels radiate it into space.'),
    4: ('Zvezda', 'The first living quarters, launched in July 2000. It has two small cabins, a table and a toilet. Its engines can lift the whole station when it has sunk a little.'),
    5: ('Rear port', 'Here cargo ships dock from behind. In the exercise “Dock with the station” you fly to this port.'),
    6: ('Zarya', 'The first part of the station, launched in November 1998. Today it is mostly a storeroom, with fuel tanks on the outside.'),
    7: ('Unity', 'A crossroads with six doors. Here the Russian part and the other parts meet. The crew often eats here together.'),
    8: ('Destiny', 'The American laboratory. It also holds many of the computers that run the station.'),
    9: ('Harmony', 'Joins the three laboratories. Four crew members have their cabins here, each about as large as a telephone box. At the front, capsules with new crews dock.'),
    10: ('Columbus', 'The European laboratory, in orbit since February 2008.'),
    11: ('Kibo', 'The Japanese laboratory, the largest room of the station. It has an outdoor platform for experiments and a small arm of its own.'),
    12: ('Tranquility', 'Holds machines that clean the air and turn used water into drinking water, and also a toilet and training machines.'),
    13: ('Cupola', 'A small dome with seven windows that looks down at the Earth. From here the crew takes photographs and guides the robot arm.'),
    14: ('Robot arm', 'Built in Canada, 17 m long. It moves loads, catches some of the cargo ships and carries people on spacewalks.'),
    15: ('Quest', 'The airlock. Two people in suits wait here until the air is let out. Then they open the outer hatch and float outside.'),
    16: ('Nauka', 'A Russian laboratory, docked in July 2021. Soon after, its engines fired by mistake and turned the whole station.'),
    17: ('Swivel joints', 'They turn the outer truss with its solar wings once in every orbit, so that the wings keep facing the Sun.'),
}
S = Sheets('station')
SOLAR, CELL = '#C58A3A', '#7A5526'


def grid(x, y, w, h, nx, ny, fill, line):
    return rect(x, y, w, h, fill, INK, 1) + path(' '.join(f'M{f(x + w * i / nx)} {f(y)} V{f(y + h)}' for i in range(1, nx)) + ' ' + ' '.join(f'M{f(x)} {f(y + h * i / ny)} H{f(x + w)}' for i in range(1, ny)), stroke=line, w=.8)


def lattice(x0, x1, y0, y1, n):
    w = (x1 - x0) / n
    return rect(x0, y0, x1 - x0, y1 - y0, '#5C6B75', INK, 1.2) + path(' '.join(f'M{f(x0 + i * w)} {f(y0)} L{f(x0 + (i + 1) * w)} {f(y1)} M{f(x0 + i * w)} {f(y1)} L{f(x0 + (i + 1) * w)} {f(y0)}' for i in range(n)), stroke='#C9D2DA', w=1)


def above():
    """Seen from above; it flies towards the top of the picture."""
    v, k = 'out', 7.3
    X, Y = lambda x: 500 + x * k, lambda y: 30 + (74.5 - y) * k
    g = lambda n: f'url(#sa{n})'
    b = defs('sa') + '<defs>' + shade('sam', [(0, '#8F989C'), (.25, '#FFFFFF'), (.6, '#E3E1D8'), (1, '#8F989C')], 1, 0) + '</defs>' + plan_grid('sa', 600)
    can = lambda x0, y0, x1, y1, fill, r=5: rect(X(x0), Y(y1), (x1 - x0) * k, (y1 - y0) * k, fill, rx=r)
    for x in (-48.5, -35.5, 35.5, 48.5):
        for lo, hi in ((40, 74), (1.2, 35.2)):
            for w in (-5.6, .7):
                b += grid(X(x + w), Y(hi), 4.9 * k, 34 * k, 2, 8, SOLAR, CELL)
            b += path(f'M{f(X(x))} {f(Y(lo))} V{f(Y(hi))}', stroke=STEEL, w=2)
    for s in (-1, 1):  # Zvezda's own panels
        b += grid(X(2.2) if s > 0 else X(-14.2), Y(7.4), 12 * k, 3.2 * k, 4, 2, '#2F5F8F', '#A9C7E0')
    # the modules, rear at the bottom
    b += can(-.75, 0, .75, .9, DARK, 1) + can(-2.07, .9, 2.07, 7.8, g('m')) + can(-1.45, 7.8, 1.45, 11, g('m'), 2) + circ(X(0), Y(12.1), 1.35 * k, '#DDE1DE')
    b += can(-2.05, 13.4, 2.05, 25.7, g('m')) + can(-1.2, 25.7, 1.2, 27.6, DARK, 1) + can(-2.28, 27.6, 2.28, 33.2, g('m'))
    b += can(-9.1, 28.2, -2.4, 32.6, g('wh')) + can(2.4, 28.5, 7.9, 32.3, g('wh'))
    b += can(-2.15, 33.4, 2.15, 41.9, g('m')) + can(-2.2, 42.1, 2.2, 49.3, g('m')) + can(-1.1, 49.3, 1.1, 51.6, DARK, 2)
    b += can(2.4, 43.8, 9.3, 48.2, g('wh')) + can(-13.6, 43.8, -2.4, 48.2, g('wh')) + rect(X(-19.4), Y(48.4), 5.4 * k, 4.8 * k, '#C9CFD2') + ''.join(rect(X(x), Y(y), 9, 8, SOLAR, INK, 1) for x, y in ((-18.6, 47.6), (-16.4, 47.4), (-18.4, 45), (-16.2, 45.2))) + circ(X(-9.5), Y(46), 2.1 * k, '#E3E1D8')
    for s in (-1, 1):
        for j in range(3):
            x = s * (8.6 + j * 3.7)
            b += grid(X(x - 1.65), Y(35), 3.3 * k, 20.8 * k, 1, 6, PAPER, '#9AA6AE')
    b += lattice(X(-54), X(-25), Y(39.1), Y(36.1), 14) + lattice(X(25), X(54), Y(39.1), Y(36.1), 14) + lattice(X(-23), X(23), Y(39.1), Y(36.1), 22)
    for x in (-24, 24):
        b += rect(X(x - .9), Y(39.6), 1.8 * k, 4 * k, STEEL, rx=2)
    b += path(f'M{f(X(3))} {f(Y(38))} L{f(X(5.2))} {f(Y(52))} L{f(X(1))} {f(Y(57))}', stroke=INK, w=6, extra='stroke-linejoin="round"') + path(f'M{f(X(3))} {f(Y(38))} L{f(X(5.2))} {f(Y(52))} L{f(X(1))} {f(Y(57))}', stroke=PAPER, w=3.6, extra='stroke-linejoin="round"') + circ(X(5.2), Y(52), 4, STEEL)
    b += path(f'M500 104 V46 M488 62 L500 44 L512 62', stroke='#7BD88F', w=4, extra='stroke-linecap="round" stroke-linejoin="round"') + text(524, 62, 'It flies this way', 16, '#7BD88F')
    b += text(500, 590, '109 m', 16, PAPER, 'middle') + path(f'M{f(X(-54.5))} 584 H470 M530 584 H{f(X(54.5))} M{f(X(-54.5))} 577 v14 M{f(X(54.5))} 577 v14', stroke=PAPER, w=1.6)
    q = lambda x0, y0, x1, y1: [X(x0), Y(y1), (x1 - x0) * k, (y1 - y0) * k]
    S.spot(v, 1, q(-54, 36.1, 54, 39.1), (X(16), Y(43)), (X(16), Y(38)))
    S.spot(v, 2, q(29.9, 40, 54.1, 74), (X(42), Y(56)), (X(37), Y(56)))
    S.spot(v, 3, q(6.9, 14.2, 17.7, 35), (X(12.3), Y(24)))
    S.spot(v, 4, q(-2.1, .9, 2.1, 13.3), (X(-6.5), Y(11)), (X(-1), Y(10)))
    S.spot(v, 5, q(-1, -.2, 1, 1), (X(4.6), Y(-.2)), (X(.4), Y(.4)))
    S.spot(v, 6, q(-2.1, 13.4, 2.1, 27.6), (X(0), Y(19.6)))
    S.spot(v, 7, q(-2.3, 27.6, 2.3, 33.2), (X(0), Y(30.4)))
    S.spot(v, 8, q(-2.2, 33.4, 2.2, 41.9), (X(0), Y(40.4)))
    S.spot(v, 9, q(-2.2, 42.1, 2.2, 49.3), (X(0), Y(46)))
    S.spot(v, 10, q(2.4, 43.8, 9.3, 48.2), (X(13), Y(49.4)), (X(8), Y(46.4)))
    S.spot(v, 11, q(-19.4, 43.6, -2.4, 48.4), (X(-9.5), Y(46)))
    S.spot(v, 12, q(-9.1, 28.2, -2.4, 32.6), (X(-5.2), Y(24.8)), (X(-4.6), Y(29.4)))
    S.spot(v, 14, q(.4, 37.6, 5.8, 57.6), (X(9), Y(56)), (X(3.2), Y(54.4)))
    S.spot(v, 15, q(2.4, 28.5, 7.9, 32.3), (X(5), Y(24.8)), (X(4.6), Y(29.4)))
    S.spot(v, 17, q(-24.9, 35.6, -23.1, 39.6), (X(-24), Y(44)), (X(-24), Y(38.6)))
    S.svg(v, 600, b)


def floater(x, y, h, c, turn=0):
    """A person who floats; x, y the middle."""
    k = h / 100
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({turn}) scale({k:.3f})">' + path('M-4 18 L2 40 L-8 58 M6 18 L14 38 L10 58', stroke='#4C6679', w=12, extra='stroke-linecap="round" stroke-linejoin="round"') + path('M-8 -16 L-28 0 L-20 14 M8 -16 L30 -8 L38 -24', stroke=c, w=8, extra='stroke-linecap="round" stroke-linejoin="round"')
            + path('M0 -18 V14', stroke=c, w=24, extra='stroke-linecap="round"') + circ(0, -42, 11, '#EBC6A0', INK, 2) + '</g>')


def side():
    """From the right, cut open; it flies to the right."""
    v, k = 'cut', 17.2
    X, Y = lambda y: 52 + y * k, lambda z: 176 - z * k
    b = defs('sc') + plan_grid('sc', 480)
    g = lambda n: f'url(#sc{n})'
    body = lambda a, c, r, fill, rx=10: rect(X(a), Y(r), (c - a) * k, 2 * r * k, fill, rx=rx)
    hollow = lambda a, c, r: body(a, c, r, g('wh')) + rect(X(a) + 6, Y(r) + 6, (c - a) * k - 12, 2 * r * k - 12, '#22384A', INK, 1, 6)
    racks = lambda a, c, r, cs: ''.join(rect(X(a) + 9 + i * ((c - a) * k - 18) / len(cs), Y(r) + 9, ((c - a) * k - 18) / len(cs) - 3, 14, q, INK, .8, 2) + rect(X(a) + 9 + i * ((c - a) * k - 18) / len(cs), Y(-r) - 23, ((c - a) * k - 18) / len(cs) - 3, 14, cs[-1 - i], INK, .8, 2) for i, q in enumerate(cs))
    A_, B_, C_, D_ = '#8FA9B8', '#E3A95B', '#C9D8C8', '#DDE5E8'
    # wings and radiators edge on, behind the modules
    b += path(f'M{f(X(1.4))} {f(Y(5.6))} H{f(X(35.4))} M{f(X(39.8))} {f(Y(5.6))} H996', stroke=SOLAR, w=6) + path(f'M{f(X(14.2))} {f(Y(4))} H{f(X(35.4))}', stroke=PAPER, w=5) + path(f'M{f(X(14.2))} {f(Y(4))} H{f(X(35.4))}', stroke='#8E9CA5', w=1.2, extra='stroke-dasharray="56 4"')
    b += path(f'M{f(X(36.6))} {f(Y(4))} L{f(X(36.6))} {f(Y(2))} M{f(X(38.8))} {f(Y(4))} L{f(X(38.8))} {f(Y(2))}', stroke=STEEL, w=5) + rect(X(36), Y(7), 3.2 * k, 3.1 * k, '#5C6B75') + path(f'M{f(X(36))} {f(Y(7))} l{f(3.2 * k)} {f(3.1 * k)} m0 {f(-3.1 * k)} l{f(-3.2 * k)} {f(3.1 * k)}', stroke='#C9D2DA', w=1.6)
    # Nauka and its docking node hang below
    b += rect(X(10.05), Y(-1.2), 4.1 * k, 12.6 * k, g('wh'), rx=9) + rect(X(10.05) + 6, Y(-2.3), 4.1 * k - 12, 10.4 * k, '#22384A', INK, 1, 6) + ''.join(rect(X(10.05) + 9 + (i % 2) * 37, Y(-3 - (i // 2) * 2.4), 14, 34, (A_, B_, C_, D_)[(i * 3) % 4], INK, .8, 2) for i in range(8)) + circ(X(12.1), Y(-15), 1.35 * k, '#C9CFD2')
    # the line of modules
    b += rect(X(0), Y(.75), .9 * k, 1.5 * k, DARK, rx=2) + hollow(.9, 7.8, 2.07) + rect(X(7.7), Y(1.45), 3.4 * k, 2.9 * k, g('wh'), rx=4) + rect(X(7.6), Y(1.1), 3.4 * k, 2.2 * k, '#22384A', None, rx=3) + circ(X(12.1), Y(0), 1.3 * k, '#DDE1DE') + circ(X(12.1), Y(0), .75 * k, '#22384A', INK, 1)
    b += racks(.9, 7.8, 2.07, (D_, A_, B_, C_)) + rect(X(8.1), Y(.9), 22, 32, '#4F9BD0', PAPER, 1, 3) + floater(X(8.75), Y(.05), 25, ORANGE)  # a cabin with someone asleep
    b += path(f'M{f(X(3))} {f(Y(-.9))} h52', stroke=PAPER, w=4) + floater(X(5.2), Y(.1), 32, ORANGE, 14)
    b += body(13.4, 25.7, 2.05, g('wh')) + rect(X(13.4) + 6, Y(1.55), 12.3 * k - 12, 3.1 * k, '#22384A', INK, 1, 6) + ''.join(rect(X(14.2 + i * 1.62), Y(1.35), 23, 14, ('#D9B25A', D_, '#C9A36A')[i % 3], INK, .8, 2) + rect(X(14.2 + i * 1.62), Y(-.55), 23, 14, (D_, '#C9A36A', '#D9B25A')[i % 3], INK, .8, 2) for i in range(7)) + ''.join(rect(X(15 + i * 2), Y(2.35), 26, 7, '#E3A95B', INK, .9, 3) + rect(X(15 + i * 2), Y(-1.95), 26, 7, '#E3A95B', INK, .9, 3) for i in range(5))
    b += path(f'M{f(X(25.7))} {f(Y(.8))} L{f(X(27.6))} {f(Y(1.4))} V{f(Y(-1.4))} L{f(X(25.7))} {f(Y(-.8))} Z', DARK)
    b += hollow(27.6, 33.2, 2.28) + racks(27.6, 33.2, 2.28, (A_, D_, C_)) + circ(X(30.4), Y(0), 18, '#0F2233', STEEL, 2) + rect(X(28.4), Y(-.7), 30, 5, PAPER, sw=.8)
    b += hollow(33.4, 41.9, 2.15) + racks(33.4, 41.9, 2.15, (D_, B_, A_, C_, D_)) + floater(X(37.6), Y(.05), 34, '#8FC4FF', -72)
    b += hollow(42.1, 49.3, 2.2) + ''.join(rect(X(42.7 + i * 5), Y(1.8), 26, 62, '#4F9BD0', PAPER, 1, 3) for i in (0, 1)) + floater(X(43.45), Y(0), 30, ORANGE) + floater(X(48.45), Y(0), 30, '#7BD88F') + circ(X(45.9), Y(0), 1.05 * k, '#0F2233', STEEL, 2)
    b += path(f'M{f(X(49.3))} {f(Y(1.3))} L{f(X(51.6))} {f(Y(.85))} V{f(Y(-.85))} L{f(X(49.3))} {f(Y(-1.3))} Z', DARK)
    # Tranquility stands behind Unity; its dome looks down
    b += path(f'M{f(X(29))} {f(Y(-2.35))} H{f(X(31.8))} L{f(X(31.9))} {f(Y(-2.8))} L{f(X(31.1))} {f(Y(-3.7))} H{f(X(29.7))} L{f(X(28.9))} {f(Y(-2.8))} Z', '#8E9CA5') + path(f'M{f(X(29.15))} {f(Y(-2.85))} L{f(X(29.75))} {f(Y(-3.5))} H{f(X(30.25))} V{f(Y(-2.85))} Z M{f(X(30.5))} {f(Y(-2.85))} V{f(Y(-3.5))} H{f(X(31.05))} L{f(X(31.65))} {f(Y(-2.85))} Z', '#7FD0F0', INK, 1)
    # the arm
    d = f'M{f(X(38.4))} {f(Y(7))} L{f(X(38.8))} {f(Y(8))} L{f(X(45.5))} {f(Y(5.6))} L{f(X(52))} {f(Y(7.6))} L{f(X(53.4))} {f(Y(6))}'
    b += path(d, stroke=INK, w=10, extra='stroke-linejoin="round" stroke-linecap="round"') + path(d, stroke=PAPER, w=6.5, extra='stroke-linejoin="round" stroke-linecap="round"') + circ(X(45.5), Y(5.6), 6, STEEL) + circ(X(38.8), Y(8), 5, STEEL) + circ(X(52), Y(7.6), 5, STEEL)
    b += text(500, 456, 'The Earth is below', 15, '#8FC4FF') + path('M480 440 V462 M472 453 L480 464 L488 453', stroke='#8FC4FF', w=3, extra='stroke-linecap="round" stroke-linejoin="round"') + text(720, 456, 'It flies this way', 15, '#7BD88F') + path('M850 451 H900 M889 443 L902 451 L889 459', stroke='#7BD88F', w=3, extra='stroke-linecap="round" stroke-linejoin="round"')
    q = lambda y0, z0, y1, z1: [X(y0), Y(z1), (y1 - y0) * k, (z1 - z0) * k]
    S.spot(v, 1, q(36, 3.9, 39.2, 7), (X(33.4), Y(8)), (X(36.6), Y(6.4)))
    S.spot(v, 2, q(1.4, 5.3, 35.4, 5.9), (X(8), Y(8)), (X(8), Y(5.6)))
    S.spot(v, 3, q(14.2, 3.7, 35.4, 4.3), (X(24), Y(8)), (X(24), Y(4)))
    S.spot(v, 4, q(.9, -2.1, 13.3, 2.1), (X(2.6), Y(.1)))
    S.spot(v, 5, q(0, -.8, .9, .8), (X(-1.4), Y(-3.4)), (X(.4), Y(-.4)))
    S.spot(v, 6, q(13.4, -2.1, 25.7, 2.1), (X(19.5), Y(.35)))
    S.spot(v, 7, q(27.6, -2.3, 33.2, 2.3), (X(30.4), Y(0)))
    S.spot(v, 8, q(33.4, -2.2, 41.9, 2.2), (X(40.6), Y(0)))
    S.spot(v, 9, q(42.1, -2.2, 49.3, 2.2), (X(45.9), Y(0)))
    S.spot(v, 13, q(28.9, -3.8, 31.9, -2.3), (X(34.6), Y(-5)), (X(31.2), Y(-3)))
    S.spot(v, 14, q(38.2, 5.3, 53.6, 8.3), (X(48.4), Y(4)), (X(48.6), Y(6.5)))
    S.spot(v, 16, q(10, -16.4, 14.2, -1.2), (X(12.1), Y(-13)))
    S.svg(v, 480, b)


above()
side()
S.publish(T, group='craft', label='Space station', title='International Space Station', kicker='Fifteen countries, since 1998. Flying today',
          intro='The largest thing ever put together in space, as large as a football field. It was built from parts over many years, and people have lived on it without a break since November 2000. In the exercise “Dock with the station” you fly to it.',
          facts=[('Length of the truss', '109 m'), ('Length of the solar wings', '73 m from tip to tip'), ('Weight', '420 t'), ('Room to live and work', '388 m³'), ('Power', '75 to 90 kW'), ('Height', 'about 400 km'), ('Speed', '7.7 km/s, once around in about 92 minutes'), ('Crew', 'usually 7 people'), ('First part launched', '20 November 1998')], story='history/iss',
          sources=[('NASA: Space station facts and figures', 'https://www.nasa.gov/international-space-station/space-station-facts-and-figures/'), ('ESA: International Space Station', 'https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/International_Space_Station/ISS_International_Space_Station'), ('Wikipedia: International Space Station', 'https://en.wikipedia.org/wiki/International_Space_Station')])
