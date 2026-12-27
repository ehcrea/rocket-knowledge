"""Our own rocket, the one a visitor flies: four drawings, its numbered parts and its facts.

    python3 tools/drawings/reusable.py

Checks the numbers first (spacing, inside the picture, inside their part unless a line leads to it).
"""
import math

from kit import *

T = {  # n: (name, what it does and why)
    1: ('Fairing', 'A light shell that protects the payload from the wind and the heat on the way up. Above about 110 km there is almost no air left, so it splits in two and falls away: carrying it further would waste fuel.'),
    2: ('Payload', 'What the whole rocket is for. Here it is a satellite of 8 tonnes, with its solar panels folded to fit. That is only about 1.5% of the weight on the launch pad.'),
    3: ('Payload adapter', 'The ring that holds the payload during the shaking launch. In orbit it lets go, and springs push the payload gently away.'),
    4: ('Flight computers', 'They work out where the rocket is and where it should go, many times a second, and turn the engines to steer. There are several, so that one can fail without ending the flight.'),
    5: ('Second-stage oxygen tank', 'There is no air in space, so a rocket brings its own oxygen. As a liquid at about −183 °C it takes far less room than as a gas.'),
    6: ('Second-stage fuel tank', 'Holds kerosene for the second stage. This stage gives the payload most of its speed: the first stage stops at about 2.8 km/s, and orbit needs about 7.8.'),
    7: ('Second-stage engine', 'One engine that starts after the first stage has dropped away, where there is almost no air. It can stop and start again, to reach the right orbit.'),
    8: ('Vacuum nozzle', 'Much wider than the nozzles below. Without air pressing on it, the gas can spread further inside the nozzle and leave faster, so each kilogram of fuel gives more push.'),
    9: ('Interstage', 'A strong ring that joins the two stages and covers the second-stage engine. It stays on the first stage when they separate.'),
    10: ('Grid fins', 'Four small lattice wings, folded flat during the launch. They open on the way down and steer the falling stage to its landing place.'),
    11: ('Gas thrusters', 'Small jets of cold gas that turn the empty stage around in space, where fins have no air to work on.'),
    12: ('First-stage oxygen tank', 'The largest tank on the rocket. Burning kerosene takes far more oxygen than kerosene. Its wall is also the outside of the rocket: a second wall would only add weight.'),
    13: ('First-stage fuel tank', 'Holds kerosene, much like the fuel of a jet aircraft. It can stay at normal temperature, which makes it easy to store.'),
    14: ('Shared tank wall', 'One curved wall between oxygen and fuel, in place of two. It saves weight and length. The curve lets a thin wall stand the pressure.'),
    15: ('Oxygen pipe', 'Brings oxygen from the upper tank, straight through the fuel tank, to the engines at the bottom.'),
    16: ('Helium bottles', 'Hold helium under very high pressure. As a tank empties, helium fills the space. This keeps the thin walls stiff and the pumps supplied.'),
    17: ('Thrust structure', 'A strong frame that takes the push of all seven engines and spreads it evenly into the thin tank wall above.'),
    18: ('First-stage engines', 'Seven engines, together about 7,600 kN of thrust at sea level: enough to lift 775 tonnes. For the landing only the middle one is needed.'),
    19: ('Nozzle', 'Hot gas squeezes through the narrow throat and then spreads out in the bell. That turns heat and pressure into speed, straight backwards.'),
    20: ('Landing legs', 'Four legs, folded against the side. They swing out just before the landing, and are kept light because every kilogram has to be carried up first.'),
    21: ('Heat shield', 'Protects the pipes and the tank from the glowing gas around the engines, both at launch and when the stage falls back through the air, tail first.'),
    22: ('Cable duct', 'A cover along the outside for cables and thin pipes. There is no room for them inside, because the tanks fill the whole width.'),
    23: ('Slosh rings', 'Rings on the inside of the tank wall that calm the liquid. Without them it could swing from side to side and push the rocket off course.'),
}
FACTS = [('Length', '57 m'), ('Width', '4.4 m'), ('Weight at launch', '544 t'), ('Fuel and oxygen', '508 t, 93% of the weight'), ('Payload to low orbit', '8 t'), ('Thrust at launch', '7,600 kN'), ('Stages', '2, the first one lands again'), ('Fuel', 'Kerosene and liquid oxygen')]

VIEWS, SPOTS = {}, {}


def spot(v, n, box, at, to=None):
    """box: [x, y, w, h] of the part; at: where its number stands; to: the point a leader line runs to."""
    SPOTS.setdefault(v, []).append([n, *[round(b, 1) for b in box], *[round(b, 1) for b in at]] + ([round(b, 1) for b in to] if to else []))


def svg(v, w, h, body):
    lines = ''.join(path(f'M{f(z[5])} {f(z[6])} L{f(z[7])} {f(z[8])}', stroke='#F3F0E8', w=1.6) + circ(z[7], z[8], 2.6, '#F3F0E8', INK, .8) for z in SPOTS[v] if len(z) > 7)
    VIEWS[v] = dict(w=w, h=h, svg=f'<svg class="rk-dr" viewBox="0 0 {w} {h}" aria-hidden="true">{body}<g class="lead">{lines}</g></svg>')


# ---------------- outside: rolling to the launch pad at dusk, lying on its transporter
def outside():
    v, S = 'out', Side(16, 44, 158, 'ro')
    X, Y = S.X, S.Y
    b = defs('ro') + '<defs>' + shade('rosky', [(0, '#0B1730'), (.45, '#2B3B63'), (.72, '#8C5A62'), (.86, '#E09A62'), (1, '#F0BE80')]) + shade('rogr', [(0, '#3A3B45'), (1, '#1B222E')]) + '</defs>'
    b += rect(0, 0, 1000, 340, 'url(#rosky)', None) + stars(46, 1000, 120, 11)
    b += path('M0 262 L70 250 L150 256 L260 238 L340 250 L470 244 L600 254 L720 240 L820 250 L910 242 L1000 252 V290 H0 Z', '#4A3F54', None)
    b += rect(0, 262, 1000, 78, 'url(#rogr)', None)
    b += rect(0, 274, 1000, 66, '#454A55', None) + path('M0 274 H1000', stroke='#7C828D', w=1.5) + path('M0 312 H1000', stroke='#C9B26A', w=3, extra='stroke-dasharray="34 26" opacity=".7"')
    b += f'<ellipse cx="430" cy="277" rx="370" ry="6" fill="#1B222E" opacity=".55"/>'
    # transporter: a long lattice beam on wheel sets, with cradles
    x0, x1, y0, y1 = X(3), X(45), 218, 240
    b += rect(x0, y0, x1 - x0, 6, '#C7B04A') + rect(x0, y1, x1 - x0, 7, '#A88F2F')
    n = 28
    d = ''
    for i in range(n):
        a, c = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n
        d += f'M{f(a)} {y1} L{f((a + c) / 2)} {y0 + 6} L{f(c)} {y1} '
    b += path(d, stroke='#8A7527', w=2.4)
    for m in (12.6, 25.4, 40.4):
        b += path(f'M{f(X(m) - 15)} 219 V{f(Y(-1.4))} Q{f(X(m))} {f(Y(-2.7))} {f(X(m) + 15)} {f(Y(-1.4))} V219 Z', '#7C868D')
    for m in (6.5, 18, 30, 41.5):
        b += rect(X(m) - 34, 247, 68, 12, '#3A4650')
        for k in (-24, -8, 8, 24):
            b += circ(X(m) + k, 266, 8.4, '#1B2730') + circ(X(m) + k, 266, 3.2, '#8E9CA5', None)
    b += S.outside()
    # a person for the size
    px = 962
    b += circ(px, 260.6, 2.8, '#F0D2B4', None) + path(f'M{px - 3.4} 286 L{px - 2.9} 272 Q{px - 4} 264.4 {px} 264 Q{px + 4} 264.4 {px + 2.9} 272 L{px + 3.4} 286 H{px + .8} L{px} 274 L{px - .8} 286 Z', '#F08A3C', None)
    r = 35.2
    spot(v, 1, [X(46.2), 158 - 41, X(57) - X(46.2), 82], (X(51.5), 158))
    spot(v, 22, [X(4.2), 155, X(45.2) - X(4.2), 7], (X(27.6), 58), (X(27.6), 158))
    spot(v, 4, [X(45.4), 158 - r, .8 * 16, 70.4], (X(45.8), 66), (X(45.8), 128))
    spot(v, 5, [X(40.6), 158 - r, 4.8 * 16, 70.4], (X(43), 158))
    spot(v, 6, [X(37), 158 - r, 3.6 * 16, 70.4], (X(38.8), 158))
    spot(v, 9, [X(31.6), 158 - r, 5.4 * 16, 70.4], (X(32.4), 158 + 18))
    spot(v, 10, [X(33.2), 158 - 39, 2.4 * 16, 78], (X(34.4), 78), (X(34.4), 133))
    spot(v, 11, [X(35.8), 158 - 7, .9 * 16, 14], (X(37.6), 92), (X(36.27), 158))
    spot(v, 12, [X(14.4), 158 - r, 17.2 * 16, 70.4], (X(21), 142))
    spot(v, 13, [X(4), 158 - r, 10.4 * 16, 70.4], (X(12.6), 176))
    spot(v, 17, [X(1.4), 158 - r, 2.6 * 16, 70.4], (X(2.9), 74), (X(2.9), 128))
    spot(v, 20, [X(1.7), 158 - 46, 9.3 * 16, 92], (X(7.4), 90), (X(7), 118))
    spot(v, 18, [X(-.1), 158 - r, 1.5 * 16, 70.4], (24, 98), (X(.6), 134))
    spot(v, 19, [X(-.3), 158 - 11, 1.1 * 16, 22], (22, 206), (X(.35), 162))
    svg(v, 1000, 340, b)


# ---------------- cut open, at a larger scale, in two rows
def engine_cut(S, a, y, k=1, fill='bz'):
    """One engine cut along its length: bell, chamber, pump. a: metre of the nozzle end; k: size."""
    X, Y = S.X, S.Y
    o = S.bell(a, a + 1.5 * k, .2 * k, .56 * k, S.g(fill), y)
    o += path(f'M{f(X(a))} {f(Y(y + .42 * k))} C{f(X(a + .8 * k))} {f(Y(y + .36 * k))} {f(X(a + 1.2 * k))} {f(Y(y + .16 * k))} {f(X(a + 1.5 * k))} {f(Y(y + .1 * k))} V{f(Y(y - .1 * k))} C{f(X(a + 1.2 * k))} {f(Y(y - .16 * k))} {f(X(a + .8 * k))} {f(Y(y - .36 * k))} {f(X(a))} {f(Y(y - .42 * k))} Z', '#F6C27A', None)
    o += rect(X(a + 1.5 * k), Y(y + .3 * k), .62 * k * S.s, .6 * k * S.s, S.g('mt'), rx=4) + rect(X(a + 1.56 * k), Y(y + .17 * k), .42 * k * S.s, .34 * k * S.s, '#F08A3C', None, rx=3)
    return o


def liquid(S, a, b, fill, level=.93, r=2.08, bow0=.5, bow1=.5):
    """A tank with curved ends, filled up to level of its length, with gas above."""
    X, Y = S.X, S.Y
    t, bo = Y(r), Y(-r)
    d = lambda m0, m1, q0, q1: f'M{f(X(m0))} {f(t)} H{f(X(m1))} Q{f(X(m1 + q1 * 2))} {f(Y(0))} {f(X(m1))} {f(bo)} H{f(X(m0))} Q{f(X(m0 + q0 * 2))} {f(Y(0))} {f(X(m0))} {f(t)} Z'
    m = a + (b - a) * level
    return path(d(a, b, bow0, bow1), '#E9EEF0') + path(f'M{f(X(a))} {f(t)} H{f(X(m))} V{f(bo)} H{f(X(a))} Q{f(X(a + bow0 * 2))} {f(Y(0))} {f(X(a))} {f(t)} Z', S.g(fill), None) + path(d(a, b, bow0, bow1), 'none', w=2.2)


def rings(S, a, b, n):
    X, Y, o = S.X, S.Y, ''
    for i in range(n):
        x = X(a + (b - a) * (i + .5) / n)
        for sg in (1, -1):
            y = Y(sg * 2.08)
            o += path(f'M{f(x)} {f(y)} V{f(y + sg * 9)}', stroke='#4A5A66', w=3)
    return o


def cut():
    v = 'cut'
    U, L = Side(27, -790, 118, 'rc'), Side(27, 62, 322, 'rc')
    b = defs('rc') + '<defs>' + shade('rcbg', [(0, '#101F36'), (1, '#22344F')]) + '</defs>' + rect(0, 0, 1000, 440, 'url(#rcbg)', None)
    b += path(''.join(f'M{x} 0 V440 ' for x in range(50, 1000, 50)) + ''.join(f'M0 {y} H1000 ' for y in range(40, 440, 50)), stroke='#FFFFFF', w=.6, extra='opacity=".06"')
    b += text(778, 62, 'Second stage and payload', 15, '#E9C9A8') + text(20, 236, 'First stage', 15, '#E9C9A8')
    for i, (c, n) in enumerate(((LOX, 'Liquid oxygen'), (FUEL, 'Kerosene'), (HELIUM, 'Helium'))):
        b += rect(778, 88 + i * 26, 15, 15, c, PAPER, 1, 3) + text(802, 101 + i * 26, n, 15, PAPER)
    X, Y = U.X, U.Y
    # upper row: interstage (cut), second stage, fairing
    b += U.tube(31.6, 37, '#33495A') + rect(X(31.6), Y(2.02), 5.4 * 27, 4.04 * 27, '#152534', '#0B1722', 1)
    b += engine_cut(U, 33.1, 0, 1.75, 'mt')
    b += path(f'M{f(X(36.9))} {f(Y(1.9))} L{f(X(36.2))} {f(Y(.5))} M{f(X(36.9))} {f(Y(-1.9))} L{f(X(36.2))} {f(Y(-.5))}', stroke='#A9B4BA', w=4)
    b += U.fin(1) + U.fin(-1)
    for sg in (1, -1):
        b += rect(X(36), Y(2.3) if sg > 0 else Y(-1.75), .55 * 27, .55 * 27, PAPER, sw=1)
    b += U.tube(37, 45.4, U.g('wh'))
    b += liquid(U, 37.5, 40.6, 'fu', 1, bow0=-.45) + liquid(U, 40.6, 45, 'lx', .9, bow1=.2)
    b += rect(X(37), Y(.14), X(41.5) - X(37), .28 * 27, U.g('mt'), sw=1)
    for sg in (1, -1):
        b += f'<ellipse cx="{f(X(43.9))}" cy="{f(Y(sg * 1.35))}" rx="{f(.62 * 27)}" ry="{f(.42 * 27)}" fill="{HELIUM}" stroke="{INK}" stroke-width="1.4"/>'
    b += U.tube(45.4, 46.2, U.g('nv')) + rect(X(45.5), Y(1.7), .55 * 27, 1.1 * 27, '#7FD08A', sw=1) + rect(X(45.5), Y(-.6), .55 * 27, 1.1 * 27, '#7FD08A', sw=1)
    b += path(U.fairing_d(), U.g('wh')) + f'<path d="{U.fairing_d()}" fill="#152534" stroke="{INK}" stroke-width="1" transform="translate({f(X(51) * .055)} {f(Y(0) * .06)}) scale(.945 .94)"/>'
    b += path(f'M{f(X(46.2))} {f(Y(1.5))} L{f(X(47.4))} {f(Y(.95))} V{f(Y(-.95))} L{f(X(46.2))} {f(Y(-1.5))} Z', U.g('mt'))
    b += U.satellite(47.4)
    # lower row: first stage
    X, Y = L.X, L.Y
    b += L.tube(1.4, 4, L.g('nv')) + rect(X(1.7), Y(2), 2.2 * 27, 4 * 27, '#152534', '#0B1722', 1)
    b += path(f'M{f(X(3.95))} {f(Y(2.05))} L{f(X(2.6))} {f(Y(1.45))} L{f(X(3.95))} {f(Y(.72))} L{f(X(2.6))} {f(Y(0))} L{f(X(3.95))} {f(Y(-.72))} L{f(X(2.6))} {f(Y(-1.45))} L{f(X(3.95))} {f(Y(-2.05))}', stroke='#A9B4BA', w=4)
    b += rect(X(2.45), Y(1.95), .2 * 27, 3.9 * 27, L.g('mt'), sw=1)
    for y in (-1.45, 0, 1.45):
        b += engine_cut(L, 0, y, 1)
    b += rect(X(1.35), Y(2.2), .26 * 27, 4.4 * 27, '#6B4A3A', sw=1)
    b += L.tube(4, 31.6, L.g('wh'))
    b += liquid(L, 4.5, 14.4, 'fu', 1, bow0=-.5) + liquid(L, 14.4, 31.1, 'lx', .95, bow1=.25)
    b += rings(L, 5, 13.6, 4) + rings(L, 16.4, 30, 6)
    b += rect(X(2.7), Y(.24), X(15.3) - X(2.7), .48 * 27, L.g('mt'), sw=1.2)
    for m, sg in ((27.4, 1), (27.4, -1), (29.2, 1), (29.2, -1)):
        b += f'<ellipse cx="{f(X(m))}" cy="{f(Y(sg * 1.2))}" rx="{f(.75 * 27)}" ry="{f(.46 * 27)}" fill="{HELIUM}" stroke="{INK}" stroke-width="1.4"/>'
    b += L.leg(1) + L.leg(-1)
    b += path(f'M{f(X(31.6))} {f(Y(2.2))} V{f(Y(-2.2))}', stroke=ORANGE, w=3, extra='stroke-dasharray="6 5"')
    X, Y = U.X, U.Y
    r = 59.4
    spot(v, 1, [X(46.2), 118 - 69, X(57) - X(46.2), 138], (X(54.6), 84))
    spot(v, 2, [X(47.4), 118 - 49, 5.4 * 27, 98], (X(49.4), 118))
    spot(v, 3, [X(46.2), 118 - 41, 1.2 * 27, 82], (X(46.9), 208), (X(46.8), 140))
    spot(v, 4, [X(45.4), 118 - r, .8 * 27, 2 * r], (X(45.8), 28), (X(45.8), 88))
    spot(v, 5, [X(40.6), 118 - r, 4.8 * 27, 2 * r], (X(42.6), 142))
    spot(v, 6, [X(37.1), 118 - r, 3.5 * 27, 2 * r], (X(39), 90))
    spot(v, 16, [X(43.2), 118 - 50, 1.4 * 27, 28], (X(43.9), 82))
    spot(v, 7, [X(35.6), 118 - 20, 1.4 * 27, 40], (X(36.1), 26), (X(36.1), 112))
    spot(v, 8, [X(33), 118 - 27, 2.7 * 27, 54], (X(33.9), 118))
    spot(v, 9, [X(31.6), 118 - r, 5.4 * 27, 2 * r], (X(32.3), 160))
    spot(v, 10, [X(33.4), 118 + 58, 2.6 * 27, 12], (X(34.6), 208), (X(34.5), 182))
    spot(v, 11, [X(35.9), 118 + 46, .8 * 27, 18], (X(37.6), 208), (X(36.27), 173))
    X, Y = L.X, L.Y
    spot(v, 12, [X(14.9), 322 - r, 16.7 * 27, 2 * r], (X(21), 322))
    spot(v, 13, [X(4.4), 322 - r, 10 * 27, 2 * r], (X(9.4), 290))
    spot(v, 14, [X(14.3), 322 - r, 1 * 27, 2 * r], (X(14.9), 236), (X(14.9), 292))
    spot(v, 15, [X(4), 322 - 9, 11 * 27, 18], (X(7), 322))
    spot(v, 16, [X(26.5), 322 - 46, 3.6 * 27, 28], (X(28.3), 290))
    spot(v, 23, [X(16.8), 322 + 44, 13 * 27, 14], (X(23.2), 412), (X(23.2), 372))
    spot(v, 17, [X(2.4), 322 - r, 1.6 * 27, 2 * r], (X(3.4), 246), (X(3.3), 280))
    spot(v, 18, [X(1.4), 322 - 48, 1 * 27, 96], (24, 268), (X(1.8), 284))
    spot(v, 19, [X(-.1), 322 - 55, 1.45 * 27, 110], (26, 322), (X(.5), 322))
    spot(v, 21, [X(1.3), 322 - r, 9, 2 * r], (40, 412), (X(1.48), 378))
    spot(v, 20, [X(1.7), 322 + 59, 9.3 * 27, 18], (X(6), 412), (X(6), 390))
    svg(v, 1000, 440, b)


# ---------------- the engines from below
def base():
    v, cx, cy, s = 'base', 330, 220, 72
    b = '<defs><radialGradient id="rbn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#120E0C"/><stop offset=".32" stop-color="#2A1F19"/><stop offset=".36" stop-color="#6B4F3B"/><stop offset=".9" stop-color="#C9A27E"/><stop offset="1" stop-color="#6E543F"/></radialGradient>' + shade('rbbg', [(0, '#101F36'), (1, '#22344F')]) + shade('rbs', [(0, '#7A5644'), (1, '#4B3429')], 1, 1) + '</defs>' + defs('rb')
    b += rect(0, 0, 1000, 440, 'url(#rbbg)', None) + stars(60, 1000, 440, 5)
    # grid fins, folded, straight up, down, left and right; legs between them
    for a in (45, 135, 225, 315):
        b += f'<g transform="rotate({a} {cx} {cy})">' + rect(cx - 80, cy - 2.2 * s - 25, 160, 25, '#5C6B75') + path(''.join(f'M{cx - 80 + i * 16} {f(cy - 2.2 * s - 25)} v25 ' for i in range(1, 10)) + f'M{cx - 80} {f(cy - 2.2 * s - 12.5)} h160', w=1.2, stroke='#1B2A36') + '</g>'
    for a in (0, 90, 180, 270):
        b += f'<g transform="rotate({a} {cx} {cy})">' + path(f'M{cx - 54} {f(cy - 2.14 * s)} L{cx - 40} {f(cy - 2.82 * s)} H{cx + 40} L{cx + 54} {f(cy - 2.14 * s)} Z', '#2B4356') + path(f'M{cx - 24} {f(cy - 2.7 * s)} H{cx + 24}', stroke='#6E8798', w=3) + '</g>'
    b += circ(cx, cy, 2.2 * s, '#D9DAD4', sw=2) + circ(cx, cy, 2.08 * s, 'url(#rbs)', sw=1.6)
    for a in range(0, 360, 30):
        q = math.radians(a + 15)
        b += path(f'M{f(cx + 2.06 * s * math.cos(q))} {f(cy + 2.06 * s * math.sin(q))} L{f(cx + 1.0 * s * math.cos(q))} {f(cy + 1.0 * s * math.sin(q))}', stroke='#2E1F18', w=1, extra='opacity=".6"')
    E = [(cx, cy)] + [(cx + 1.42 * s * math.cos(math.radians(a)), cy + 1.42 * s * math.sin(math.radians(a))) for a in range(0, 360, 60)]
    for x, y in E:
        b += circ(x, y, .6 * s, '#22150F', None) + circ(x, y, .56 * s, 'url(#rbn)', sw=1.6) + circ(x, y, .17 * s, '#080606', '#C9A27E', 1)
    # which engines burn when
    b += text(610, 62, 'Which engines burn?', 18, PAPER)
    for i, (name, on) in enumerate((('Launch: all seven', range(7)), ('Slowing down: three', (0, 1, 4)), ('Landing: one', (0,)))):
        y = 128 + i * 112
        b += circ(660, y, 44, '#3B2A22', '#8FA0AC', 1.5)
        for j in range(7):
            q = math.radians((j - 1) * 60)
            x1, y1 = (660, y) if j == 0 else (660 + 28 * math.cos(q), y + 28 * math.sin(q))
            b += circ(x1, y1, 11, '#F5A03C' if j in on else '#1A120E', '#C9A27E', 1.2) + (circ(x1, y1, 5, '#FFF0C8', None) if j in on else '')
        b += text(724, y + 6, name, 17, PAPER)
    spot(v, 18, [cx - 2 * s, cy - 2 * s, 4 * s, 4 * s], (E[2][0] + 4, E[2][1] + 4))
    spot(v, 19, [E[0][0] - 40, E[0][1] - 40, 80, 80], (cx, cy))
    spot(v, 21, [cx - 62, cy - 149, 124, 34], (cx, cy - 124))
    spot(v, 20, [cx + 2.14 * s, cy - 54, 50, 108], (cx + 238, cy), (cx + 182, cy))
    q = 2.38 * s * math.sqrt(.5)
    spot(v, 10, [cx - q - 50, cy - q - 50, 90, 90], (cx - q - 60, cy - q + 4), (cx - q, cy - q))
    svg(v, 1000, 440, b)


# ---------------- the stages coming apart, high above the Earth
def apart():
    v = 'apart'
    b = defs('ra') + '<defs>' + shade('rabg', [(0, '#050B18'), (.7, '#0E2140'), (1, '#1C3F6B')]) + '<radialGradient id="rae" cx=".5" cy="0" r="1"><stop offset="0" stop-color="#7FC4EA"/><stop offset=".12" stop-color="#3F86BC"/><stop offset="1" stop-color="#123A66"/></radialGradient></defs>'
    b += rect(0, 0, 1000, 340, 'url(#rabg)', None) + stars(90, 1000, 270, 3)
    b += path('M-20 330 Q500 236 1020 330 V360 H-20 Z', 'url(#rae)', '#BFE6FA', 2.5)
    b += path('M120 312 Q240 288 330 296 M420 288 Q520 280 600 292 M690 300 Q800 296 880 318', stroke='#E8F4FA', w=5, extra='opacity=".55" stroke-linecap="round"')
    s, y = 13, 150
    A = Side(s, 22, y, 'ra')
    b += A.outside(second=False, nose=False)
    # cold gas puffs from the first stage
    b += path(f'M{f(A.X(36.3))} {f(A.Y(2.4))} l-7 -20 h14 Z M{f(A.X(36.3))} {f(A.Y(-2.4))} l-7 20 h14 Z', '#DCEBF2', None, extra='opacity=".7"')
    B = Side(s, 82, y, 'ra')
    b += B.bell(32.9, 36.2, .4, 1.05, B.g('mt')) + rect(B.X(36.2), B.Y(.5), .8 * s, s, B.g('mt'), sw=1)
    b += B.outside(first=False, nose=False)
    b += path(f'M{f(B.X(32.8))} {f(B.Y(.9))} L{f(B.X(31.1))} {f(B.Y(.3))} L{f(B.X(32))} {f(B.Y(0))} L{f(B.X(31.1))} {f(B.Y(-.3))} L{f(B.X(32.8))} {f(B.Y(-.9))} Z', '#9FC9F2', None, extra='opacity=".75"')
    b += path(f'M{f(B.X(46.2))} {f(B.Y(1.5))} L{f(B.X(47.2))} {f(B.Y(.95))} V{f(B.Y(-.95))} L{f(B.X(46.2))} {f(B.Y(-1.5))} Z', B.g('mt'))
    C = Side(s, 104, y, 'ra')
    b += C.satellite(48)
    F = Side(s, 138, y, 'ra')
    for sg, rot in ((1, -9), (-1, 9)):
        d = F.fairing_d(half=1)
        cx = F.X(50)
        inner = path(d, F.g('wh')) + path(f'M{f(F.X(46.2))} {f(y)} H{f(F.X(57))}', w=2, stroke='#5C6B75')
        if sg < 0:
            inner = f'<g transform="translate(0 {2 * y}) scale(1 -1)">{inner}</g>'
        b += f'<g transform="translate(0 {-sg * 52}) rotate({rot} {f(cx)} {y})">{inner}</g>'
    b += text(A.X(16), 262, 'First stage: flies back and lands', 15, PAPER, 'middle') + text(B.X(41), 262, 'Second stage', 15, PAPER, 'middle') + text(C.X(50.4), 262, 'Payload', 15, PAPER, 'middle')
    r = 28.6
    spot(v, 12, [A.X(14.4), y - r, 17.2 * s, 2 * r], (A.X(22), y - 12))
    spot(v, 13, [A.X(4), y - r, 10.4 * s, 2 * r], (A.X(12.4), y + 12))
    spot(v, 18, [A.X(0), y - r, 3.5 * s, 2 * r], (A.X(.9), 84), (A.X(.9), y - 18))
    spot(v, 20, [A.X(1.7), y - 37, 9.3 * s, 74], (A.X(7), 84), (A.X(6.4), y - 32))
    spot(v, 9, [A.X(31.6), y - r, 5.4 * s, 2 * r], (A.X(32.4), y + 12))
    spot(v, 10, [A.X(33.2), y - 34, 2.7 * s, 68], (A.X(33.6), 84), (A.X(34.2), y - 22))
    spot(v, 11, [A.X(35.7), y - 7, 1 * s, 14], (A.X(37.6), 218), (A.X(36.27), y))
    spot(v, 8, [B.X(32.8), y - 14, 2.6 * s, 28], (B.X(33.8), 84), (B.X(33.8), y - 6))
    spot(v, 7, [B.X(35.4), y - 8, 1.6 * s, 16], (B.X(36.4), 216), (B.X(36.4), y + 4))
    spot(v, 6, [B.X(37), y - r, 3.6 * s, 2 * r], (B.X(38.7), y))
    spot(v, 5, [B.X(40.6), y - r, 4.8 * s, 2 * r], (B.X(43), y))
    spot(v, 4, [B.X(45.4), y - r, .8 * s, 2 * r], (B.X(45.8), 84), (B.X(45.8), y - 20))
    spot(v, 3, [B.X(46.2), y - 20, 1.1 * s, 40], (B.X(46.7), 216), (B.X(46.7), y + 10))
    spot(v, 2, [C.X(48), y - 24, 5.4 * s, 48], (C.X(50), y))
    spot(v, 1, [F.X(45.6), 44, 11.8 * s, 60], (F.X(50.4), 80))
    svg(v, 1000, 340, b)


def check():
    bad = 0
    for v, zs in SPOTS.items():
        w, h = VIEWS[v]['w'], VIEWS[v]['h']
        for i, z in enumerate(zs):
            n, x, y, bw, bh, bx, by = z[:7]
            if not (14 <= bx <= w - 14 and 14 <= by <= h - 14):
                print(f'{v} {n}: number outside the picture ({bx}, {by})'); bad += 1
            if x < -4 or y < 0 or x + bw > w + 1 or y + bh > h:
                print(f'{v} {n}: box outside the picture'); bad += 1
            px, py = z[7:9] if len(z) > 7 else (bx, by)
            if not (x - 1 <= px <= x + bw + 1 and y - 1 <= py <= y + bh + 1):
                print(f'{v} {n}: points beside its part'); bad += 1
            for q in zs[i + 1:]:
                d = math.hypot(q[5] - bx, q[6] - by)
                if d < 30:
                    print(f'{v} {n} and {q[0]}: numbers {d:.0f} apart'); bad += 1
    assert not bad


for draw in (outside, cut, base, apart):
    draw()
check()
if __name__ == '__main__':
    size = publish('reusable', {f'reusable-{v}': d['svg'] for v, d in VIEWS.items()})
    entry = {'id': 'reusable', 'group': 'fly', 'label': 'Reusable rocket', 'title': 'Reusable rocket', 'kicker': 'Our own design',
             'intro': 'A rocket with two stages that carries satellites to orbit. The first stage does the heavy lifting, then flies back and lands on its legs, ready to be used again. This is our own design, with sizes typical of rockets that fly today.',
             'facts': FACTS, 'list': [T[n][0] for n in sorted(T)], 'text': [T[n][1] for n in sorted(T)],
             'views': {v: {'w': d['w'], 'h': d['h'], 'spots': SPOTS[v]} for v, d in VIEWS.items()}}
    install('R:reusable', js(entry) + ',')
    print(f'reusable: {len(T)} parts, drawings {size:,} bytes')
