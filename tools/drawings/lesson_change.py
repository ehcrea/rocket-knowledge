"""The lesson "Changing orbit" (id change). The orbits are drawn larger than they are, so that the difference can be seen."""
from orbitkit import *

mo = Motion('ch')
FIRE = '#F08A3C'


def sky(n, w, h):
    return bg(f'c{n}{h}', NIGHT, NIGHT2, w, h) + stars(60, w, h, 70 + n)


def loop(r1, r2):
    """Half the long side and lopsidedness of the path from height r1 to r2 (both from the middle)."""
    return (r1 + r2) / 2, abs(r2 - r1) / (r1 + r2)


def puff(x, y, deg):
    """The craft with its flame: pushes towards deg (clockwise from up)."""
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(deg)})">{path("M-6 14 Q-12 34 0 48 Q12 34 6 14 Z", FIRE, None, extra=chr(99) + "lass=" + chr(34) + "pl" + chr(34))}{path("M-3 14 Q-5 26 0 32 Q5 26 3 14 Z", "#FFE9B0", None)}{capsule(1)}</g>'


R0, R1 = 118, 190  # the round orbit and the high side


def step1(cx=330, cy=196, w=1000, h=440, p='c1w', r=92):
    """A push at the top of the picture: the bottom rises."""
    a, e = loop(R0, R1)
    return (sky(1, w, h) + earth(cx, cy, r, p, .02) + ring(cx, cy, R0, c=STEEL, w=2.5, extra=DASH) + ring(cx, cy, a, e, 0, UP, 3.5)
            + mo.mover(dot(UP, 7), cx, cy, a, e, 0, 8, .3) + puff(cx, cy - R0, 90) + arrow(cx, cy + R0 + 8, cy + R1 - 7, UP, 10))


def wide1():
    return step1() + lab(400, 46, 'Push here', FIRE, 'start', 22) + lab(600, 180, 'The other side rises', UP, 'start', 22) + lab(600, 216, f'{km(400)} → {km(round(O["high"], -1))}', UP, 'start', 26) + lab(600, 280, 'for 100 m/s', PAPER, 'start', 20) + lab(600, 380, 'Before', STEEL, 'start', 18) + path('M540 374 H586', stroke=STEEL, w=2.5, extra=DASH)


def tall1():
    return step1(250, 210, 500, 560, 'c1t') + lab(320, 58, 'Push here', FIRE, 'start') + lab(250, 450, 'The other side rises', UP, size=21) + lab(250, 484, f'{km(400)} → {km(round(O["high"], -1))}', UP, size=23) + lab(250, 518, 'for 100 m/s', PAPER, size=18)


def step2(cx=330, cy=216, w=1000, h=440, p='c2w', r=92):
    a, e = loop(R0, R1)
    return (sky(2, w, h) + earth(cx, cy, r, p, .02) + ring(cx, cy, R0, c=STEEL, w=2.5, extra=DASH) + arc(cx, cy, a, e, 0, 0, .5, UP, 3) + ring(cx, cy, R1, c='#FFC56B', w=3.5)
            + mo.mover(dot('#FFC56B', 7), cx, cy, R1, dur=9, rest=.85) + circ(cx, cy - R0, 6, FIRE) + lab(cx + 2, cy - R0 - 14, '1', PAPER, size=22) + puff(cx, cy + R1, 270) + lab(cx - 24, cy + R1 - 20, '2', PAPER, size=22))


def wide2():
    return step2() + lab(590, 130, '1: the far side rises', UP, 'start', 22) + lab(590, 176, '2: the near side follows', '#FFC56B', 'start', 22) + lab(590, 270, 'Two pushes, half a turn apart', PAPER, 'start', 20) + lab(590, 302, 'and the orbit is round again', PAPER, 'start', 20)


def tall2():
    return step2(250, 210, 500, 560, 'c2t') + lab(250, 456, '1: the far side rises', UP) + lab(250, 486, '2: the near side follows', '#FFC56B') + lab(250, 526, 'Two pushes, half a turn apart', PAPER, size=18)


def step3(cx=300, cy=220, w=1000, h=440, p='c3w', r=92):
    b = sky(3, w, h) + earth(cx, cy, r, p, .02)
    for R, c, dur in ((R0, DOWN, 6), (R1, '#FFC56B', 6 * (R1 / R0) ** 1.5)):
        b += ring(cx, cy, R, c=c, w=3) + mo.mover(sat(.9, c), cx, cy, R, dur=dur, rest=.12)
    return b


def wide3():
    b = step3()
    for y, c, h, v in ((110, '#FFC56B', O['high'], O['vhigh']), (250, DOWN, 400, O['v4'])):
        b += lab(570, y, km(round(h, -1)), c, 'start', 21) + bar(570, y + 16, (v - 7000) / 2.2, 34, c) + lab(570 + (v - 7000) / 2.2 + 14, y + 41, f'{v / 1e3:.2f} km/s', PAPER, 'start', 22)
    return b + lab(570, 366, 'Two pushes forwards,', PAPER, 'start', 20) + lab(570, 394, 'and it is slower than before', PAPER, 'start', 20)


def tall3():
    return step3(250, 208, 500, 560, 'c3t') + lab(250, 440, f'{km(round(O["high"], -1))}: {O["vhigh"] / 1e3:.2f} km/s', '#FFC56B', size=22) + lab(250, 474, f'{km(400)}: {O["v4"] / 1e3:.2f} km/s', DOWN, size=22) + lab(250, 508, 'Two pushes forwards,', PAPER, size=18) + lab(250, 534, 'and it is slower than before', PAPER, size=18)


def step4(cx=300, cy=222, w=1000, h=440, p='c4w', r=100):
    """Catching up: the capsule brakes at the top, takes the inner, shorter way and meets the station after one turn."""
    R, k = 180, .5 ** (1 / 1.5)
    a = R * (1 - .055)  # its turn takes 8% less time
    T = (1 - .055) ** 1.5
    e = R / a - 1
    b = sky(4, w, h) + earth(cx, cy, r, p, .02) + ring(cx, cy, R, c=PAPER, w=2.5) + ring(cx, cy, a, e, 180, UP, 3, DASH)
    # the station is ahead by the time that the capsule wins in one turn
    return b + mo.mover(station(.62), cx, cy, R, dur=8, rest=1 - T, M0=1 - T, M1=1, n=36, how='linear infinite') + mo.mover(capsule(1), cx, cy, a, e, 180, 8, .5, M0=.5, M1=1.5)


def wide4():
    return step4() + lab(570, 110, 'Capsule: brakes, sinks lower,', UP, 'start', 21) + lab(570, 138, 'and takes a shorter way', UP, 'start', 21) + lab(570, 220, 'Station: the longer way', PAPER, 'start', 21) + lab(570, 310, 'After one turn they meet', '#FFC56B', 'start', 22)


def tall4():
    return step4(250, 212, 500, 560, 'c4t') + lab(250, 440, 'Capsule: brakes, sinks lower,', UP) + lab(250, 466, 'and takes a shorter way', UP) + lab(250, 500, 'Station: the longer way', PAPER) + lab(250, 534, 'After one turn they meet', '#FFC56B', size=20)


def step5(cx=280, cy=220, w=1000, h=440, p='c5w', r=112):
    """Two orbits at an angle, seen from the side: ellipses round the same middle."""
    b, R = sky(5, w, h), 186
    half = lambda deg, c, s: f'<g transform="rotate({deg} {cx} {cy})">' + path(f'M{cx - R} {cy} A{R} {f(R * .22)} 0 0 {s} {cx + R} {cy}', stroke=c, w=3.5, extra='' if s == 0 else 'opacity=".45"') + '</g>'
    b += half(0, STEEL, 1) + half(-28, '#FF9A8A', 1) + earth(cx, cy, r, p, .02) + half(0, STEEL, 0) + half(-28, '#FF9A8A', 0)
    q = math.radians(-28)
    return b + path(f'M{f(cx + R + 14)} {cy} A{R + 14} {R + 14} 0 0 0 {f(cx + (R + 14) * math.cos(q))} {f(cy + (R + 14) * math.sin(q))}', stroke=PAPER, w=2.5)


def wide5():
    b = step5()
    for i, (n, v) in enumerate((('Turn by 1°', 2 * O['v4'] * math.sin(math.radians(.5))), ('Turn by 28°', 2 * O['v4'] * math.sin(math.radians(14))), ('Turn by 60°', O['v4']))):
        y = 90 + i * 92
        b += lab(560, y, n, PAPER, 'start', 20) + bar(560, y + 12, max(5, v / 24), 30, '#FF9A8A') + lab(560 + max(5, v / 24) + 12, y + 35, f'{v / 1e3:.1f} km/s', PAPER, 'start', 21)
    return b + lab(560, 384, 'So: start in the right direction', '#FFC56B', 'start', 20)


def tall5():
    b = step5(250, 190, 500, 560, 'c5t', 104)
    for i, (n, v) in enumerate((('Turn by 1°', 2 * O['v4'] * math.sin(math.radians(.5))), ('Turn by 28°', 2 * O['v4'] * math.sin(math.radians(14))), ('Turn by 60°', O['v4']))):
        y = 400 + i * 42
        b += lab(170, y + 18, n, PAPER, 'end', 18) + bar(184, y, max(5, v / 40), 26, '#FF9A8A') + lab(184 + max(5, v / 40) + 10, y + 20, f'{v / 1e3:.1f} km/s', PAPER, 'start', 18)
    return b + lab(250, 540, 'So: start in the right direction', '#FFC56B', size=18)


def step6(cx=330, cy=226, w=1000, h=440, p='c6w', r=140):
    """The way home: a push back at the top, and the bottom dips into the air."""
    R, low, air = 188, 146, 152
    a, e = loop(R, low)
    b = sky(6, w, h) + circ(cx, cy, air, '#9CD2FF', None, extra='opacity=".35"') + earth(cx, cy, r, p, 0) + ring(cx, cy, R, c=STEEL, w=2.5, extra=DASH)
    b += arc(cx, cy, a, e, 180, .5, .95, '#FF9A8A', 3.5) + puff(cx, cy - R, 270)
    n = 4
    x, y = spot(cx, cy, a, e, 180, .95)
    glow = f'<g transform="translate({f(x)} {f(y)})">' + circ(0, 0, 17, FIRE, None, extra='class="pl" opacity=".7"') + circ(0, 0, 8, PAPER, INK) + '</g>'
    return b + mo.mover(dot('#FF9A8A', 7), cx, cy, a, e, 180, 6, .8, M0=.5, M1=.95, n=20) + glow


def wide6():
    return step6() + lab(410, 40, 'Push back: 100 m/s', FIRE, 'start', 22) + lab(620, 210, f'{km(400)} → {km(round(O["low"], -1))}', '#FF9A8A', 'start', 26) + lab(620, 270, 'The air does the rest', '#BFE2FA', 'start', 22)


def tall6():
    return step6(250, 236, 500, 560, 'c6t') + lab(270, 25, 'Push back: 100 m/s', FIRE, 'start', 18) + lab(250, 484, f'{km(400)} → {km(round(O["low"], -1))}', '#FF9A8A', size=24) + lab(250, 520, 'The air does the rest', '#BFE2FA', size=20)


if __name__ == '__main__':
    W, T = [x() for x in (wide1, wide2, wide3, wide4, wide5, wide6)], [x() for x in (tall1, tall2, tall3, tall4, tall5, tall6)]
    publish_lesson('change', [lambda x=x: x for x in W], [lambda x=x: x for x in T], ''.join(mo.css))
