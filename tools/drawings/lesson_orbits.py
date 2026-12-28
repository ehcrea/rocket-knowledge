"""The lesson "Which orbit for what?" (id orbits)."""
from orbitkit import *

mo = Motion('ob')


def sky(n, w, h, seed):
    return bg(f'o{n}{h}', NIGHT, NIGHT2, w, h) + stars(60, w, h, seed)


def step1(w=1000, h=440, cx=500, r=900, top=150, p='o1w'):
    """The station to scale above a large Earth."""
    cy, up = top + r, r * 400 / RE
    b = sky(1, w, h, 61) + earth(cx, cy, r, p, 100 / RE) + ring(cx, cy, r + up, c=LOWC, w=3)
    span = math.degrees(math.asin(min(1, (w / 2 + 60) / r))) / 360
    return b + mo.mover(station(.9), cx, cy, r + up, dur=9, rest=.004, M0=-span, M1=span, n=16) + path(f'M{f(cx + 90)} {f(cy - math.sqrt(r * r - 8100))} V{f(cy - math.sqrt((r + up) ** 2 - 8100))}', stroke=PAPER, w=2.5)


def wide1():
    return step1() + lab(606, 136, km(400), PAPER, 'start', 24) + lab(500, 300, 'Once around: 92 minutes', PAPER, size=22) + lab(500, 334, 'Space station, many satellites', '#DDEBF7', size=18)


def tall1():
    return step1(500, 560, 250, 900, 230, 'o1t') + lab(356, 210, km(400), PAPER, 'start', 22) + lab(250, 400, 'Once around: 92 minutes', PAPER, size=20) + lab(250, 434, 'Space station, many satellites', '#EAF4FC', size=17)


def step2(w=1000, h=440, cx=320, cy=226, r=150, p='o2w'):
    """Over the poles. The orbit is seen from the side at an angle: half in front, half behind."""
    R = r * (RE + 700) / RE
    b = sky(2, w, h, 62)
    half = lambda s: path(f'M{f(cx)} {f(cy - R)} A{f(R * .34)} {f(R)} 0 0 {s} {f(cx)} {f(cy + R)}', stroke=LOWC, w=3.5, extra='' if s else DASH)
    b += half(0) + earth(cx, cy, r, p, 100 / RE)
    b += path(f'M{f(cx - r)} {f(cy)} A{f(r)} {f(r * .22)} 0 0 0 {f(cx + r)} {f(cy)}', stroke='#DDEBF7', w=2, extra='opacity=".6"')
    b += path(f'M{f(cx - 50)} {f(cy + r * .22 + 20)} Q{f(cx)} {f(cy + r * .22 + 28)} {f(cx + 50)} {f(cy + r * .22 + 18)} m-13 -7 l13 7 l-11 10', stroke=PAPER, w=3)
    b += half(1) + path(f'M{f(cx)} {f(cy - r)} V{f(cy - r - 22)} M{f(cx)} {f(cy + r)} V{f(cy + r + 22)}', stroke=PAPER, w=3)
    n, k = 24, f'o2{p[-1]}'
    at = lambda t: (cx + R * .34 * math.sin(t), cy - R * math.cos(t))
    mo.rule(f'@@keyframes {k}{{' + ''.join(f'{f(100 * i / n)}%{{transform:translate({f(x)}px,{f(y)}px);opacity:{1 if i <= n / 2 else .25}}}' for i in range(n + 1) for x, y in [at(2 * math.pi * i / n)]) + f'}}~ .{k}{{animation:{k} 9s linear infinite}}')
    x, y = at(.9)
    return b + f'<g class="{k}" style="transform:translate({f(x)}px,{f(y)}px)">{sat(1)}</g>'


def wide2():
    return step2() + lab(560, 120, km(700), LOWC, 'start', 28) + lab(560, 156, 'Once around: 99 minutes', PAPER, 'start', 21) + lab(560, 236, 'The Earth turns below it,', PAPER, 'start', 21) + lab(560, 264, 'so it sees every place', PAPER, 'start', 21) + lab(560, 330, 'Photos, weather, ice, forests', '#CFE2F2', 'start', 18)


def tall2():
    return step2(500, 560, 250, 210, 140, 'o2t') + lab(250, 424, km(700), LOWC, size=26) + lab(250, 456, 'Once around: 99 minutes', PAPER) + lab(250, 498, 'The Earth turns below it,', PAPER, size=18) + lab(250, 524, 'so it sees every place', PAPER, size=18)


def step3(w=1000, h=440, cx=290, cy=220, u=46, p='o3w'):
    """Navigation, to scale: four satellites are in view of one place."""
    a = u * (RE + 20200) / RE
    b = sky(3, w, h, 63) + ring(cx, cy, a, c=MIDC, w=3)
    gx, gy = cx, cy - u
    for i, M in enumerate((-.13, -.045, .05, .14)):
        x, y = spot(cx, cy, a, 0, 0, M)
        b += path(f'M{f(gx)} {f(gy)} L{f(x)} {f(y)}', stroke='#FFE08A', w=2, extra='class="pl" stroke-dasharray="5 6"') + f'<g transform="translate({f(x)} {f(y)})">{sat(.9)}</g>'
    for M in (.3, .42, .58, .7):
        x, y = spot(cx, cy, a, 0, 0, M)
        b += f'<g transform="translate({f(x)} {f(y)})" opacity=".55">{sat(.8)}</g>'
    return b + earth(cx, cy, u, p) + circ(gx, gy, 6, ORANGE)


def wide3():
    return step3() + lab(570, 130, km(20200), MIDC, 'start', 28) + lab(570, 166, 'Once around: 12 hours', PAPER, 'start', 21) + lab(570, 246, 'Your phone listens to at least four', PAPER, 'start', 20) + lab(570, 330, 'Finding the way', '#CFE2F2', 'start', 18)


def tall3():
    return step3(500, 560, 250, 226, 46, 'o3t') + lab(250, 470, km(20200), MIDC, size=26) + lab(250, 502, 'Once around: 12 hours', PAPER) + lab(250, 532, 'Your phone listens to at least four', PAPER, size=17)


def step4(w=1000, h=440, cx=260, cy=220, u=30, p='o4w'):
    """Standing still above one place, seen from above the pole and to scale: Earth and satellite turn together."""
    a = u * (RE + 35786) / RE
    b = sky(4, w, h, 64) + ring(cx, cy, a, c=GEOC, w=3)
    b += f'<g transform="translate({cx} {cy})"><g class="day" style="transform:rotate(-50deg)">' + earth(0, 0, u, p) + path(f'M0 {f(-u)} V{f(-a)}', stroke='#FFE08A', w=2, extra='stroke-dasharray="5 6"') + circ(0, -u, 5, ORANGE) + f'<g transform="translate(0 {f(-a)})">{sat(1.1)}</g></g></g>'
    if h == 440:
        mo.rule('@@keyframes oday{0%{transform:rotate(-50deg)}100%{transform:rotate(-410deg)}}~ .day{animation:oday 14s linear infinite}')
    return b


def wide4():
    return step4() + lab(560, 130, km(35786), GEOC, 'start', 28) + lab(560, 166, 'Once around: one day', PAPER, 'start', 21) + lab(560, 240, 'It turns exactly with the Earth', PAPER, 'start', 20) + lab(560, 330, 'Television, weather', '#CFE2F2', 'start', 18)


def tall4():
    return step4(500, 560, 250, 226, 30, 'o4t') + lab(250, 470, km(35786), GEOC, size=26) + lab(250, 502, 'Once around: one day', PAPER) + lab(250, 532, 'It turns exactly with the Earth', PAPER, size=17)


def step5(w=1000, h=440, cx=250, cy=354, u=38, p='o5w'):
    """The long loop over the north, to scale: 26,600 km from the middle on average, lopsidedness 0.72."""
    a, e = u * 26600 / RE, .72
    b = sky(5, w, h, 65) + ring(cx, cy, a, e, 180, EGG, 3)
    for i in range(12):  # one dot for each hour
        x, y = spot(cx, cy, a, e, 180, (i + .5) / 12)
        b += circ(x, y, 4.5, '#FFE08A' if 2 <= i <= 9 else STEEL, INK, 1)
    return b + earth(cx, cy, u, p) + mo.mover(sat(1), cx, cy, a, e, 180, 12, .42)


def wide5():
    return step5() + lab(470, 110, '39,000 km', EGG, 'start', 28) + lab(470, 146, 'Once around: 12 hours', PAPER, 'start', 21) + circ(480, 214, 6, '#FFE08A', INK, 1) + lab(500, 220, 'Eight hours, slowly, above the north', PAPER, 'start', 20) + circ(480, 252, 6, STEEL, INK, 1) + lab(500, 258, 'Four hours, fast, for the rest', PAPER, 'start', 20) + lab(470, 330, 'Radio for the far north', '#CFE2F2', 'start', 18)


def tall5():
    return step5(500, 560, 250, 352, 38, 'o5t') + lab(22, 44, '39,000 km', EGG, 'start', 24) + circ(34, 446, 6, '#FFE08A', INK, 1) + lab(52, 452, 'Eight hours, slowly, above the north', PAPER, 'start', 17) + circ(34, 480, 6, STEEL, INK, 1) + lab(52, 486, 'Four hours, fast, for the rest', PAPER, 'start', 17) + lab(34, 526, 'Once around: 12 hours', PAPER, 'start', 17)


ROWS = (('People, photos of the Earth', 400, 'Low', LOWC), ('Finding the way', 20200, 'Middle', MIDC), ('Television, weather', 35786, 'Stationary', GEOC))


def step6(w=1000, h=440, x0=90, u=20.2, y=300, p='o6w'):
    """All to one scale along one line."""
    b = sky(6, w, h, 66) + earth(x0, y, u * 1, p) if False else sky(6, w, h, 66)
    r = u
    b += earth(x0, y, r, p)
    for i, (use, hh, n, c) in enumerate(ROWS):
        R = r * (RE + hh) / RE
        b += path(f'M{f(x0)} {f(y - R)} A{f(R)} {f(R)} 0 0 1 {f(x0)} {f(y + R)}', stroke=c, w=3) + circ(x0 + R, y, 6, c)
    return b


def wide6():
    x0, y, u = 70, 220, 31
    b = step6(x0=x0, y=y, u=u)
    for i, (use, hh, n, c) in enumerate(ROWS):
        yy = 96 + i * 104
        b += rect(420, yy - 24, 8, 62, c, None) + lab(446, yy, n, c, 'start', 23) + lab(446, yy + 30, use, PAPER, 'start', 19) + lab(960, yy, km(hh), c, 'end', 23)
    return b + lab(446, 406, 'Drawn to one scale', STEEL, 'start', 17)


def tall6():
    x0, y, u = 40, 250, 31
    b = step6(500, 560, x0, u, y, 'o6t')
    for i, (use, hh, n, c) in enumerate(ROWS):
        yy = 90 + i * 130
        b += lab(478, yy, n, c, 'end', 21) + lab(478, yy + 26, km(hh), c, 'end', 18)
    return b + ''.join(lab(24, 494 + i * 22, x[0], x[3], 'start', 16) for i, x in enumerate(ROWS))


if __name__ == '__main__':
    W, T = [x() for x in (wide1, wide2, wide3, wide4, wide5, wide6)], [x() for x in (tall1, tall2, tall3, tall4, tall5, tall6)]
    publish_lesson('orbits', [lambda x=x: x for x in W], [lambda x=x: x for x in T], ''.join(mo.css))
