"""The lesson "To the Moon and Mars" (id moon)."""
from backkit import *

M = Motion('moon')
RED, BLUE, GREY, GREY2, FOIL = '#FF9A6B', '#8FC4FF', '#A9ABAC', '#7C7E80', '#D09A3C'
MARS, MARS2 = '#C9713F', '#A4552C'


def ball(cx, cy, r, p, c=('#D8D9D6', '#A5A7A8', '#54575A'), spots=GREY2):
    b = f'<defs><radialGradient id="{p}m" cx=".36" cy=".32" r=".8"><stop offset="0" stop-color="{c[0]}"/><stop offset=".55" stop-color="{c[1]}"/><stop offset="1" stop-color="{c[2]}"/></radialGradient></defs>' + circ(cx, cy, r, f'url(#{p}m)', None)
    return b + ''.join(circ(cx + x * r, cy + y * r, s * r, spots, None, extra='opacity=".5"') for x, y, s in ((-.3, -.35, .2), (.25, -.1, .26), (-.1, .4, .16), (.45, .45, .1), (-.6, .1, .1), (.1, -.65, .09)))


def lander(x, y, k, turn=0, fire=0, low=True, top=True):
    """x, y: the middle of its feet; k: points per metre."""
    b = ''
    if fire:
        b += f'<g class="fl">{path(f"M-.6 -.6 Q-.9 {f(fire * .5)} 0 {f(fire)} Q.9 {f(fire * .5)} .6 -.6 Z", "#FFC46B", None, extra=chr(111) + "pacity=" + chr(34) + ".85" + chr(34))}</g>'
    if low:
        b += path('M-1.9 -2.9 L-4.4 -.2 M1.9 -2.9 L4.4 -.2 M-1.9 -1.6 L-3.6 -1.1 M1.9 -1.6 L3.6 -1.1 M0 -1.6 V-.2', stroke='#C9CFD2', w=.28) + path('M-5 -.1 H-3.8 M5 -.1 H3.8 M-.6 -.1 H.6', stroke=FOIL, w=.35) + path('M-.35 -1.6 L-.7 -.6 H.7 L.35 -1.6 Z', '#8D6D52', INK, .1) + rect(-2.1, -3.2, 4.2, 1.7, FOIL, INK, .12)
    if top:
        b += circ(-1.5, -4.2, .62, '#C9CFD2', INK, .12) + circ(1.7, -4.2, .64, '#C9CFD2', INK, .12) + path('M-.9 -3.4 L-1.2 -4.4 L-.95 -5.9 H.95 L1.2 -4.4 L.9 -3.4 Z', PAPER, INK, .12) + path('M-.2 -5.4 H-.8 L-.25 -4.9 Z M.2 -5.4 H.8 L.25 -4.9 Z', '#16242F', None) + rect(-.45, -6.6, .9, .7, '#8E9CA5', INK, .1)
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(turn)}) scale({k:.2f})">{b}</g>'


def floor(w, h, y, c=GREY, c2=GREY2, pits=()):
    b = path(f'M0 {y} q{f(w * .25)} -14 {f(w * .5)} 0 t{f(w * .5)} 0 V{h} H0 Z', c, None)
    for x, yy, r in pits:
        b += f'<ellipse cx="{x}" cy="{yy}" rx="{r}" ry="{f(r * .22)}" fill="{c2}"/>' + path(f'M{x - r} {yy} a{r} {f(r * .22)} 0 0 1 {2 * r} 0', stroke='#D6D7D6' if c == GREY else '#E39A6B', w=2)
    return b


def rocks(pts):
    return ''.join(path(f'M{x - r} {y} L{f(x - r * .7)} {f(y - r * .9)} L{f(x + r * .1)} {f(y - r * 1.25)} L{f(x + r * .85)} {f(y - r * .6)} L{x + r} {y} Z', '#63666A', INK, 1.2) for x, y, r in pts)


def move(icon, pts, dur, rest, how='ease-in-out infinite', end=.12):
    """Along a list of places [x, y, turn]; the last one is held for a while."""
    M.n += 1
    k, n = f'moon{M.n}', len(pts) - 1
    fr = lambda p: f'{{transform:translate({f(p[0])}px,{f(p[1])}px) rotate({f(p[2] if len(p) > 2 else 0)}deg)}}'
    M.css.append(f'@@keyframes {k}{{' + ''.join(f'{f(100 * (1 - end) * i / n)}%{fr(p)}' for i, p in enumerate(pts)) + f'100%{fr(pts[-1])}}}~ .{k}{{animation:{k} {dur}s {how}}}')
    p = pts[rest]
    return f'<g class="{k}" style="transform:translate({f(p[0])}px,{f(p[1])}px) rotate({f(p[2] if len(p) > 2 else 0)}deg)">{icon}</g>'


# 1: thirty Earths, to scale
def step1():
    r = 13.4
    x0, d = 70, 2 * r
    b = night('a1', 1000, 440, 5) + earth(x0, 230, r, 'a1', .1)
    b += ''.join(circ(x0 + (i + 1) * d, 230, r - 1.2, 'none', '#8FC4FF', 1.2, extra='opacity=".45"') for i in range(29)) + ball(x0 + 30.16 * d, 230, r * .273, 'a1')
    return b + lab(70, 290, 'Earth', BLUE, size=19) + lab(x0 + 30.16 * d, 290, 'Moon', PAPER, size=19) + lab(500, 130, '384,400 km', PAPER, size=30) + lab(500, 164, 'Thirty Earths fit in between', '#FFD98A', size=20) + lab(500, 344, 'Sizes and distance are to scale', PAPER, size=17) + lab(500, 372, 'The space station would almost touch the Earth', PAPER, size=17)


def tall1():
    r = 7.2
    y0, d = 496, 2 * r
    b = night('b1', 500, 560, 5) + earth(130, y0, r, 'b1', .1)
    b += ''.join(circ(130, y0 - (i + 1) * d, r - .8, 'none', '#8FC4FF', 1, extra='opacity=".45"') for i in range(29)) + ball(130, y0 - 30.16 * d, r * .273 + .6, 'b1')
    return b + lab(156, y0 + 6, 'Earth', BLUE, 'start', 18) + lab(156, y0 - 30.16 * d + 6, 'Moon', PAPER, 'start', 18) + lab(326, 200, '384,400 km', PAPER, size=28) + lab(326, 232, 'Thirty Earths', '#FFD98A', size=20) + lab(326, 258, 'fit in between', '#FFD98A', size=20) + lab(326, 350, 'Sizes and distance', PAPER, size=17) + lab(326, 374, 'are to scale', PAPER, size=17)


# 2: one push, and then three days without an engine
def bez(p, n=24, slow=True):
    out = []
    for i in range(n + 1):
        t = i / n
        t = 1 - (1 - t) ** 1.7 if slow else t
        q = [(1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3]
        out.append([sum(a * b[j] for a, b in zip(q, p)) for j in (0, 1)])
    return out


def way(w, h, p, e, m, re, rm):
    a, b_ = (e[0] + re * 1.25, e[1]), (m[0] - rm * 1.3, m[1])
    P = [a, (a[0], a[1] - h * .5), (b_[0] - w * .3, b_[1] + h * .02), b_] if w > 600 else [a, (a[0] + 60, a[1] - h * .25), (m[0] - 20, m[1] + h * .4), (m[0], m[1] + rm * 1.3)]
    pts = bez(P)
    b = night(p, w, h, 11) + earth(*e, re, p) + ring(*e, re * 1.25, 0, 0, UP, 2, DASH) + ball(*m, rm, p)
    b += path('M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in pts), stroke=ORANGE, w=3, extra=DASH) + circ(*a, 7, RED)
    return b + move(lander(0, 14, 4.4), pts, 9, 13, 'linear infinite', .1)


def step2():
    return way(1000, 440, 'a2', (210, 300), (850, 120), 88, 34) + lab(330, 330, 'One more push', RED, 'start', 21) + lab(330, 358, '3 km/s faster than in orbit', PAPER, 'start', 17) + lab(610, 250, 'Engine off', PAPER, 'start', 21) + lab(610, 278, 'three days, slower and slower', PAPER, 'start', 17) + lab(990, 424, 'Not to scale', '#B9C4D0', 'end', 15)


def tall2():
    return way(500, 560, 'b2', (130, 420), (390, 92), 78, 30) + lab(258, 446, 'One more push', RED, 'start', 19) + lab(258, 472, '3 km/s faster', PAPER, 'start', 16) + lab(40, 130, 'Engine off', PAPER, 'start', 20) + lab(40, 156, 'three days,', PAPER, 'start', 16) + lab(40, 178, 'slower and slower', PAPER, 'start', 16) + lab(488, 548, 'Not to scale', '#B9C4D0', 'end', 14)


# 3: the Earth has air to brake with, the Moon has none
def halves(w, h, p):
    if w > 600:
        x1, x2, y1, y2, ww, hh = 250, 750, 0, 0, 500, 440
        clip = rect(0, 0, 500, 440, f'url(#{p}s)', None)
        g1, g2 = 392, 372
    else:
        x1, x2, y1, y2, ww, hh = 150, 380, 0, 280, 500, 280
        clip = rect(0, 0, 500, 280, f'url(#{p}s)', None)
        g1, g2 = 250, 246
    b = night(p, w, h, 7) + f'<defs><linearGradient id="{p}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B3E66"/><stop offset="1" stop-color="#8CC4E8"/></linearGradient></defs>' + clip
    b += rect(0, y1 + g1, ww, hh - g1, '#2F6B8F', None)
    k = 1 if w > 600 else .72
    b += move(canopy_set(k), [[x1, y1 + 60 * k, -3], [x1 + 6, y1 + 130 * k, 3], [x1, y1 + 200 * k, -3], [x1, y1 + 236 * k, 0]], 6, 1)
    b += f'<g transform="translate({500 if w > 600 else 0} {y2})">{floor(500, 440 if w > 600 else 280, g2, pits=((90, g2 + 34, 40), (420, g2 + 28, 34)))}</g>'
    b += move(lander(0, 0, 12 * k, 0, 2.2), [[x2, y2 + 130 * k], [x2, y2 + 260 * k], [x2, y2 + g2 - 6], [x2, y2 + g2]], 6, 1)
    return b


def canopy_set(k):
    r = 62 * k
    b = ''.join(path(f'M{f(x * r)} {f(-1 * r)} L0 {f(1.05 * r)}', stroke=PAPER, w=1.4) for x in (-.95, -.4, .4, .95))
    return b + path(f'M{f(-r)} {f(-.95 * r)} A{f(r)} {f(.9 * r)} 0 0 1 {f(r)} {f(-.95 * r)} Q{f(.5 * r)} {f(-1.15 * r)} 0 {f(-.95 * r)} Q{f(-.5 * r)} {f(-1.15 * r)} {f(-r)} {f(-.95 * r)} Z', ORANGE, INK, 1.6) + pod(0, 1.4 * r, 7.2 * k)


def step3():
    return halves(1000, 440, 'a3') + lab(24, 40, 'Earth', PAPER, 'start', 21) + lab(24, 66, 'The air brakes', '#CDE8FA', 'start', 18) + lab(976, 40, 'Moon', PAPER, 'end', 21) + lab(976, 66, 'Only the engine brakes', '#FFC46B', 'end', 18)


def tall3():
    return halves(500, 560, 'b3') + lab(484, 36, 'Earth', PAPER, 'end', 20) + lab(484, 60, 'The air brakes', '#CDE8FA', 'end', 17) + lab(16, 316, 'Moon', PAPER, 'start', 20) + lab(16, 340, 'Only the engine brakes', '#FFC46B', 'start', 17)


# 4: over the crater and the rocks to a smooth place
def step4():
    b = night('a4', 1000, 440, 5) + floor(1000, 440, 368, pits=((330, 396, 130),)) + rocks(((250, 398, 16), (310, 408, 22), (376, 400, 14), (420, 412, 18), (500, 384, 15), (540, 392, 20), (588, 384, 11)))
    b += f'<ellipse cx="800" cy="378" rx="90" ry="14" fill="{UP}" fill-opacity=".25" stroke="{UP}" stroke-width="3"/>'
    b += path('M90 100 C330 110 520 140 660 190 C760 226 800 270 800 360', stroke=PAPER, w=2, extra='stroke-dasharray="4 8"')
    b += move(lander(0, 0, 11, 0, 2), [[90, 130, 0], [250, 134, 2], [420, 150, 0], [560, 176, -4], [690, 222, -18], [775, 276, -10], [800, 330, 0], [800, 376, 0]], 9, 4)
    return b + lab(330, 429, 'Not here', '#7A2410', size=20) + lab(800, 424, 'Here', '#17502B', size=20) + lab(720, 60, 'Tilt back to stop', '#FFC46B', 'middle', 20) + lab(720, 86, 'No air slows you down', PAPER, 'middle', 17)


def tall4():
    b = night('b4', 500, 560, 5) + floor(500, 560, 470, pits=((150, 494, 84),)) + rocks(((104, 498, 12), (150, 506, 16), (196, 500, 11), (246, 484, 11), (274, 490, 15), (304, 484, 9)))
    b += f'<ellipse cx="410" cy="482" rx="62" ry="11" fill="{UP}" fill-opacity=".25" stroke="{UP}" stroke-width="3"/>'
    b += path('M60 190 C180 200 270 230 340 290 C396 340 410 390 410 470', stroke=PAPER, w=2, extra='stroke-dasharray="4 8"')
    b += move(lander(0, 0, 8.6, 0, 2), [[60, 210, 0], [140, 214, 2], [220, 236, 0], [290, 268, -5], [350, 320, -18], [395, 372, -9], [410, 430, 0], [410, 480, 0]], 9, 4)
    return b + lab(150, 542, 'Not here', '#7A2410', size=18) + lab(410, 526, 'Here', '#17502B', size=18) + lab(250, 60, 'Tilt back to stop', '#FFC46B', size=20) + lab(250, 86, 'No air slows you down', PAPER, size=17)


# 5: only the upper part flies home
def home_(w, h, p, x, g, k, ship):
    b = night(p, w, h, 19) + floor(w, h, g - 6, pits=((round(w * .14), g + 28, 50), (round(w * .86), g + 24, 40)))
    b += path(f'M{f(ship[0] - w * .5)} {f(ship[1] + 34)} Q{f(ship[0])} {f(ship[1] - 26)} {f(ship[0] + w * .5)} {f(ship[1] + 34)}', stroke=UP, w=2, extra=DASH)
    b += pod(ship[0], ship[1], 7, 90, True) + path(f'M{x} {g - 80} C{x} {f((g + ship[1]) / 2)} {f(x + 30)} {f(ship[1] + 90)} {f(ship[0] - 60)} {f(ship[1] + 26)}', stroke=ORANGE, w=2.5, extra=DASH)
    b += lander(x, g, k, top=False)
    y0 = g
    return b + move(lander(0, 0, k, 0, 0, low=False) + f'<g class="fl">{path(f"M{f(-.35 * k)} {f(-3.3 * k)} Q0 {f(-1.2 * k)} {f(.35 * k)} {f(-3.3 * k)} Z", "#FFC46B", None)}</g>', [[x, y0, 0], [x, y0 - 14, 0], [x, y0 - 60, 0], [x + 6, y0 - 130, 6], [x + 24, y0 - 200, 16]], 6, 2, 'ease-in infinite', .02)


def step5():
    return home_(1000, 440, 'a5', 330, 396, 15, (690, 74)) + lab(420, 372, 'The lower part stays', PAPER, 'start', 19) + lab(420, 250, 'Two people fly up', '#FFC46B', 'start', 19) + lab(690, 158, 'The main ship waits in orbit', UP, 'middle', 19)


def tall5():
    return home_(500, 560, 'b5', 170, 500, 13, (350, 100)) + lab(250, 474, 'The lower part stays', PAPER, 'start', 17) + lab(236, 330, 'Two people fly up', '#FFC46B', 'start', 17) + lab(340, 184, 'The main ship waits', UP, 'middle', 17)


# 6: Mars needs all three
def mars(w, h, p, at, k, g):
    b = f'<defs><linearGradient id="{p}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1A1420"/><stop offset=".55" stop-color="#6B4433"/><stop offset="1" stop-color="#D79A6C"/></linearGradient></defs>' + rect(0, 0, w, h, f'url(#{p}s)', None) + stars(14, w, round(h * .3), 3) + floor(w, h, g, MARS, MARS2, ((round(w * .3), g + 26, 46),)) + rocks(((round(w * .56), g + 22, 9), (round(w * .62), g + 28, 13)))
    (a, b1), (c, d), (e, _) = at
    b += path(f'M{a - 40} {b1 - 34} Q{f((a + c) / 2)} {f(b1 + 6)} {c} {d}' + f' T{e} {g - 10}', stroke=PAPER, w=2, extra='stroke-dasharray="4 8" opacity=".6"')
    b += pod(a, b1, 8 * k, -62, False, 0, True) + f'<g transform="translate({c} {d})">{canopy_set(.8 * k)}</g>' + lander(e, g + 8, 10 * k, 0, 2)
    return b


def step6():
    return mars(1000, 440, 'a6', ((150, 110), (500, 190), (840, 0)), 1, 372) + lab(150, 196, '1. The shield', RED, size=20) + lab(150, 222, 'in thin air', PAPER, size=17) + lab(590, 160, '2. The parachute', '#FFC46B', 'start', 20) + lab(590, 186, 'It is not enough', PAPER, 'start', 17) + lab(840, 280, '3. The engines', '#FFE3B0', size=20)


def tall6():
    return mars(500, 560, 'b6', ((110, 90), (250, 250), (390, 0)), .9, 480) + lab(180, 84, '1. The shield', RED, 'start', 19) + lab(180, 108, 'in thin air', PAPER, 'start', 16) + lab(322, 236, '2. The parachute', '#FFC46B', 'start', 18) + lab(322, 260, 'It is not enough', PAPER, 'start', 16) + lab(330, 396, '3. The engines', '#FFE3B0', 'middle', 19)


if __name__ == '__main__':
    w, t = [fn() for fn in (step1, step2, step3, step4, step5, step6)], [fn() for fn in (tall1, tall2, tall3, tall4, tall5, tall6)]
    publish_lesson('moon', [lambda x=x: x for x in w], [lambda x=x: x for x in t], ''.join(M.css))
