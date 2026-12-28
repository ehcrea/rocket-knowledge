"""Rockets of the world: one small drawing for each rocket, all in metres, and the table behind the line-up and the timeline.
-> draw/world.js and the block WORLD in the design file.

    python3 tools/drawings/world.py

Drawn by us from published sizes, without anybody's logos. One unit in a drawing is 10 cm. The drawing must be as tall and as wide
as the table says: that is checked below.
"""
import math
import re

from kit import install, js, publish

INK, C = '#0B2233', {}


def shade(name, a, b, c):
    C[name] = f'url(#w{name})'
    return f'<linearGradient id="w{name}"><stop offset="0" stop-color="{a}"/><stop offset=".3" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient>'


TONES = ''.join(shade(*x) for x in (
    ('w', '#B4BABB', '#FFFFFF', '#8C9596'), ('g', '#66786F', '#A9B8AC', '#43524B'), ('o', '#A55425', '#F2A468', '#8C4419'), ('k', '#1B262F', '#55636E', '#10181F'),
    ('s', '#7C8890', '#E2E8EB', '#59656D'), ('y', '#A9741F', '#F3C66B', '#85560F'), ('b', '#5B4636', '#B99270', '#3A2B20'), ('t', '#24666C', '#6FB4B8', '#1A4A50'),
    ('r', '#96281F', '#E8705F', '#711A13'), ('v', '#3D4A33', '#94A184', '#2B3523'), ('n', '#5A5648', '#A09A86', '#3B382D'), ('l', '#8FA9C6', '#E6EEF7', '#6C86A3')))
MAX = [0, 0]


def P(pts, c, line=True):
    """A shape from points (x, z) in metres."""
    MAX[0] = max(MAX[0], *(abs(x) for x, _ in pts))
    MAX[1] = max(MAX[1], *(z for _, z in pts))
    q = [(round(x * 10), round(-z * 10)) for x, z in pts]
    d = f'M{q[0][0]} {q[0][1]}' + ''.join(f'l{b[0] - a[0]} {b[1] - a[1]}' for a, b in zip(q, q[1:]) if a != b) + 'z'
    return f'<path d="{d}" fill="{C.get(c, c)}"' + ('' if line else ' stroke="none"') + '/>'


def T(pts, c='w', x=0, line=True):
    """A round body from (height, radius)."""
    return P([(x + r, z) for z, r in pts] + [(x - r, z) for z, r in reversed(pts)], c, line)


def tube(a, b, r, c='w', x=0):
    return T([(a, r), (b, r)], c, x)


def tip(a, b, r, c='w', x=0, blunt=0):
    """A nose from height a to height b."""
    return T([(a + (b - a) * u, r * math.sqrt(1 - u * u) if blunt else r * (1 - u ** 1.7)) for u in (0, .2, .4, .6, .78, .9, .97)] + [(b, 0)], c, x)


def fairing(a, b, r, r0, c='w', x=0):
    """A payload fairing: a step out from r0 to r, a straight part, a nose."""
    s = abs(r - r0) * 1.2
    return T([(a, r0), (a + s, r)] + [(b - (b - a) * .42 * (1 - u), r * (1 - u ** 1.9)) for u in (0, .3, .55, .75, .9, .97)] + [(b, 0)], c, x)


def bells(xs, r, h, c='b', z=0):
    return ''.join(T([(z, r), (z + h * .5, r * .8), (z + h, r * .35)], c, x) for x in xs)


def both(f):
    return f(1) + f(-1)


def fins(a, b, r, out, c='s', low=None):
    """A fin on each side, from height a to b."""
    return both(lambda s: P([(s * r, b), (s * out, a + (b - a) * .35), (s * out, a if low is None else low), (s * r, a)], c))


def mast(a, b, r=.18, c='#D8DCD8'):
    """The escape tower on top of a capsule."""
    return T([(a, r), (b - .8, r), (b, 0)], c)


def r7(top, body='g'):
    """The four boosters and the core that began with Sputnik."""
    o = T([(0, .9), (1.6, 1.03), (13, 1.03), (18.4, 1.47), (20.4, 1.47), (26.6, 1.33)], body)
    o += both(lambda s: P([(s * 3.3, 0), (s * 5.15, 0), (s * 5.15, 1), (s * 3.6, 3)], '#7E9088') + P([(s * 1.28, 0), (s * 3.96, 0), (s * 3.9, 1.5), (s * 3.45, 8.3), (s * 2.6, 15), (s * 1.75, 19.6), (s * 1.45, 19.6), (s * 1.3, 15), (s * 1.12, 8)], body))
    return o + top + T([(0, 1.1), (1.5, 1.3), (8.3, 1.2), (15, .72), (19.4, .15)], body)


def cz(R, core, top, H, boost, z1=0):
    """A Long March with boosters: core radius, upper stage from metre `core` on, boosters (x, radius, height)."""
    x, r, h = boost
    return bells([-.9, .9], .6, 1.6) + tube(1.4, core, R) + tube(core, core + 1.2, R, 'k') + tube(core + 1.2, top, R) + both(lambda s: bells([s * x], r * .5, 1.4) + tube(1.2, h - 3 * r, r, 'w', s * x) + tip(h - 3 * r, h, r, 'w', s * x) + tube(1.2, 1.8, r, 'l', s * x)) + H


def falcon9(x=0, top=True):
    o = bells([x - 1.2, x, x + 1.2], .5, 1.5, 'k') + tube(1.4, 4.1, 1.83, 'k', x) + tube(4.1, 41, 1.83, 'w', x) + tube(41, 47.7, 1.83, 'k', x)
    o += both(lambda s: P([(x + s * 1.7, 1.7), (x + s * 2.35, 2), (x + s * 2.2, 6), (x + s * 1.8, 11)], 'k'))
    return o + (tube(47.7, 56.9, 1.83, 'w', x) + fairing(56.9, 70, 2.6, 1.83, 'w', x) if top else tip(47.7, 52.5, 1.83, 'w', x))


def orbiter(z, tiles='#E9EEF0'):
    """A winged spaceship seen from above, its tail at height z."""
    q = lambda pts, c: P([(x, z + y) for x, y in pts], c)
    o = q([(-11.9, 1.5), (-11.9, 3.5), (-5.5, 9.5), (-2.6, 22.5), (2.6, 22.5), (5.5, 9.5), (11.9, 3.5), (11.9, 1.5)], tiles) + q([(-11.9, 1.5), (11.9, 1.5), (11.9, 2.4), (-11.9, 2.4)], '#2A3640')
    o += T([(z, 2.6), (z + 28.5, 2.6), (z + 32.5, 2), (z + 35.1, .8), (z + 35.7, 0)]) + q([(-1.5, 30.4), (1.5, 30.4), (1.2, 32), (-1.2, 32)], '#2A3640') + q([(-.25, .5), (.25, .5), (.12, 10.5), (-.12, 10.5)], '#2A3640')
    return o


def shipalone(z=0):
    """The upper part of Starship, its lower end at height z."""
    q = lambda pts: [(x, y - 72 + z) for x, y in pts]
    o = T([(m - 72 + z, r) for m, r in SHIP], 's')
    o += P(q([(.6, 72), (4.5, 72), (4.5, 107), (4.2, 112), (3.35, 116.5), (2.15, 120.3), (.95, 123), (0, 124), (.6, 116)]), '#26313A', False)
    return o + both(lambda s: P(q([(s * 4.5, 73), (s * 7.6, 73.6), (s * 7.6, 80), (s * 4.5, 86)]), 'k') + P(q([(s * 4.35, 109.5), (s * 6.3, 110.5), (s * 5.6, 114.5), (s * 3.4, 116.6)]), 'k'))


SHIP = [(72, 4.5), (107, 4.5), (112, 4.2), (116.5, 3.35), (120.3, 2.15), (123, .95), (124, 0)]


def ship():
    o = tube(0, 66, 4.5, 's') + tube(0, 3, 4.5, 'k') + tube(66, 72, 4.5, 'k') + ''.join(P([(x, 67), (x + 1.4, 71), (x + 2.8, 67)], 's', False) for x in (-4.3, -1.4, 1.5))
    o += both(lambda s: P([(s * 4.5, 61.4), (s * 7.5, 61.4), (s * 7.5, 62.7), (s * 4.5, 62.7)], 'k'))
    return o + shipalone(72)


def heavy4(R, top, H, r=None, h=None):
    """Three big stages side by side (Delta IV Heavy)."""
    side = both(lambda s: bells([s * 5.1], 1.2, 3) + T([(2.6, 1.9), (5, R), (36, R)], 'o', s * 5.1) + tube(30, 32, R, 'w', s * 5.1) + tip(36, 47, R, 'w', s * 5.1))
    return side + bells([0], 1.2, 3) + T([(2.6, 1.9), (5, R), (40, R)], 'o') + tube(30, 32, R) + top


# id, name, country, region, metres tall, metres wide, kg to a low orbit, first year, last year (0: still flying), marks, own page, article (or [name, url]), drawing, one sentence
# marks: p carried people, x SpaceX, r a stage lands and flies again
U, SU, RU, EU, CN, JP, IN = 'United States', 'Soviet Union', 'Russia', 'Europe', 'China', 'Japan', 'India'
R = [
    ('goddard', 'Goddard’s rocket', U, 'us', 3, .7, 0, 1926, 1926, '', 'history/goddard', ['NASA: Goddard’s first liquid-fueled rocket', 'https://www.nasa.gov/history/95-years-ago-goddards-first-liquid-fueled-rocket/'],
     lambda: P([(-.35, 0), (0, 3), (.35, 0), (.2, 0), (0, 2.2), (-.2, 0)], '#D5D8D4') + T([(.4, .12), (1.1, .12)], '#E3A95B') + T([(2.3, .14), (3, .1)], '#D5D8D4'),
     'The first rocket with liquid fuel. It flew for two and a half seconds.'),
    ('v2', 'V-2', 'Germany', 'eu', 14, 3.6, 0, 1942, 1952, '', 'rockets/v2/out', 'V-2_rocket',
     lambda: P([(0, 4.1), (1.05, 3), (1.8, 1.1), (1.8, 0), (.6, .3), (-.6, .3), (-1.8, 0), (-1.8, 1.1), (-1.05, 3)], '#7F8B73') + T([(.35, .62), (3.2, .755), (6, .825), (9.8, .74), (12.5, .36), (14, 0)], 'v'),
     'A weapon, built by prisoners in terrible conditions. It was also the first thing people made that reached space.'),
    ('sputnik', 'Sputnik rocket', SU, 'su', 30, 10.3, 1327, 1957, 1958, '', 'history/sputnik', 'Sputnik_(rocket)',
     lambda: r7(T([(26.6, 1.33), (27.6, 1.05), (28.4, .7), (29.2, .3), (30, 0)])), 'It carried the first satellite, and later the dog Laika.'),
    ('vanguard', 'Vanguard', U, 'us', 21.9, 1.14, 11, 1957, 1959, '', '', 'Vanguard_(rocket)',
     lambda: bells([0], .4, .8) + tube(.7, 12.8, .57, 's') + T([(12.8, .57), (13.6, .41), (18.6, .41)], 'k') + tip(18.6, 21.9, .41, 'k'), 'Only 3 of its 11 launches worked, but its first satellite still circles the Earth.'),
    ('juno', 'Juno I', U, 'us', 21.2, 3.9, 11, 1958, 1959, '', '', 'Juno_I',
     lambda: fins(.4, 3.6, .89, 1.95, 'k', .4) + bells([0], .5, .9) + tube(.8, 13.6, .89) + tube(5, 7, .89, 'k') + T([(13.6, .89), (15.6, .8), (17.4, .62)], 'w') + tube(17.4, 18.6, .55, 'k') + T([(18.6, .3), (19.6, .12), (20.6, .1), (21.2, 0)], 's'),
     'It brought the first satellite of the United States into orbit, four months after Sputnik.'),
    ('redstone', 'Mercury-Redstone', U, 'us', 25.4, 3.9, 0, 1960, 1961, 'p', '', 'Mercury-Redstone_Launch_Vehicle',
     lambda: fins(.4, 3.6, .89, 1.95, 'k', .4) + bells([0], .5, .9) + tube(.8, 17.9, .89) + tube(15.4, 17.9, .89, 'k') + T([(17.9, .93), (18.6, .95), (20.4, .42), (21, .42)], 'k') + mast(21, 25.4, .16, '#D9694F'),
     'In 1961 it carried Alan Shepard, the first American in space. The hop lasted 15 minutes and did not reach orbit.'),
    ('vostok', 'Vostok', SU, 'su', 38.4, 10.3, 4730, 1960, 1964, 'p', 'history/gagarin', ['RussianSpaceWeb: Vostok', 'https://russianspaceweb.com/vostok_lv.html'],
     lambda: r7(tube(26.6, 28, 1.1, 'k') + tube(28, 30.9, 1.33, 'g') + T([(30.9, 1.33), (31.5, 1.4), (35, 1.4), (36.6, 1), (37.8, .45), (38.4, 0)])), 'The rocket of Yuri Gagarin, the first person in space, and of Valentina Tereshkova.'),
    ('mercury', 'Mercury-Atlas', U, 'us', 29.1, 4.9, 1360, 1960, 1963, 'p', '', 'Atlas_LV-3B',
     lambda: both(lambda s: P([(s * 1.4, 1), (s * 2.45, 1), (s * 2.1, 3.6), (s * 1.5, 5)], 's')) + bells([-1.4, 0, 1.4], .6, 1.4) + T([(1.2, 1.7), (3, 1.52), (18, 1.52), (21, .95)], 's') + T([(21, .93), (21.7, .95), (23.6, .42), (24.3, .42)], 'k') + mast(24.3, 29.1, .16, '#D9694F'),
     'It carried John Glenn, the first American in orbit. The tanks were so thin that only the pressure inside kept them in shape.'),
    ('gemini', 'Titan II (Gemini)', U, 'us', 33, 3.05, 3580, 1964, 1966, 'p', '', 'Titan_II_GLV',
     lambda: bells([-.8, .8], .65, 2) + tube(1.6, 27.4, 1.52, 's') + tube(19.4, 21, 1.52, 'k') + T([(27.4, 1.52), (29.4, 1.2), (31, .6), (32, .42), (33, .35)], 'w') + tube(31.2, 33, .4, 'k'), 'Ten crews of two flew on it, to practise for the Moon: working outside, meeting and docking.'),
    ('diamant', 'Diamant', 'France', 'eu', 19, 2.8, 160, 1965, 1975, '', 'history/asterix', 'Diamant',
     lambda: fins(.3, 2.2, .67, 1.4, 's', .3) + bells([0], .4, .8) + tube(.7, 10.4, .67) + tube(9.4, 10.4, .67, 'o') + T([(10.4, .67), (11, .4), (15, .4)], 'o') + tube(15, 16.4, .33) + tip(16.4, 19, .33), 'With this rocket France became the third country to launch a satellite by itself.'),
    ('saturnib', 'Saturn IB', U, 'us', 68, 12.2, 21000, 1966, 1975, 'p', '', 'Saturn_IB',
     lambda: fins(1.2, 5.5, 3.3, 6.1, 'w', 1.2) + bells([-2.2, -.8, .8, 2.2], .8, 2.4) + tube(2, 4.6, 3.26) + tube(4.6, 21, 3.26) + ''.join(tube(4.8, 20, .3, 'k', x) for x in (-2.6, -.9, .9, 2.6)) + tube(21, 25.4, 3.3) + tube(25.4, 28, 3.3, 'k') + tube(28, 43.2, 3.3) + T([(43.2, 3.3), (51.7, 1.95), (56, 1.95), (59.2, .4)]) + mast(59.2, 68, .33),
     'It took the first Apollo crew into orbit in 1968, and later three crews to the space station Skylab.'),
    ('soyuz', 'Soyuz', 'Soviet Union, Russia', 'su', 49.5, 10.3, 8200, 1966, 0, 'p', 'rockets/soyuz/out', 'Soyuz_(rocket_family)',
     lambda: r7(tube(26.6, 27.9, 1.2, 'k') + tube(27.9, 34.4, 1.33, 'g') + T([(34.4, 1.33), (35.4, 1.5), (40.2, 1.5), (42, 1.18), (43.4, .5), (44.6, .24), (49.5, .1)])), 'No other family of rockets has flown so often: more than 1,900 times.'),
    ('proton', 'Proton', 'Soviet Union, Russia', 'su', 58.2, 7.4, 23000, 1965, 0, '', '', 'Proton-M',
     lambda: both(lambda s: bells([s * 2.9], .7, 2) + tube(1.6, 18, .8, 'w', s * 2.9) + tip(18, 20, .8, 'w', s * 2.9)) + bells([-.9, .9], .7, 2) + tube(1.6, 21, 2.05) + both(lambda s: tube(1.8, 19, .7, 'w', s * 1.15)) + tube(21, 22.6, 2.05, 'k') + tube(22.6, 39.6, 2.05) + tube(39.6, 43.7, 2.05) + fairing(43.7, 58.2, 2.18, 2.05), 'It launched the first parts of the space stations Salyut, Mir and ISS.'),
    ('kosmos', 'Kosmos-3M', 'Soviet Union, Russia', 'su', 32.4, 2.4, 1500, 1967, 2010, '', '', 'Kosmos-3M',
     lambda: bells([-.6, .6], .45, 1.2) + tube(1, 22.4, 1.2) + ''.join(tube(z, z + 1.2, 1.2, 'o') for z in (3, 8, 13, 18)) + tube(22.4, 27, 1.2, 'k') + tip(27, 32.4, 1.2, 'o'), 'It launched small satellites for more than 40 years, 444 times in all.'),
    ('saturn', 'Saturn V', U, 'us', 110.6, 17.6, 140000, 1967, 1973, 'p', 'rockets/saturn/out', 'Saturn_V',
     lambda: both(lambda s: P([(s * 5, 3), (s * 8.8, 3), (s * 8.4, 5), (s * 5, 9)], '#C9CDC9') + P([(s * 5.05, 9.6), (s * 5.7, 1.6), (s * 3.2, 1.6)], '#DDDDD6')) + bells([-3.3, 0, 3.3], 1.8, 3.6) + T([(3.4, 5.05), (67, 5.05), (72.7, 3.3), (84.9, 3.3), (94.3, 1.95), (98.7, 1.95), (101.3, .55), (101.5, .4), (104.6, .4), (105, .33), (109.6, .33), (110.6, 0)])
     + tube(18.6, 22.6, 5.05, 'k') + tube(42.1, 47.7, 5.05, 'k') + T([(67, 5.05), (72.7, 3.3)], 'k') + P([(-5.05, 9.6), (0, 9.6), (0, 18.6), (-5.05, 18.6)], '#22303B'), 'It took people to the Moon, and never lost a crew. For more than 50 years nothing taller flew.'),
    ('n1', 'N1', SU, 'su', 105.3, 17, 95000, 1969, 1972, '', '', 'N1_(rocket)',
     lambda: bells([-7, -4.2, -1.4, 1.4, 4.2, 7], .9, 2) + T([(1.6, 8.5), (5, 7.9), (31, 5.2)], 'n') + T([(31, 5), (34, 4.8)], 'k') + T([(34, 4.9), (54, 3.8)], 'n') + T([(54, 3.6), (56.5, 3.4)], 'k') + T([(56.5, 3.5), (68, 2.9), (70, 2.95), (86, 2.95), (94, 1.5), (97, .4)]) + mast(97, 105.3, .3), 'It was to take Soviet cosmonauts to the Moon, with 30 engines in its first stage. All four launches failed.'),
    ('blackarrow', 'Black Arrow', 'United Kingdom', 'eu', 13, 2, 135, 1969, 1971, '', '', 'Black_Arrow',
     lambda: bells([-.5, .5], .3, .7) + tube(.6, 7.5, 1, 's') + T([(7.5, 1), (8, .69), (10.2, .69)], 's') + tip(10.2, 13, .69, 'r'), 'It launched one satellite for the United Kingdom, in 1971. By then the programme had already been cancelled.'),
    ('cz1', 'Long March 1', CN, 'as', 29.9, 4.4, 300, 1970, 1971, '', 'history/asia', 'Long_March_1',
     lambda: fins(.4, 3.2, 1.12, 2.2, 's', .4) + bells([-.5, .5], .5, 1.2) + tube(1, 19, 1.12) + tube(17.6, 19, 1.12, 'k') + tube(19, 24.6, 1.12) + T([(24.6, 1.12), (25.6, .75), (27.6, .75)]) + tip(27.6, 29.9, .75), 'It brought China’s first satellite into orbit. The satellite played a song on the radio.'),
    ('ariane1', 'Ariane 1', EU, 'eu', 50, 7.6, 4850, 1979, 1986, '', 'history/ariane', 'Ariane_1',
     lambda: fins(1, 5, 1.9, 3.8, 'w', 1) + bells([-1, 1], .7, 2) + tube(1.6, 20, 1.9) + T([(20, 1.9), (22.5, 1.3), (33, 1.3)]) + tube(33, 41.4, 1.3, 'o') + fairing(41.4, 50, 1.6, 1.3), 'Europe’s first own rocket for large satellites.'),
    ('slv', 'SLV-3', IN, 'as', 22, 2.4, 42, 1979, 1983, '', 'history/slv', 'Satellite_Launch_Vehicle',
     lambda: fins(.3, 2, .5, 1.2, 's', .3) + bells([0], .35, .7) + tube(.6, 10.6, .5) + tube(10.6, 16.6, .4) + tube(16.6, 19, .41, 'r') + tip(19, 22, .41), 'India’s first rocket that reached orbit, and one of the smallest anywhere.'),
    ('shuttle', 'Space Shuttle', U, 'us', 56, 23.8, 27500, 1981, 2011, 'pr', 'history/shuttle', 'Space_Shuttle',
     lambda: T([(9, 4.2), (43, 4.2), (50, 3), (54.5, 1), (56, 0)], 'o') + both(lambda s: bells([s * 6.4], 2, 3) + tube(2.5, 42, 1.85, 'w', s * 6.4) + tip(42, 45.5, 1.85, 'w', s * 6.4)) + bells([-1.5, 1.5], 1.1, 2.6, 's', 2) + orbiter(3.5), 'A spaceship with wings. It flew 135 times, and two crews of seven people died.'),
    ('zenit', 'Zenit-2', 'Soviet Union, Ukraine', 'su', 57, 3.9, 13740, 1985, 2004, '', '', 'Zenit-2',
     lambda: bells([-1, 1], .7, 2) + tube(1.6, 32.5, 1.95) + tube(32.5, 33.8, 1.95, 'r') + tube(33.8, 44.8, 1.95) + tube(44.8, 52, 1.95) + tip(52, 57, 1.95, 'r'), 'Built in Ukraine. A later version took off from a floating platform in the Pacific.'),
    ('energia', 'Energia', SU, 'su', 58.8, 23.8, 100000, 1987, 1988, '', '', 'Energia_(rocket)',
     lambda: both(lambda s: bells([s * 6.6], 1.2, 2.4) + tube(2, 33, 1.96, 'w', s * 6.6) + tip(33, 39.5, 1.96, 'w', s * 6.6)) + bells([-2, 2], 1.1, 3) + tube(2.6, 49, 3.88) + T([(49, 3.88), (54, 3), (57.4, 1.2), (58.8, 0)], 'w') + orbiter(12), 'It flew only twice. The second time it launched Buran, a space shuttle that landed by itself, with nobody on board.'),
    ('ariane4', 'Ariane 4', EU, 'eu', 58.7, 8.4, 7600, 1988, 2003, '', '', 'Ariane_4',
     lambda: both(lambda s: bells([s * 3.1], .5, 1.4) + tube(1.2, 16, 1.08, 'w', s * 3.1) + tip(16, 19, 1.08, 'w', s * 3.1)) + bells([-1, 1], .7, 2) + tube(1.6, 25, 1.9) + T([(25, 1.9), (27.5, 1.3), (37.5, 1.3)]) + tube(37.5, 47.5, 1.3, 'o') + fairing(47.5, 58.7, 2, 1.3), 'It launched about half of the world’s commercial satellites in its time.'),
    ('shavit', 'Shavit', 'Israel', 'as', 26.4, 2.8, 300, 1988, 0, '', '', 'Shavit_2',
     lambda: fins(.3, 1.8, .67, 1.4, 's', .3) + bells([0], .5, .9) + tube(.8, 8.6, .67) + tube(8.6, 9.2, .67, 'l') + tube(9.2, 17, .67) + T([(17, .67), (17.6, .75), (22, .75)]) + tip(22, 26.4, .75), 'It flies to the west, over the sea and against the turning of the Earth. That costs it much of its payload.'),
    ('delta2', 'Delta II', U, 'us', 38.9, 4.5, 6107, 1989, 2018, '', '', 'Delta_II',
     lambda: bells([0], .8, 1.6) + tube(1.4, 26, 1.22, 't') + both(lambda s: bells([s * 1.75], .35, .8) + tube(.7, 11, .5, 'w', s * 1.75) + tip(11, 13, .5, 'w', s * 1.75)) + both(lambda s: tube(.7, 11, .5, 'w', s * .6) + tip(11, 13, .5, 'w', s * .6)) + tube(26, 30, 1.22) + fairing(30, 38.9, 1.45, 1.22), 'It sent several robots to Mars, among them Spirit and Opportunity.'),
    ('titan4', 'Titan IV', U, 'us', 62, 10, 21680, 1989, 2005, '', '', 'Titan_IV',
     lambda: both(lambda s: bells([s * 3.4], 1.2, 3) + tube(2.5, 31, 1.6, 'w', s * 3.4) + tip(31, 34.2, 1.6, 'w', s * 3.4)) + bells([-.8, .8], .7, 2, 'b', 2) + tube(3.6, 36, 1.52, 's') + fairing(36, 62, 2.55, 1.52), 'In 1997 it sent the probe Cassini on its way to Saturn.'),
    ('pegasus', 'Pegasus', U, 'us', 17.6, 6.7, 450, 1990, 2026, '', '', 'Northrop_Grumman_Pegasus',
     lambda: bells([0], .5, .8) + P([(-.6, 11), (-3.35, 6), (-3.35, 5.2), (3.35, 5.2), (3.35, 6), (.6, 11)], 's') + fins(.5, 2.6, .6, 1.5, 's', .5) + tube(.7, 14, .64) + tip(14, 17.6, .64), 'An aircraft carried it up and let it go. It fell for five seconds, and then its engine started.'),
    ('pslv', 'PSLV', IN, 'as', 44, 5, 3800, 1993, 0, '', '', 'Polar_Satellite_Launch_Vehicle',
     lambda: bells([0], .9, 1.6) + tube(1.4, 20.5, 1.4) + tube(8, 10, 1.4, 'r') + both(lambda s: bells([s * 1.95], .35, .8) + tube(.7, 11, .5, 'w', s * 1.95) + tip(11, 13, .5, 'r', s * 1.95)) + tube(20.5, 22, 1.4, 'r') + tube(22, 33, 1.4) + fairing(33, 44, 1.6, 1.4), 'It launched India’s first probes to the Moon and to Mars.'),
    ('h2', 'H-II', JP, 'as', 49, 8, 10060, 1994, 1999, '', '', 'H-II',
     lambda: both(lambda s: bells([s * 3.05], .8, 1.8) + tube(1.5, 19.5, .9, 'w', s * 3.05) + tip(19.5, 23.4, .9, 'w', s * 3.05)) + both(lambda s: P([(s * 3.9, .6), (s * 4, .6), (s * 4, 1.6), (s * 3.9, 3)], 's')) + bells([0], 1, 2.6) + tube(2.2, 28, 2, 'o') + tube(28, 37, 2) + tip(37, 49, 2.05), 'The first large rocket designed completely in Japan.'),
    ('ariane5', 'Ariane 5', EU, 'eu', 52, 11.6, 20000, 1996, 2023, '', '', 'Ariane_5',
     lambda: both(lambda s: bells([s * 4.27], 1.4, 2.4) + tube(2, 27, 1.53, 'w', s * 4.27) + tip(27, 31.6, 1.53, 'w', s * 4.27)) + bells([0], 1.1, 3) + tube(2.6, 30.5, 2.7, 'y') + tube(30.5, 35, 2.7) + T([(35, 2.7), (43, 2.7), (47, 2.2), (50, 1.2), (52, 0)]), 'At Christmas 2021 it launched the James Webb telescope, so precisely that the telescope saved fuel for years.'),
    ('cz3b', 'Long March 3B', CN, 'as', 56.3, 9, 11500, 1996, 0, '', '', 'Long_March_3B',
     lambda: cz(1.67, 23.3, 34, T([(34, 1.67), (35, 1.5), (46.5, 1.5)]) + fairing(46.5, 56.3, 2, 1.5), (3, 1.12, 16.1)) + both(lambda s: P([(s * 4.1, 1), (s * 4.5, 1), (s * 4.5, 2), (s * 4.1, 3.6)], 's')), 'It brought the lander Chang’e 4 to the Moon, the first to land on the far side.'),
    ('cz2f', 'Long March 2F', CN, 'as', 58.3, 9, 8400, 1999, 0, 'p', 'history/shenzhou', 'Long_March_2F',
     lambda: cz(1.67, 23.7, 39, T([(39, 1.67), (40.5, 1.9), (47.5, 1.9), (50.5, .6), (51.5, .45)]) + mast(51.5, 58.3, .3), (3, 1.12, 15.3)) + both(lambda s: P([(s * 4.1, 1), (s * 4.5, 1), (s * 4.5, 2), (s * 4.1, 3.6)], 's')), 'All of China’s astronauts so far have flown on it, today to the space station Tiangong.'),
    ('h2a', 'H-IIA', JP, 'as', 53, 9, 15000, 2001, 2025, '', '', 'H-IIA',
     lambda: both(lambda s: bells([s * 3.25], .9, 1.8) + tube(1.5, 11.6, 1.25, 'w', s * 3.25) + tip(11.6, 15.1, 1.25, 'w', s * 3.25)) + bells([0], 1, 2.6) + tube(2.2, 32, 2, 'o') + tube(32, 41, 2, 'k') + tip(41, 53, 2.05), 'It launched Hayabusa2, a probe that brought back pieces of an asteroid.'),
    ('gslv', 'GSLV', IN, 'as', 49.1, 7.6, 6000, 2001, 0, '', '', 'Geosynchronous_Satellite_Launch_Vehicle',
     lambda: both(lambda s: bells([s * 2.7], .7, 1.8) + tube(1.4, 17, 1.05, 'w', s * 2.7) + tip(17, 19.7, 1.05, 'w', s * 2.7)) + bells([0], .9, 1.8) + tube(1.5, 20.3, 1.4) + tube(20.3, 22, 1.4, 'k') + tube(22, 32, 1.4) + tube(32, 40.4, 1.4, 'k') + fairing(40.4, 49.1, 1.7, 1.4), 'Its boosters burn liquid fuel and its core burns solid fuel. Most rockets do it the other way round.'),
    ('atlas5', 'Atlas V', U, 'us', 62.5, 6.4, 18850, 2002, 0, 'p', '', 'Atlas_V',
     lambda: bells([-.8, .8], .7, 2) + tube(1.6, 32.5, 1.9, 'o') + both(lambda s: bells([s * 2.4], .45, 1) + tube(.9, 17, .79, 'w', s * 2.4) + tip(17, 20, .79, 'w', s * 2.4)) + tube(32.5, 36, 1.9) + fairing(36, 62.5, 2.7, 1.9), 'It sent the rovers Curiosity and Perseverance to Mars. Its successor Vulcan is taking over.'),
    ('delta4', 'Delta IV Heavy', U, 'us', 70.7, 15.3, 28370, 2004, 2024, '', '', 'Delta_IV_Heavy',
     lambda: heavy4(2.55, tube(40, 47, 2.55) + tube(47, 51, 2.55, 'o') + fairing(51, 70.7, 2.57, 2.55), 70.7), 'Three large stages side by side. In 2018 it launched the Parker probe, which flies very close to the Sun.'),
    ('falcon1', 'Falcon 1', U, 'us', 21, 1.7, 180, 2006, 2009, 'x', 'history/falcon1', 'Falcon_1',
     lambda: bells([0], .5, .9) + tube(.8, 13.6, .85) + tube(13.6, 15.2, .85, 'k') + tube(15.2, 17.4, .85) + tip(17.4, 21, .85), 'The first rocket of SpaceX. Three launches failed before the fourth reached orbit, in 2008.'),
    ('falcon9', 'Falcon 9', U, 'us', 70, 5.2, 22800, 2010, 0, 'pxr', 'rockets/falcon/out', ['SpaceX: Falcon 9', 'https://www.spacex.com/vehicles/falcon-9/'],
     falcon9, 'Its first stage lands and flies again. In 2025 it took off more often than any rocket before in one year.'),
    ('vega', 'Vega', EU, 'eu', 30, 3, 1963, 2012, 2024, '', '', 'Vega_(rocket)',
     lambda: bells([0], .9, 1.4) + tube(1.2, 11.4, 1.5) + T([(11.4, 1.5), (13, .95), (19.8, .95)]) + tube(19.8, 23, .95) + fairing(23, 30, 1.3, .95), 'A small rocket for satellites that watch the Earth. Its first three stages burn solid fuel.'),
    ('antares', 'Antares', U, 'us', 42.5, 3.9, 8000, 2013, 2023, '', '', 'Antares_(rocket)',
     lambda: bells([-.9, .9], .7, 1.8) + tube(1.5, 28.5, 1.95) + tube(28.5, 32.6, 1.95) + tip(32.6, 42.5, 1.95), 'It carried supplies to the International Space Station.'),
    ('angara', 'Angara A5', RU, 'su', 55.4, 8.9, 24500, 2014, 0, '', '', 'Angara_A5',
     lambda: both(lambda s: bells([s * 3], .8, 2) + tube(1.6, 23.5, 1.45, 'w', s * 3) + tip(23.5, 27.6, 1.45, 'w', s * 3)) + bells([0], .8, 2) + tube(1.6, 28.5, 1.45) + tube(28.5, 29.6, 1.45, 'k') + T([(29.6, 1.45), (31, 1.8), (38, 1.8)]) + fairing(38, 55.4, 2.18, 1.8), 'Built from five modules of the same kind. It is meant to replace Proton.'),
    ('cz5', 'Long March 5', CN, 'as', 57, 13, 25000, 2016, 0, '', '', 'Long_March_5',
     lambda: both(lambda s: bells([s * 4.6 - .7, s * 4.6 + .7], .6, 2) + tube(1.6, 21, 1.67, 'w', s * 4.6) + tip(21, 27.6, 1.67, 'w', s * 4.6)) + bells([-1.1, 1.1], .8, 2.6) + tube(2.2, 33.6, 2.5) + tube(33.6, 45, 2.5) + tube(33.6, 34.6, 2.5, 'l') + T([(45, 2.6), (50, 2.6), (54, 1.7), (56.4, .5), (57, 0)]), 'It launched the parts of the space station Tiangong, and two probes that brought back rocks from the Moon.'),
    ('cz7', 'Long March 7', CN, 'as', 53.1, 9, 13500, 2016, 0, '', '', 'Long_March_7',
     lambda: cz(1.67, 26, 40.6, fairing(40.6, 53.1, 2.1, 1.67), (3, 1.12, 27)) + both(lambda s: P([(s * 4.1, 1), (s * 4.5, 1), (s * 4.5, 2), (s * 4.1, 3.6)], 's')), 'It brings the supplies to the space station Tiangong.'),
    ('lvm3', 'LVM3', IN, 'as', 43.4, 11, 10000, 2014, 0, '', 'history/chandrayaan', 'LVM3',
     lambda: both(lambda s: bells([s * 3.9], 1.2, 2.4) + tube(2, 22, 1.6, 'w', s * 3.9) + tip(22, 26.2, 1.6, 'w', s * 3.9)) + bells([-.8, .8], .6, 2, 'b', 3) + tube(4.6, 26, 2) + tube(26, 33, 2) + T([(33, 2), (34, 2.5), (38.5, 2.5), (41.4, 1.6), (43, .5), (43.4, 0)]), 'It launched Chandrayaan-3, which landed near the south pole of the Moon in 2023.'),
    ('electron', 'Electron', 'New Zealand, United States', 'as', 18, 1.2, 300, 2017, 0, '', '', 'Rocket_Lab_Electron',
     lambda: bells([-.35, 0, .35], .17, .5) + tube(.4, 12.5, .6, 'k') + tube(12.5, 15.3, .6, 'k') + tip(15.3, 18, .6, 'k'), 'A small rocket of carbon fibre. Its engines are printed in 3D, and electric motors drive the pumps.'),
    ('falconh', 'Falcon Heavy', U, 'us', 70, 12.2, 63800, 2018, 0, 'xr', 'rockets/heavy/out', ['SpaceX: Falcon Heavy', 'https://www.spacex.com/vehicles/falcon-heavy/'],
     lambda: both(lambda s: falcon9(s * 3.92, False)) + falcon9(), 'Three first stages side by side, with 27 engines. The two outer ones fly back and land next to each other.'),
    ('nuri', 'Nuri', 'South Korea', 'as', 47.2, 3.5, 3300, 2021, 0, '', '', 'Nuri_(rocket)',
     lambda: bells([-.8, .8], .6, 1.6) + tube(1.3, 21.6, 1.75) + T([(21.6, 1.75), (23.2, 1.3), (36, 1.3)]) + fairing(36, 47.2, 1.4, 1.3), 'With this rocket South Korea brought its own satellites into orbit in 2022.'),
    ('zhuque2', 'Zhuque-2', CN, 'as', 49.5, 3.35, 6000, 2022, 0, '', '', 'Zhuque-2',
     lambda: bells([-.9, .9], .6, 1.6) + tube(1.3, 30, 1.67) + tube(30, 31.4, 1.67, 'k') + tube(31.4, 41, 1.67) + tip(41, 49.5, 1.67), 'In July 2023 it was the first rocket with methane as its fuel to reach orbit.'),
    ('vegac', 'Vega C', EU, 'eu', 34.8, 3.4, 2300, 2022, 0, '', '', 'Vega_C',
     lambda: bells([0], 1, 1.5) + tube(1.3, 13.2, 1.7) + T([(13.2, 1.7), (14.6, 1.2), (21.6, 1.2)]) + tube(21.6, 25.8, 1.2) + fairing(25.8, 34.8, 1.65, 1.2), 'The larger follower of Vega. Its first stage is also a booster of Ariane 6.'),
    ('sls', 'Space Launch System', U, 'us', 98, 16.1, 95000, 2022, 0, 'p', 'history/now', 'Space_Launch_System',
     lambda: both(lambda s: bells([s * 6.2], 1.8, 3) + tube(2.5, 50, 1.85, 'w', s * 6.2) + tip(50, 54, 1.85, 'w', s * 6.2)) + bells([-2.2, 2.2], 1.2, 3, 's', 1) + tube(3, 62, 4.2, 'o') + T([(62, 4.2), (68, 2.55), (80, 2.55), (84, 2.6), (87, 1.7), (90, .6)]) + mast(90, 98, .4), 'In April 2026 it sent four people around the Moon, on the flight Artemis II.'),
    ('h3', 'H3', JP, 'as', 63, 10.4, 16000, 2023, 0, '', '', 'H3_(rocket)',
     lambda: both(lambda s: bells([s * 3.95], .9, 1.8) + tube(1.5, 11.2, 1.25, 'w', s * 3.95) + tip(11.2, 14.6, 1.25, 'w', s * 3.95)) + bells([-1.2, 1.2], .9, 2.4) + tube(2, 37, 2.6, 'o') + tube(37, 46.6, 2.6) + T([(46.6, 2.6), (56, 2.6), (60, 1.7), (62.4, .5), (63, 0)]), 'Japan’s new large rocket. The first flight failed, the second one in 2024 reached orbit.'),
    ('starship', 'Starship', U, 'us', 124, 15.2, 100000, 2023, 0, 'xr', 'rockets/starship/out', ['SpaceX: Starship', 'https://www.spacex.com/vehicles/starship/'],
     ship, 'The largest rocket so far. In December 2026 the launch tower caught both of its parts, for the first time.'),
    ('vulcan', 'Vulcan', U, 'us', 61.6, 8.8, 27200, 2024, 0, '', '', 'Vulcan_Centaur',
     lambda: bells([-1.2, 1.2], .9, 2.4) + tube(2, 35, 2.7) + tube(12, 28, 2.7, 'r') + both(lambda s: bells([s * 3.6], .5, 1) + tube(.9, 19.5, .8, 'w', s * 3.6) + tip(19.5, 22, .8, 'w', s * 3.6)) + tube(35, 46, 2.7) + T([(46, 2.7), (54, 2.7), (58, 1.9), (60.8, .6), (61.6, 0)]), 'The follower of Atlas V and Delta IV. Its first stage burns methane.'),
    ('ariane6', 'Ariane 6', EU, 'eu', 63, 12.2, 21600, 2024, 0, '', '', 'Ariane_6',
     lambda: both(lambda s: bells([s * 4.4], 1.2, 2) + tube(1.6, 18.5, 1.7, 'w', s * 4.4) + tip(18.5, 22.5, 1.7, 'w', s * 4.4)) + bells([0], 1.1, 3) + tube(2.6, 30, 2.7) + tube(30, 43, 2.7) + tube(30, 31, 2.7, 'k') + T([(43, 2.7), (53, 2.7), (58, 2), (61.6, .8), (63, 0)]), 'Europe’s large rocket today. It flies with two or four boosters, depending on the load.'),
    ('newglenn', 'New Glenn', U, 'us', 98, 12.6, 45000, 2025, 0, 'r', '', 'New_Glenn',
     lambda: bells([-2.4, 0, 2.4], .9, 2.4) + tube(2, 54, 3.5) + both(lambda s: P([(s * 3.5, 5), (s * 6.3, 5.4), (s * 6.3, 7), (s * 3.5, 12)], 'l') + P([(s * 3.5, 50), (s * 5, 50), (s * 5, 52.6), (s * 3.5, 53.6)], 'l')) + tube(54, 57.5, 3.5, 'k') + tube(57.5, 76, 3.5) + T([(76, 3.5), (86, 3.5), (92, 2.6), (96.4, 1), (98, 0)]), 'In November 2025 its first stage landed on a ship at sea, on only its second flight.'),
    ('reusable', 'Our rocket', '', '', 57, 5.6, 8000, 0, 0, 'r', 'rockets/reusable/out', None,
     lambda: bells([-1.4, 0, 1.4], .56, 1.6) + tube(1.5, 4, 2.2, 'k') + tube(4, 31.6, 2.2) + tube(29.3, 30.3, 2.2, 'o') + tube(31.6, 37, 2.2, 'k') + T([(37, 2.2), (46.2, 2.2), (47.2, 2.55), (52, 2.55), (54.6, 2.14), (56.4, 1), (57, 0)]) + both(lambda s: P([(s * 2.1, 1.6), (s * 2.8, 1.8), (s * 2.6, 8), (s * 2.1, 10.8)], 'k')), 'Our own design, invented for this site. You can take it apart, and fly it.'),
]
R_BY = {r[0]: r[-2] for r in R}
R.sort(key=lambda r: (r[7] or 9999, r[0]))

if __name__ == '__main__':
    draw, rows = {'world-tones': f'<svg class="wtones" width="0" height="0" aria-hidden="true"><defs>{TONES}</defs></svg>'}, []
    draw['world-person'] = '<svg class="wr" viewBox="-5 -18 10 18" style="--w:1;--h:1.8" aria-hidden="true"><path d="M-3 0l.5-9q-1-5 2.5-5q3.5 0 2.5 5l.5 9h-2l-1-7l-1 7z" fill="#F5A25A"/><circle cy="-16" r="2" fill="#F0D2B4"/></svg>'
    for (rid, name, land, region, h, w, kg, y0, y1, marks, page, src, body, say) in R:
        MAX[:] = [0, 0]
        svg = body()
        assert abs(MAX[1] - h) <= .012 * h + .05, (rid, 'drawn', MAX[1], 'm tall, listed', h)
        assert abs(2 * MAX[0] - w) <= .05 * w + .12, (rid, 'drawn', round(2 * MAX[0], 2), 'm wide, listed', w)
        W = math.ceil(MAX[0] * 20) + 4
        H = round(h * 10) + 2
        draw['world-' + rid] = f'<svg class="wr" viewBox="{-W // 2} {-H} {W} {H}" style="--w:{W / 10:g};--h:{H / 10:g}" aria-hidden="true"><g stroke="{INK}">{svg}</g></svg>'
        if isinstance(src, str):
            src = ['Wikipedia: ' + name, 'https://en.wikipedia.org/wiki/' + src]
        rows.append([rid, name, land, region, h, w, kg, y0, y1, marks, page, say, src])
    size = publish('world', draw)
    install('WORLD', 'const WORLD = [\n' + ',\n'.join(js(r) for r in rows) + '\n];')
    print(f'world: {len(rows)} rockets, drawings {size:,} bytes')
