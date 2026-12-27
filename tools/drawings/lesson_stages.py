"""The lesson "Why rockets have stages" (id stages)."""
from lessonkit import *

KM = lambda v: f'{v / 1e3:.1f} km/s'
S1, S2 = N['speed']


def step1():
    b = bg('g1', NIGHT, NIGHT2) + stars(60, 1000, 440, 7) + burn('g1', 300, 356, 5.6, 145.5, P['Tv'])[0]
    b += path('M330 250 H430', stroke=STEEL, w=2) + lab(444, 246, 'Empty tanks and engines', PAPER, 'start') + lab(444, 280, f'{N["dry1"] / 1e3:.0f} t', '#FF9A6B', 'start', 30)
    return b + path('M330 74 H430', stroke=UP, w=2) + lab(444, 70, 'Payload', PAPER, 'start') + lab(444, 104, f'{N["payload"] / 1e3:.0f} t', UP, 'start', 30)


def tall1():
    b = bg('h1', NIGHT, NIGHT2, 500, 560) + stars(40, 500, 560, 7) + burn('h1', 110, 450, 6.8, 145.5, P['Tv'])[0]
    b += path('M140 330 H196', stroke=STEEL, w=2) + lab(206, 326, 'Empty tanks and engines', PAPER, 'start', 18) + lab(206, 360, f'{N["dry1"] / 1e3:.0f} t', '#FF9A6B', 'start', 30)
    return b + path('M140 106 H196', stroke=UP, w=2) + lab(206, 102, 'Payload', PAPER, 'start') + lab(206, 136, f'{N["payload"] / 1e3:.0f} t', UP, 'start', 30)


def race(x, y, w, gap, h=46):
    """One stage against two, and the speed that is needed."""
    u, o = w / 12000, ''
    for i, (n, v, ok) in enumerate((('One stage', N['stages'][0], False), ('Two stages', N['stages'][1], True))):
        yy = y + i * gap
        o += lab(x, yy - 14, n, PAPER, 'start', 20) + bar(x, yy, v * u, h, UP if ok else '#FF9A6B') + lab(x + 16, yy + h * .67, KM(v), INK, 'start', 24) + check(x + v * u - 26, yy + h / 2, 13, ok)
    nx = x + N['need'] * u
    return o + path(f'M{f(nx)} {f(y - 26)} V{f(y + gap + h + 24)}', stroke=PAPER, w=3, extra='stroke-dasharray="8 6"'), nx, y + gap + h + 48


def step2():
    b = bg('g2', NIGHT, NIGHT2) + stars(60, 1000, 440, 17)
    o, nx, y = race(110, 120, 800, 126, 52)
    return b + o + lab(nx, y, 'Needed for orbit:', PAPER) + lab(nx, y + 32, KM(N['need']), PAPER, size=25) + lab(110, 390, 'The same fuel, metal and payload', PAPER, 'start', 17)


def tall2():
    b = bg('h2', NIGHT, NIGHT2, 500, 560) + stars(40, 500, 560, 17)
    o, nx, y = race(26, 120, 450, 136, 52)
    return b + o + lab(nx, y, 'Needed for orbit:', PAPER) + lab(nx, y + 32, KM(N['need']), PAPER, size=25) + lab(250, 510, 'The same fuel, metal and payload', PAPER, size=17)


def parted(cx, base, s, p, drop):
    return (f'<g class="fall" style="transform:translate(0,{drop}px)">{part(cx, base, s, p, True, False, False)}</g>' + f'<g class="on">{flame(cx, base - 36.2 * s, 2.2 * s, 9 * s)}</g>'
            + f'<g transform="translate({f(cx)} {f(base)}) rotate(-90)">{Side(s, 0, 0, p).bell(34.6, 37.2, .4, 1.05, f"url(#{p}mt)")}</g>' + part(cx, base, s, p + 'b', False, True, True))


def step3():
    b = bg('g3', '#050B18', '#1C3354') + stars(80, 1000, 440, 27) + path('M0 440 Q500 366 1000 440 Z', '#4F86B8', None)
    b += parted(400, 330, 5.2, 'g3', 86)
    return b + lab(450, 96, 'Second stage: lights its engine', UP, 'start') + lab(450, 330, 'First stage: falls away', '#FFC08A', 'start') + lab(450, 362, f'{N["dry1"] / 1e3:.0f} t less to carry', PAPER, 'start')


def tall3():
    b = bg('h3', '#050B18', '#1C3354', 500, 560) + stars(50, 500, 560, 27) + path('M0 560 Q250 510 500 560 Z', '#4F86B8', None)
    b += parted(100, 390, 6.2, 'h3', 110)
    return b + lab(150, 110, 'Second stage: lights its engine', UP, 'start', 18) + lab(150, 392, 'First stage: falls away', '#FFC08A', 'start', 18) + lab(150, 420, f'{N["dry1"] / 1e3:.0f} t less to carry', PAPER, 'start', 18)


def step4():
    b = bg('g4', NIGHT, NIGHT2) + stars(60, 1000, 440, 37) + part(130, 366, 5.8, 'g4', True, False, False) + part(130, 342, 5.8, 'g4b', False, True, True)
    for y, n, w, v, c in ((96, 'Second stage', N['w2'], S2, UP), (270, 'First stage', N['w1'], S1, DOWN)):
        b += lab(230, y - 16, n, PAPER, 'start', 21) + bar(230, y, w / 1e3, 30, STEEL) + lab(230 + w / 1e3 + 14, y + 23, f'{w / 1e3:.0f} t', STEEL, 'start', 21) + bar(230, y + 40, v / 13, 30, c) + lab(230 + v / 13 + 14, y + 63, f'+{KM(v)}', c, 'start', 23)
    return b


def tall4():
    b = bg('h4', NIGHT, NIGHT2, 500, 560) + stars(40, 500, 560, 37) + part(66, 486, 7, 'h4', True, False, False) + part(66, 454, 7, 'h4b', False, True, True)
    for y, n, w, v, c in ((120, 'Second stage', N['w2'], S2, UP), (330, 'First stage', N['w1'], S1, DOWN)):
        b += lab(136, y - 16, n, PAPER, 'start', 21) + bar(136, y, w / 2000, 28, STEEL) + lab(136 + w / 2000 + 10, y + 22, f'{w / 1e3:.0f} t', STEEL, 'start', 20) + bar(136, y + 38, v / 35, 28, c) + lab(136, y + 94, f'+{KM(v)}', c, 'start', 23)
    return b


def ladder(x, base, col, h):
    o, u = '', h / 13000
    for i, v in enumerate(N['stages']):
        cx = x + col * (i + .5)
        o += f'<g class="grow">{bar(cx - col * .28, base - v * u, col * .56, v * u, UP if v > N["need"] else "#FF9A6B")}</g>' + lab(cx, base - v * u - 12, KM(v), PAPER, size=20) + lab(cx, base + 30, str(i + 1), PAPER, size=24)
        if i:
            o += lab(cx, base - 18, f'+{round(v / 1e3, 1) - round(N["stages"][i - 1] / 1e3, 1):.1f}', INK, size=21)
    y = base - N['need'] * u
    return o + path(f'M{f(x)} {f(base)} H{f(x + 3 * col)}', stroke=PAPER, w=2) + path(f'M{f(x)} {f(y)} H{f(x + 3 * col)}', stroke=PAPER, w=2.5, extra='stroke-dasharray="8 6"'), y


def step5():
    b = bg('g5', NIGHT, NIGHT2) + stars(60, 1000, 440, 47)
    o, y = ladder(300, 350, 170, 300)
    return b + o + lab(284, y + 6, 'Needed for orbit', PAPER, 'end') + lab(284, 380, 'Number of stages', PAPER, 'end')


def tall5():
    b = bg('h5', NIGHT, NIGHT2, 500, 560) + stars(40, 500, 560, 47)
    o, y = ladder(25, 440, 150, 360)
    return b + o + lab(28, y - 12, 'Needed for orbit', PAPER, 'start', 16) + lab(250, 512, 'Number of stages', PAPER)


def mini(cx, base, k, kind, p):
    """Three ways to use stages, as simple shapes."""
    body = lambda x, w, h, y0, c, nose=True: rect(x - w / 2, y0 - h, w, h, c, INK, 1.4) + (path(f'M{f(x - w / 2)} {f(y0 - h)} Q{f(x - w / 2)} {f(y0 - h - w)} {f(x)} {f(y0 - h - w * 1.5)} Q{f(x + w / 2)} {f(y0 - h - w)} {f(x + w / 2)} {f(y0 - h)} Z', c, INK, 1.4) if nose else '')
    o = ''
    if kind == 0:
        o = body(0, 30, 96, 0, '#EFEDE6', False) + rect(-15, -102, 30, 7, NAVY) + body(0, 30, 48, -102, '#C9D6DE', False) + rect(-15, -157, 30, 7, NAVY) + body(0, 30, 26, -157, '#EFEDE6')
    if kind == 1:
        o = body(0, 30, 160, 0, '#EFEDE6') + ''.join(body(d * 27, 20, 92, 0, ORANGE) for d in (-1, 1)) + rect(-15, -120, 30, 6, NAVY)
    if kind == 2:
        o = body(0, 28, 120, -10, '#EFEDE6', False) + rect(-14, -136, 28, 8, NAVY) + path('M-14 -22 L-42 0 M14 -22 L42 0', stroke=STEEL, w=5) + flame(0, -10, 14, 34)
    return f'<g transform="translate({f(cx)} {f(base)}) scale({k})">{o}</g>'


W6 = (('One above the other', 'most rockets'), ('Beside each other', 'all burn from the start'), ('The first flies back', 'and is used again'))


def step6():
    b = bg('g6', NIGHT, NIGHT2) + stars(60, 1000, 440, 57) + path('M740 330 H940', stroke=STEEL, w=6)
    for i in range(3):
        cx = 170 + i * 330 + (10 if i == 2 else 0)
        b += mini(cx, 296 if i == 2 else 330, 1.35, i, 'g6') + lab(cx, 376, W6[i][0], PAPER, size=20) + lab(cx, 404, W6[i][1], STEEL, size=17)
    return b


def tall6():
    b = bg('h6', NIGHT, NIGHT2, 500, 560) + stars(40, 500, 560, 57) + path('M30 536 H170', stroke=STEEL, w=5)
    for i in range(3):
        b += mini(100, (180, 362, 512)[i], (.72, .78, .8)[i], i, 'h6') + lab(196, 92 + i * 184, W6[i][0], PAPER, 'start', 20) + lab(196, 120 + i * 184, W6[i][1], STEEL, 'start', 17)
    return b


if __name__ == '__main__':
    publish_lesson('stages', (step1, step2, step3, step4, step5, step6), (tall1, tall2, tall3, tall4, tall5, tall6),
                   '@@keyframes st-fall{0%,12%{transform:translate(0,0)}}@@keyframes st-on{0%,45%{opacity:0}}~.c3 .fall{animation:st-fall 4s ease-in both}~.c3 .on{animation:st-on 3s both}')
