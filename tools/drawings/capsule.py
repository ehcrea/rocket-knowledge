"""Our own crew capsule, the one of the exercise "Come home": three drawings and its numbered parts.

Metres above the nozzle end of the service module; the base of the capsule is at 5. The outline is the one in tools/game/launch.js.

    python3 tools/drawings/capsule.py
"""
from rocketkit import *

T = {
    1: ('Docking ring', 'Here the capsule can join a space station. In its middle is a hatch, through which the crew floats across.'),
    2: ('Parachutes', 'Packed tightly around the tunnel at the top. Small ones open 8 km up, three large ones at 3 km. With them the capsule meets the sea at 29 km/h.'),
    3: ('Cabin', 'An airtight room with air at the same pressure as on the ground. The outer shell around it takes the heat, so that the cabin does not have to.'),
    4: ('Seats', 'Four seats. The crew lies on its back, because people stand strong braking best when it pushes them into the seat from chest to back.'),
    5: ('Screens and controls', 'The capsule flies by itself. The crew watches on the screens and can take over.'),
    6: ('Windows', 'Several thick panes, one behind the other. The outer one takes the heat, the inner ones hold the air.'),
    7: ('Side hatch', 'The door for climbing in on the launch pad, and for climbing out after the landing.'),
    8: ('Small thrusters', 'Turn the capsule in space. In the air they roll it to one side or the other, and so steer where it glides.'),
    9: ('Side protection', 'The sides stay in the shadow of the hot air, but they still need a layer that keeps the heat out.'),
    10: ('Heat shield', 'The blunt base meets the air first. In our flight it reaches about 1,250 °C. Its outer layer slowly chars away and carries heat with it.'),
    11: ('Service module', 'Carries what the crew needs in space but not on the way home. It is dropped before the capsule meets the air, and burns up.'),
    12: ('Fuel tanks', 'Hold 800 kg of fuel for the engine. The braking burn for the way home uses about a third of it.'),
    13: ('Oxygen and water', 'Tanks with oxygen for breathing and with drinking water. For the last hour the capsule has a small supply of its own.'),
    14: ('Solar panels', 'Turn sunlight into electricity. They are folded for the launch and open in orbit. On the way home batteries take over.'),
    15: ('Main engine', 'Small, only 8 kN, but in space that is enough. To come home it burns for 101 seconds against the way the capsule flies.'),
    16: ('Holding bolts', 'Hold the capsule and the service module together until it is time to part. In 2008 one of them failed on a Soyuz, and the crew had a rough ride home.'),
}
S = Sheets('capsule')
B0 = 5
SKIN = [(B0, 0), (B0 + .06, .8), (B0 + .22, 1.4), (B0 + .42, 1.8), (B0 + .6, 1.9), (B0 + .75, 1.88), (B0 + 2.9, .85), (B0 + 3.3, .8), (B0 + 3.3, 0)]
SHIELD, CONE = SKIN[:5], SKIN[4:7]
HOT = '#7A4A36'


def side(m):
    """Radius of the cone at metre m."""
    return 1.88 - (m - B0 - .75) * 1.03 / 2.15


def module(B, panels=True):
    o = B.bell(0, 1.1, .16, .62, B.g('bz')) + B.turned([(1.1, 1.8), (4.75, 1.8)], B.g('wh')) + B.turned([(1.9, 1.8), (2.4, 1.8)], B.g('nv'), w=1) + B.seams([3.2, 4.4], 1.8)
    if panels:  # folded against the side
        for s in (1, -1):
            o += B.flat([(1.5, s * 1.8), (4.5, s * 1.8), (4.5, s * 2.02), (1.5, s * 2.02)], '#27477E', w=1.1)
        o += B.flat([(1.5, .8), (4.5, .8), (4.5, -.8), (1.5, -.8)], '#2F5F8F') + path(' '.join(f'M{f(B.X(1.5 + i * .5))} {f(B.Y(.8))} V{f(B.Y(-.8))}' for i in range(1, 6)) + f' M{f(B.X(1.5))} {f(B.Y(.27))} H{f(B.X(4.5))} M{f(B.X(1.5))} {f(B.Y(-.27))} H{f(B.X(4.5))}', stroke='#A9C7E0', w=1)
    return o


def capsule(B):
    o = B.turned(SKIN[4:], B.g('wh')) + B.turned(SHIELD, HOT) + B.turned([(B0 + 2.9, .85), (B0 + 3.3, .8)], B.g('mt')) + B.turned([(B0 + 3.3, .55), (B0 + 3.42, .55)], '#59666F')
    o += B.seams([B0 + .78, B0 + 1.45, B0 + 2.2], lambda m: side(m))
    for y in (.95, -.05):  # windows, lying on the slope
        o += B.flat([(B0 + 1.62, y + .2), (B0 + 2.12, y + .14), (B0 + 2.12, y - .2), (B0 + 1.62, y - .24)], '#16242F', PAPER, 1.6)
    o += B.flat([(B0 + .95, -.45), (B0 + 2.1, -.45), (B0 + 2.1, -1.05), (B0 + .95, -1.45)], '#E3E1D8', '#59666F', 1.6) + circ(B.X(B0 + 1.35), B.Y(-.85), .08 * B.s, '#59666F', None)
    for y in (1.35, 1.1):
        o += circ(B.X(B0 + 1), B.Y(y), .075 * B.s, INK, PAPER, 1)
    return o


def outside():
    v, k = 'out', 92
    B = Body(k, 70, 226, 'co')
    X, Y = B.X, B.Y
    b = defs('co') + plan_grid('co') + module(B) + B.turned([(4.75, 1.5), (5.05, 1.5)], '#3A4650')
    for y in (1.35, 0, -1.35):
        b += rect(X(4.7), Y(y + .1), .5 * k, .2 * k, '#D9B25A', sw=1, rx=2)
    b += capsule(B) + person(930, 400, 1.75 * k)
    S.spot(v, 1, [X(8.25), 226 - 54, .2 * k, 108], (X(8.62), 130), (X(8.36), 196))
    S.spot(v, 2, [X(7.9), 226 - 78, .4 * k, 156], (X(8.1), 226))
    S.spot(v, 6, [X(6.6), 226 - 110, .55 * k, 140], (X(6.87), 196 + 34))
    S.spot(v, 7, [X(5.95), 226 + 40, 1.15 * k, 96], (X(6.75), 226 + 70))
    S.spot(v, 8, [X(5.88), 226 - 134, .26 * k, 44], (X(6.5), 60), (X(6), 226 - 112))
    S.spot(v, 9, [X(5.6), 226 - 174, 2.3 * k, 348], (X(6.2), 226))
    S.spot(v, 10, [X(5), 226 - 175, .6 * k, 350], (X(5.36), 226 + 90))
    S.spot(v, 11, [X(1.1), 226 - 166, 3.65 * k, 332], (X(3.8), 226 - 118))
    S.spot(v, 14, [X(1.5), 226 - 74, 3 * k, 148], (X(3), 226))
    S.spot(v, 15, [X(0), 226 - 58, 1.1 * k, 116], (X(.5), 226))
    S.spot(v, 16, [X(4.7), 226 - 134, .5 * k, 268], (X(4.9), 412), (X(4.95), 226 + 124))
    S.svg(v, 440, b)


def man(B, m, y):
    """A person on the back: the back towards the heat shield, seen from the side."""
    X, Y, k = B.X, B.Y, B.s
    p = lambda a, c: f'{f(X(m + a * .88))} {f(Y(y + c * .88))}'
    o = path(f'M{p(-.12, .62)} L{p(-.12, -.25)} L{p(.35, -.3)}', stroke='#3A4650', w=.13 * k, extra='stroke-linecap="round" stroke-linejoin="round"')  # seat
    o += path(f'M{p(.05, .32)} L{p(.05, -.18)} L{p(.5, -.2)} L{p(.45, -.6)}', stroke='#F08A3C', w=.2 * k, extra='stroke-linecap="round" stroke-linejoin="round"') + path(f'M{p(.1, .22)} L{p(.42, .1)}', stroke='#F08A3C', w=.1 * k, extra='stroke-linecap="round"')
    return o + circ(X(m + .05), Y(y + .49), .125 * k, '#F0D2B4', PAPER, 1.6)


def cut():
    v, k = 'cut', 96
    B = Body(k, 60, 222, 'cc')
    X, Y = B.X, B.Y
    b = defs('cc') + plan_grid('cc')
    # service module
    b += B.turned([(1.1, 1.8), (4.75, 1.8)], B.g('wh')) + B.turned([(1.2, 1.7), (4.65, 1.7)], '#152534', '#0B1722', 1) + B.motor(0, 1.75, .62, 0, True, 'bz', .35)
    for s in (1, -1):
        b += B.flat([(1.5, s * 1.8), (4.5, s * 1.8), (4.5, s * 2.02), (1.5, s * 2.02)], '#27477E', w=1.1)
        b += f'<ellipse cx="{f(X(2.45))}" cy="{f(Y(s * 1.02))}" rx="{f(.72 * k)}" ry="{f(.52 * k)}" fill="{B.g("fu")}" stroke="{INK}" stroke-width="1.6"/>' + path(f'M{f(X(1.9))} {f(Y(s * .7))} L{f(X(1.62))} {f(Y(s * .2))}', stroke=STEEL, w=4)
    b += circ(X(3.95), Y(1.05), .46 * k, B.g('lx')) + circ(X(3.95), Y(-1.05), .46 * k, '#4F9BD0') + rect(X(3.45), Y(.38), .95 * k, .76 * k, '#2D4152', rx=4) + path(f'M{f(X(3.6))} {f(Y(.18))} h{f(.65 * k)} M{f(X(3.6))} {f(Y(0))} h{f(.65 * k)} M{f(X(3.6))} {f(Y(-.18))} h{f(.65 * k)}', stroke='#7FD08A', w=3)
    for y in (1.35, 0, -1.35):
        b += rect(X(4.65), Y(y + .08), .75 * k, .16 * k, '#D9B25A', sw=1, rx=2)
    # capsule: outer shell, gap, cabin
    b += B.turned(SKIN[4:], B.g('wh')) + B.turned([(5.7, 1.76), (7.86, .74), (8.28, .7)], '#2A3640', None)
    b += B.turned([(5.85, 1.2), (5.95, 1.5), (6.15, 1.5), (7.62, .74), (7.62, .45), (8.3, .45)], '#E9EEF0', INK, 2) + B.turned([(5.93, 1.14), (6, 1.42), (6.13, 1.42), (7.56, .68), (7.56, .39), (8.3, .39)], '#33506A', None)
    b += B.turned(SHIELD, HOT) + B.turned([(5.3, 0), (5.36, .8), (5.48, 1.3), (5.6, 1.62)], '#C3A58F', w=1)
    for s in (1, -1):
        b += B.flat([(7.68, s * .5), (7.86, s * .72), (8.26, s * .69), (8.26, s * .5)], '#F08A3C', w=1.2) + path(f'M{f(X(7.86))} {f(Y(s * .6))} H{f(X(8.2))}', stroke=PAPER, w=2.2)
    b += B.turned([(8.3, .55), (8.42, .55)], '#59666F') + rect(X(8.3), Y(.36), .06 * k, .72 * k, '#C9CFD2', sw=1)
    b += man(B, 6.2, .7) + man(B, 6.2, -.52)
    b += B.flat([(7.08, .5), (7.2, .5), (7.2, -.5), (7.08, -.5)], '#16242F', PAPER, 1.4) + path(f'M{f(X(7.07))} {f(Y(.4))} V{f(Y(.08))} M{f(X(7.07))} {f(Y(-.08))} V{f(Y(-.4))}', stroke='#7FD0F0', w=3)
    b += path(f'M{f(X(6.72))} {f(Y(1.38))} L{f(X(7.1))} {f(Y(1.19))}', stroke='#8FC4FF', w=7)
    for a in (5.95, 6.15):
        b += circ(X(a), Y(side(a) - .02), 6, INK, PAPER, 1.2)
    for i, (c, n) in enumerate(((FUEL, 'Fuel'), (LOX, 'Oxygen'), ('#4F9BD0', 'Water'))):
        b += rect(890, 330 + i * 28, 15, 15, c, PAPER, 1, 3) + text(913, 343 + i * 28, n, 15, PAPER)
    S.spot(v, 1, [X(8.27), 222 - 54, .2 * k, 108], (X(8.75), 222), (X(8.37), 222))
    S.spot(v, 2, [X(7.66), 222 - 72, .64 * k, 144], (X(8.5), 110), (X(8.06), 222 - 58))
    S.spot(v, 3, [X(5.85), 222 - 145, 1.77 * k, 290], (X(6.72), 222 + 84))
    S.spot(v, 4, [X(6), 222 - 118, .8 * k, 250], (X(6.2), 222 + 66))
    S.spot(v, 5, [X(7.05), 222 - 50, .18 * k, 100], (X(7.75), 222), (X(7.15), 222))
    S.spot(v, 6, [X(6.68), 222 - 138, .46 * k, 30], (X(7.3), 64), (X(6.92), 222 - 124))
    S.spot(v, 8, [X(5.85), 222 - 182, .42 * k, 34], (X(6.5), 28), (X(6.15), 222 - 161))
    S.spot(v, 9, [X(5.6), 222 + 78, 2.3 * k, 102], (X(7), 396), (X(6.7), 222 + 134))
    S.spot(v, 10, [X(5), 222 - 183, .62 * k, 366], (X(5.17), 222 + 60))
    S.spot(v, 11, [X(1.1), 222 - 173, 3.65 * k, 346], (X(3.2), 222 + 146))
    S.spot(v, 12, [X(1.7), 222 - 150, 1.5 * k, 300], (X(2.5), 222 - 98))
    S.spot(v, 13, [X(3.45), 222 - 146, 1 * k, 292], (X(3.95), 222 - 101))
    S.spot(v, 14, [X(1.5), 222 - 194, 3 * k, 22], (X(1.9), 60), (X(2.1), 222 - 183))
    S.spot(v, 15, [X(0), 222 - 60, 1.75 * k, 120], (X(.45), 222))
    S.spot(v, 16, [X(4.62), 222 - 138, .8 * k, 276], (X(4.84), 412), (X(4.88), 222 + 130))
    S.svg(v, 440, b)


def apart():
    v, k, y = 'apart', 25, 220
    b = defs('ca') + space('ca').replace('M-20 334 Q500 246 1020 334 V360 H-20 Z', 'M-20 440 Q500 372 1020 440 V460 H-20 Z').replace('height="340"', 'height="440"')
    M, C = Body(k, 130, y, 'ca'), Body(k * 2.1, 270, y, 'ca')
    b += module(M, False)
    for s in (1, -1):
        b += M.flat([(2.9, s * 1.8), (3.1, s * 1.8), (3.1, s * 2.1), (2.9, s * 2.1)], STEEL, w=1)
        for i in range(3):
            lo, hi = 2.1 + i * 2, 3.98 + i * 2
            b += M.flat([(2, s * lo), (4, s * lo), (4, s * hi), (2, s * hi)], '#2F5F8F', w=1.1) + path(f'M{f(M.X(2.67))} {f(M.Y(s * lo))} V{f(M.Y(s * hi))} M{f(M.X(3.33))} {f(M.Y(s * lo))} V{f(M.Y(s * hi))} M{f(M.X(2))} {f(M.Y(s * (lo + hi) / 2))} H{f(M.X(4))}', stroke='#A9C7E0', w=.9)
    b += capsule(C)
    x, n = 800, 38  # the three large parachutes, already open
    for a, c in ((-1.02, 30), (1.02, 30), (0, 0)):
        X0, Y0 = x + a * 62, 110 + c
        b += path(' '.join(f'M{f(X0 + j * 60)} {f(Y0)} L{x} 300' for j in (-1, -.42, .42, 1)), stroke='#C9D2DA', w=1) + path(f'M{f(X0 - 60)} {f(Y0)} A60 48 0 0 1 {f(X0 + 60)} {f(Y0)} Z', PAPER) + path(f'M{f(X0 - 25)} {f(Y0)} Q{f(X0 - 27)} {f(Y0 - 34)} {f(X0)} {f(Y0 - 48)} Q{f(X0 + 27)} {f(Y0 - 34)} {f(X0 + 25)} {f(Y0)} Z', '#F08A3C', w=1)
    b += text(275, 330, 'Service module: burns up', 15, PAPER) + text(620, 372, 'Capsule: comes home', 15, PAPER, 'middle') + text(800, 330, 'Parachutes', 15, PAPER, 'middle')
    q = k * 2.1
    S.spot(v, 15, [M.X(0), y - 16, 1.1 * k, 32], (M.X(-1.6), y), (M.X(.4), y))
    S.spot(v, 11, [M.X(1.1), y - 45, 3.65 * k, 90], (M.X(3), y))
    S.spot(v, 14, [M.X(2), y - 200, 2 * k, 147], (M.X(3), y - 126))
    S.spot(v, 10, [C.X(5), y - 100, .6 * q, 200], (C.X(4.6), y + 122), (C.X(5.3), y + 76))
    S.spot(v, 9, [C.X(5.6), y - 99, 2.3 * q, 198], (C.X(6.3), y - 20))
    S.spot(v, 8, [C.X(5.88), y - 76, .3 * q, 26], (C.X(6.3), y - 118), (C.X(6), y - 66))
    S.spot(v, 6, [C.X(6.6), y - 63, .55 * q, 80], (C.X(7.3), y - 104), (C.X(6.9), y - 52))
    S.spot(v, 7, [C.X(5.95), y + 22, 1.15 * q, 56], (C.X(7.1), y + 112), (C.X(6.6), y + 50))
    S.spot(v, 1, [C.X(8.25), y - 30, .2 * q, 60], (C.X(8.9), y), (C.X(8.38), y))
    S.spot(v, 2, [x - 125, 60, 250, 90], (x, 88))
    S.svg(v, 440, b)


for draw in (outside, cut, apart):
    draw()
S.publish(T, group='craft', label='Crew capsule', title='Crew capsule', kicker='Our own design',
          intro='A small spacecraft for four people. It carries them to orbit and brings them home through the hot air. This is the capsule you fly in the exercise “Come home”. Its shape and size are typical of capsules that fly today.',
          facts=[('Width', '3.8 m'), ('Height of the capsule', '3.3 m'), ('Weight of the capsule', '5.6 t'), ('Service module with fuel', '2.4 t'), ('Crew', '4 people'), ('Fastest way through the air', '7.5 km/s'), ('Hardest braking on the way home', '2.6 times the weight'), ('Landing', 'in the sea, at 29 km/h')])
