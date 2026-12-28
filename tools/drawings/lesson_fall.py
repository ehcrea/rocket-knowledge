"""The lesson "Falling around the Earth" (id fall)."""
from orbitkit import *

mo = Motion('fa')


def throw(x0, x1, y0, y1, reach, k, r=13):
    """Three balls that leave a wall at the same moment: all land after one second. reach: metres; k: units per metre."""
    o = ''
    for i, (m, c) in enumerate(reach):
        pts = [(x0 + m * k * t, y0 + (y1 - r - y0) * t * t) for t in [j / 12 for j in range(13)]]
        o += path('M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in pts), stroke=c, w=2.5, extra='stroke-dasharray="3 8" stroke-linecap="round"')
        n = f'fb{i}{"w" if x1 > 500 else "t"}'
        mo.rule(f'@@keyframes {n}{{' + ''.join(f'{f(j * 5)}%{{transform:translate({f(x)}px,{f(y)}px)}}' for j, (x, y) in enumerate(pts)) + f'}}~ .{n}{{animation:{n} 3s linear infinite}}')
        o += f'<g class="{n}" style="transform:translate({f(pts[-1][0])}px,{f(pts[-1][1])}px)">{circ(0, 0, r, c)}</g>' + lab(pts[-1][0], y1 + 34, f'{m} m/s', PAPER)
    return o


def wall(x, y0, y1):
    return rect(0, y0, x, y1 - y0, '#7C5A48') + ''.join(path(f'M0 {f(y)} H{f(x)}', stroke='#5B4033', w=1.5) for y in range(int(y0) + 22, int(y1), 22))


def step1(w=1000, h=440, x=150, y0=110, y1=350, k=38, reach=(5, 10, 20)):
    b = bg('f1' + str(h), '#7FB0D0', '#DCEAEE', w, h) + rect(0, y1, w, h - y1, '#5E7F55', None) + wall(x, y0 + 14, y1)
    b += person(x - 32, y0 + 14, 74)
    b += path(f'M{x + 14} {y0} V{y1}', stroke=INK, w=2, extra=DASH) + lab(x - 14, (y0 + y1) / 2 + 16, '5 m', PAPER, 'end', 22)
    return b + throw(x, w, y0, y1, tuple(zip(reach, (ORANGE, '#F3F0E8', '#FFE08A'))), k) + lab((x + w) / 2 + 20, 46 if w > 600 else 40, 'All three land after 1 second', INK, size=22 if w > 600 else 20)


def tall1():
    return step1(500, 560, 96, 160, 450, 26, (4, 8, 14))


def step2(w=1000, h=440, x0=110, x1=880, y=170, drop=120, s=19):
    b = bg('f2' + str(h), NIGHT, NIGHT2, w, h) + stars(50, w, h, 12)
    n = x1 - x0
    curve = lambda x: y + drop * ((x - x0) / n) ** 2
    pts = [(x, curve(x)) for x in range(0, w + 1, 20)]
    b += path('M' + ' L'.join(f'{f(a)} {f(c)}' for a, c in pts) + f' V{h} H0 Z', '#3F7FB5', None) + path('M' + ' L'.join(f'{f(a)} {f(c)}' for a, c in pts), stroke='#9CD2FF', w=4)
    b += path(f'M{x0} {y} H{x1}', stroke=PAPER, w=2.5, extra=DASH) + arrow(x1, y, y + drop, '#FFC56B', 10) + lab(x1 - 18, y + drop / 2 + 8, '5 m', '#FFC56B', 'end', 26)
    b += path(f'M{x0} {y - 40} V{y - 60} M{x1} {y - 40} V{y - 60} M{x0} {y - 50} H{x1}', stroke=PAPER, w=2) + lab((x0 + x1) / 2, y - 64, '8 km', PAPER, size=26)
    return b + lab(x0 + 14, y + drop + 76, 'The ground curves away', PAPER, 'start', s) + lab(x0 + 14, y + drop + 104, 'Heights are drawn far too large', '#CFE2F2', 'start', s - 4)


def tall2():
    return step2(500, 560, 50, 440, 220, 130, 18)


def gun(cx, cy, r, top, s=1):
    """Newton's mountain, far too high, with a cannon that fires to the right."""
    return path(f'M{f(cx - 46 * s)} {f(cy - r + 9 * s)} L{f(cx - 12 * s)} {f(cy - top + 12)} H{f(cx + 10 * s)} L{f(cx + 40 * s)} {f(cy - r + 7 * s)} Z', '#8B8578') + rect(cx - 16, cy - top - 5, 24, 10, DARK, INK, 1.2, 3) + circ(cx - 8, cy - top + 7, 6, '#5B4033')


def shot(cx, cy, r, top, part):
    """A path that starts level at height top with part of the speed for a round orbit: until it meets the ground."""
    a = top / (2 - part ** 2)
    e = 1 - part ** 2
    d = next((i / 400 for i in range(1, 200) if math.dist(spot(cx, cy, a, e, 180, .5 + i / 400), (cx, cy)) <= r), .5)
    return a, e, d


def newton(cx, cy, r, top, p, w, h, s=19):
    b = bg('f3' + str(h), NIGHT, NIGHT2, w, h) + stars(60, w, h, 23) + earth(cx, cy, r, p, .02)
    for q, c in ((.5, '#FF9A6B'), (.72, '#FFC56B'), (.86, '#FFE08A')):
        a, e, d = shot(cx, cy, r, top, q)
        b += arc(cx, cy, a, e, 180, .5, .5 + d, c, 3) + circ(*spot(cx, cy, a, e, 180, .5 + d), 5, c)
    return b + ring(cx, cy, top, c=UP, w=3.5) + mo.mover(dot(UP), cx, cy, top, dur=7, rest=.2) + gun(cx, cy, r, top)


def step3():
    b = newton(400, 236, 150, 190, 'f3w', 1000, 440)
    return b + tick(575, 164, 660, 120, UP) + lab(670, 116, 'Fast enough: it never lands', UP, 'start', 20) + lab(670, 150, f'{O["v2"] / 1e3:.1f} km/s', UP, 'start', 30) + lab(670, 330, 'Too slow: it falls back', '#FFC56B', 'start', 20)


def tall3():
    b = newton(250, 262, 140, 182, 'f3t', 500, 560)
    return b + lab(250, 482, 'Fast enough: it never lands', UP) + lab(250, 514, f'{O["v2"] / 1e3:.1f} km/s', UP, size=26) + lab(250, 42, 'Too slow: it falls back', '#FFC56B')


def step4(w=1000, h=440, bx=560, by=346, bw=110, gap=210, cx=230, s=20):
    H, tall = 250, w < 600
    b = bg('f4' + str(h), NIGHT, NIGHT2, w, h) + stars(60, w, h, 34)
    if tall:
        b += earth(250, 900, 420, 'f4t', .015) + f'<g transform="translate(400 420)">{station(.8)}</g>'
        by, bx, bw, gap = 380, 50, 100, 170
    else:
        b += earth(cx, 740, 480, 'f4w', .015) + f'<g transform="translate({cx} 222)">{station(1.3)}</g>' + lab(cx, 170, '400 km', PAPER, size=22) + arrow(cx, 258, 256 + 62, '#FFC56B', 9)
    for i, (n, v, c) in enumerate((('On the ground', 1, STEEL), ('In the station', O['g4'], '#FFC56B'))):
        x = bx + i * gap
        b += f'<g class="grow">{bar(x, by - H * v, bw, H * v, c)}</g>' + lab(x + bw / 2, by - H * v / 2 + 10, f'{v * 100:.0f}%', INK, size=30) + lab(x + bw / 2, by + 30, n, PAPER, size=s - (3 if tall else 0))
    return b + lab(bx + (gap + bw) / 2, by - H - 24, 'Pull of the Earth', PAPER, size=22)


def tall4():
    return step4(500, 560)


def step5(w=1000, h=440, cx=690, cy=220, u=62, p='f5w'):
    """To scale: started at 200 km with 9 and with 11.1 km/s."""
    r0 = 6571 / RE * u
    a = (6571 + O5[1]) / 2 / RE * u
    e = 1 - r0 / a
    tall = w < 600
    rot = 90 if not tall else 180
    b = bg('f5' + str(h), NIGHT, NIGHT2, w, h) + stars(70, w, h, 45) + ring(cx, cy, r0, c=UP, w=2) + ring(cx, cy, a, e, rot, '#FFC56B', 3.5)
    q, pts = math.radians(rot), []
    for i in range(0, 125):
        v = math.radians(i)
        r = 2 * r0 / (1 + math.cos(v))
        pts.append((cx + r * math.sin(q + v), cy - r * math.cos(q + v)))
    b += path('M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in pts), stroke='#FF9A8A', w=3.5) + earth(cx, cy, u, p)
    return b + mo.mover(dot('#FFC56B'), cx, cy, a, e, rot, 8, .4)


O5 = (200 + RE, 6829 + RE)


def wide5():
    b = step5()
    return b + lab(330, 60, 'About 9 km/s: a long loop', '#FFC56B', size=20) + lab(330, 88, 'and back again', '#FFC56B', size=20) + lab(330, 400, 'From 11 km/s: gone for good', '#FF9A8A', size=20) + lab(842, 60, '7.8 km/s: round', UP, size=20) + tick(738, 158, 800, 74, UP)


def tall5():
    b = step5(500, 560, 320, 400, 62, 'f5t')
    return b + lab(28, 48, '9 km/s: a long loop', '#FFC56B', 'start', 18) + lab(28, 80, '11 km/s: gone for good', '#FF9A8A', 'start', 18) + lab(28, 112, '7.8 km/s: round', UP, 'start', 18)


def step6(w=1000, h=440, cx=430, cy=196, k=1.15):
    tall = w < 600
    b = bg('f6' + str(h), NIGHT, NIGHT2, w, h) + stars(60, w, h, 56) + path(f'M0 {h} V{h - 50} Q{w / 2} {h - 110} {w} {h - 50} V{h} Z', '#3F7FB5', None)
    cab = rect(-190, -110, 380, 200, '#DCE4E8', INK, 3, 46) + rect(-172, -92, 344, 164, '#2C425C', INK, 2, 34) + ''.join(circ(x, -58, 15, '#0B1730', STEEL, 3) for x in (-120, 120))
    man = f'<g class="bob"><g transform="rotate(-24)">{person(0, 48, 100)}</g></g>'
    apple = f'<g class="bob b2" transform="translate(98 26)">{circ(0, 0, 13, "#D1483B")}{path("M0 -12 q2 -9 8 -11", stroke="#6FA36A", w=3)}</g>'
    b += f'<g transform="translate({cx} {cy}) scale({k})">{cab}{man}{apple}</g>'
    mo.rule('@@keyframes fbob{50%{transform:translate(0,-9px)}}~ .bob{animation:fbob 4s ease-in-out infinite}~ .b2 {animation-delay:-1.6s}') if not tall else None
    return b


def wide6():
    b = step6()
    for x, y, n in ((735, 168, 'Cabin'), (815, 168, 'Person'), (895, 168, 'Apple')):
        b += arrow(x, y, y + 130, '#FFC56B', 12) + lab(x, y - 14, n, PAPER, size=18)
    return b + lab(815, 116, 'All fall equally fast', '#FFC56B', size=21)


def tall6():
    b = step6(500, 560, 250, 170, 1.05)
    for x, n in ((130, 'Cabin'), (250, 'Person'), (370, 'Apple')):
        b += arrow(x, 356, 446, '#FFC56B', 12) + lab(x, 342, n, PAPER, size=18)
    return b + lab(250, 306, 'All fall equally fast', '#FFC56B', size=21)


if __name__ == '__main__':
    W, T = [x() for x in (step1, step2, step3, step4, wide5, wide6)], [x() for x in (tall1, tall2, tall3, tall4, tall5, tall6)]
    publish_lesson('fall', [lambda x=x: x for x in W], [lambda x=x: x for x in T], ''.join(mo.css))
