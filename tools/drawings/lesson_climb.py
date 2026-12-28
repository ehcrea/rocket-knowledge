"""The lesson "The first eight minutes" (id climb). The path is the one our rocket flies in tools/game/ascent.js."""
from orbitkit import *

mo = Motion('cl')
WAY, MARK = O['way'], O['marks']


def at(t):
    """The flight t seconds after launch: time, height and distance from the pad in km, tilt, pressure of the air stream, speed."""
    i = next((i for i in range(len(WAY) - 1) if WAY[i + 1][0] >= t), len(WAY) - 2)
    p, q = WAY[i], WAY[i + 1]
    u = min(1, max(0, (t - p[0]) / (q[0] - p[0])))
    return [a + (b - a) * u for a, b in zip(p, q)]


def tiny(x, y, deg, k=1, first=True, burn=True):
    """Our rocket, small and simple; the end of its engines at x, y."""
    o = flame(0, 26 if first else 4, 8, 26, 'fl') if burn else ''
    o += (rect(-5, -4, 10, 30, '#EFEDE6', INK, 1) + rect(-5, -7, 10, 4, NAVY, INK, 1) if first else '') + rect(-5, -20, 10, 13, '#EFEDE6', INK, 1) + path('M-5.500 -20 Q-6 -31 0 -36 Q6 -31 5.500 -20 Z', '#EFEDE6', INK, 1)
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(deg)}) scale({k})"><g transform="translate(0 -26)">{o}</g></g>'


def step1(w=1000, h=440, cx=300, ground=400, s=2.7, p='k1w'):
    """After five seconds it has risen by its own length."""
    b = bg('k1' + str(h), '#6FA3C7', '#DCEAEE', w, h) + rect(0, ground, w, h - ground, '#6B7F62', None) + rect(cx - 70, ground - 8, 140, 10, '#7A858B')
    b += path(f'M{cx - 52} {ground - 8} V{f(ground - 8 - 57 * s)} H{cx - 24} M{cx - 40} {ground - 8} V{f(ground - 8 - 57 * s)}' + ''.join(f' M{cx - 52} {f(ground - 8 - i * 12)} l12 -12' for i in range(int(57 * s / 12))), stroke='#5B6B75', w=2.5)
    top = ground - 8 - 57 * s
    b += f'<g opacity=".3">{part(cx, ground - 8, s, p + "g")}</g>'
    b += f'<g class="rise">{flame(cx, top, 11 * s / 2, 62 * s / 2.4)}{part(cx, top, s, p)}</g>'
    x = cx + 62
    return b + path(f'M{x - 8} {ground - 8} H{x + 8} M{x - 8} {f(top)} H{x + 8} M{x} {ground - 8} V{f(top)}', stroke=INK, w=2.5) + lab(x + 16, (ground + top) / 2, '57 m', INK, 'start', 24)


def wide1():
    mo.rule('@@keyframes krise{0%,8%{transform:translate(0,154px)}100%{transform:translate(0,0)}}~ .rise{animation:krise 5s cubic-bezier(.33,0,.68,.33) both}')
    b = step1()
    for i, (a, c) in enumerate((('After 5 seconds', 'as high as it is long'), ('After 10 seconds', '160 km/h'), ('After 1 minute', '1,400 km/h'))):
        b += lab(540, 110 + i * 92, a, INK, 'start', 23) + lab(540, 140 + i * 92, c, '#8A3A12', 'start', 21)
    return b


def tall1():
    b = step1(500, 560, 130, 500, 3.6, 'k1t')
    for i, (a, c) in enumerate((('After 5 seconds', 'as high as it is long'), ('After 10 seconds', '160 km/h'), ('After 1 minute', '1,400 km/h'))):
        b += lab(275, 76 + i * 80, a, INK, 'start', 19) + lab(275, 102 + i * 80, c, '#8A3A12', 'start', 18)
    return b


def step2(w=1000, h=440, x0=120, y0=390, u=4.8, k=1):
    """The first two and a half minutes, to scale; only the rocket is far too large."""
    X, Y = lambda p: x0 + p[2] * u, lambda p: y0 - p[1] * u
    pts = [at(t) for t in range(0, 152, 3)]
    b = bg('k2' + str(h), '#0A1730', '#8DB9D6', w, h) + rect(0, y0, w, h - y0, '#5E7F55', None) + path('M' + ' L'.join(f'{f(X(p))} {f(Y(p))}' for p in pts), stroke=PAPER, w=2.5, extra=DASH)
    for t, n in ((12, ''), (60, '1:00'), (90, '1:30'), (120, '2:00'), (150, '2:30')):
        p = at(t)
        b += tiny(X(p), Y(p), p[3], k) + (lab(X(p) + (30 if t < 150 else 12) * k, Y(p) + (20 if t < 150 else 26) * k, n, PAPER, 'start', 18) if n else '')
    return b


def wide2():
    return step2() + lab(170, 422, 'Tips over by 7° after 12 seconds', PAPER, 'start', 20) + lab(560, 290, 'Gravity bends the rest of the way', INK, 'start', 20)


def tall2():
    return step2(500, 560, 46, 450, 3.7, .95) + lab(250, 494, 'Tips over by 7° after 12 seconds', PAPER, size=18) + lab(250, 526, 'Gravity bends the rest of the way', PAPER, size=18)


def step3(w=1000, h=440, x0=90, x1=640, y0=350, top=250, p='k3w'):
    """How hard the air presses, second by second."""
    X, Y = lambda t: x0 + (x1 - x0) * t / 150, lambda q: y0 - top * q / 32000
    pts = [at(t) for t in range(0, 151, 3)]
    line = ' L'.join(f'{f(X(q[0]))} {f(Y(q[4]))}' for q in pts)
    b = bg('k3' + str(h), NIGHT, NIGHT2, w, h) + stars(40, w, h, 83) + path(f'M{x0} {y0} L{line} L{x1} {y0} Z', '#F08A3C', None, extra='opacity=".35"') + path('M' + line, stroke=FIRE, w=4)
    b += path(f'M{x0} {y0 - top - 10} V{y0} H{x1}', stroke=STEEL, w=2)
    for t, n in ((0, '0:00'), (60, '1:00'), (120, '2:00')):
        b += path(f'M{f(X(t))} {y0} v8', stroke=STEEL, w=2) + lab(X(t), y0 + 30, n, STEEL, size=17)
    return b + path(f'M{f(X(60))} {f(Y(O["qmax"]))} V{y0}', stroke=PAPER, w=2, extra=DASH)


FIRE = '#FFB454'


def nose(cx, cy, k):
    """The nose with the air pressing on it."""
    b = f'<g transform="translate({f(cx)} {f(cy)}) scale({k})">' + defs('kn') + f'<g transform="translate(0 0) rotate(-90)">{Side(16, -45 * 16, 0, "kn").outside(first=False)}</g></g>'
    return b + ''.join(arrow(cx + d * 34 * k, cy - (232 - abs(d) * 26) * k, cy - (188 - abs(d) * 34) * k, '#BFE2FA', 8 * k) for d in (-1.6, -.8, 0, .8, 1.6))


def wide3():
    return step3() + lab(365, 52, 'The air presses hardest', PAPER, size=21) + lab(365, 80, 'after 1 minute, 10 km up', PAPER, size=18) + nose(820, 256, .88) + lab(820, 408, '3 t on every m²', FIRE, size=24)


def tall3():
    return step3(500, 560, 40, 470, 500, 200, 'k3t') + nose(410, 176, .58) + lab(24, 56, 'The air presses hardest', PAPER, 'start', 18) + lab(24, 82, 'after 1 minute, 10 km up', PAPER, 'start', 16) + lab(24, 136, '3 t on every m²', FIRE, 'start', 21)


def step4(w=1000, h=440, cx=420, cy=190, s=17, p='k4w'):
    """The nose opens, 110 km up."""
    S = Side(s, -46 * s, 0, p)
    b = bg('k4' + str(h), '#050B18', '#16304F', w, h) + stars(90, w, h, 84) + path(f'M0 {h} V{h - 40} Q{w / 2} {h - 100} {w} {h - 40} V{h} Z', '#4F86B8', None)
    half = path(S.fairing_d(0, 1), S.g('wh'))
    return b + (f'<g transform="translate({cx} {cy})">{defs(p)}{S.outside(first=False, nose=False)}{S.bell(34.6, 37.2, .4, 1.05, S.g("mt"))}{S.satellite(46.4)}'
                f'<g class="ha{p[-1]}" style="transform:translate(14px,-62px) rotate(-16deg)">{half}</g><g transform="scale(1 -1)"><g class="ha{p[-1]}" style="transform:translate(14px,-62px) rotate(-16deg)">{half}</g></g></g>')


def flat_flame(x, y, k):
    return f'<g transform="translate({f(x)} {f(y)}) rotate(90)">{flame(0, 0, 34 * k, 120 * k)}</g>'


def wide4():
    mo.rule('@@keyframes khalf{0%,15%{transform:translate(0,0)}}~ .haw,~ .hat{animation:khalf 3s ease-in both}')
    return step4() + flat_flame(420 - 11.4 * 17, 190, .8) + lab(690, 120, '3 minutes, 110 km', FIRE, 'start', 23) + lab(690, 152, 'No more air to speak of', PAPER, 'start', 19) + lab(690, 184, 'The shell falls away', PAPER, 'start', 19)


def tall4():
    return step4(500, 560, 235, 210, 13, 'k4t') + flat_flame(235 - 11.4 * 13, 210, .5) + lab(250, 370, '3 minutes, 110 km', FIRE, size=22) + lab(250, 402, 'No more air to speak of', PAPER, size=18) + lab(250, 430, 'The shell falls away', PAPER, size=18)


def step5(w=1000, h=440, u=.56, cx=500, cy0=0, p='k5w', size=1):
    """The whole flight, to scale on the round Earth."""
    end = WAY[-1][2] / RE  # measured from the pad, which moves east as well
    P5 = lambda q: (cx + (RE + q[1]) * u * math.sin(q[2] / RE - end / 2), cy0 + RE * u - (RE + q[1]) * u * math.cos(q[2] / RE - end / 2))
    b = bg('k5' + str(h), '#050B18', '#1C3354', w, h) + stars(70, w, h, 85) + circ(cx, cy0 + RE * u, (RE + 80) * u, '#9CD2FF', None, extra='opacity=".18"') + circ(cx, cy0 + RE * u, RE * u, '#4F86B8', None)
    b += circ(cx, cy0 + RE * u, (RE + 200) * u, 'none', STEEL, 1.5, 'stroke-dasharray="4 7"')
    first, last = [P5(q) for q in WAY if q[0] <= MARK['empty'][0] + 3], [P5(q) for q in WAY if q[0] >= MARK['empty'][0] - 3]
    line = lambda pts, c: path('M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in pts), stroke=c, w=5, extra='stroke-linecap="round"')
    b += line(last, '#7BD88F') + line(first, '#7FB2FF')
    return b, [P5(at(MARK[k][0])) for k in ('empty', 'fairing')] + [P5(WAY[-1])]


def wide5():
    b, (a, n, z) = step5(cy0=276)
    for (x, y), t, s, dx, dy in ((a, clock(MARK['empty'][0]), 'First stage empty', -14, -92), (z, clock(WAY[-1][0]), 'In orbit', 30, -66)):
        an = 'end' if dx > 0 else 'middle'
        b += path(f'M{f(x)} {f(y)} V{f(y + dy + 14)}', stroke=PAPER, w=2) + circ(x, y, 7, PAPER) + lab(x + dx, y + dy - 22, t, FIRE, an, 23) + lab(x + dx, y + dy + 4, s, PAPER, an, 19)
    return b + lab(500, 330, f'{km(200)} up, {km(round(WAY[-1][2], -1))} sideways', INK, size=22) + lab(500, 362, 'Everything to one scale', INK, size=17)


def tall5():
    b, (a, n, z) = step5(500, 560, .265, 250, 260, 'k5t')
    for (x, y), t, s, dx, dy, an in ((a, clock(MARK['empty'][0]), 'First stage empty', -52, -76, 'start'), (z, clock(WAY[-1][0]), 'In orbit', 26, -76, 'end')):
        b += path(f'M{f(x)} {f(y)} V{f(y + dy + 14)}', stroke=PAPER, w=2) + circ(x, y, 6, PAPER) + lab(x + dx, y + dy - 22, t, FIRE, an, 21) + lab(x + dx, y + dy + 4, s, PAPER, an, 17)
    return b + lab(250, 420, f'{km(200)} up', INK, size=21) + lab(250, 450, f'{km(round(WAY[-1][2], -1))} sideways', INK, size=21) + lab(250, 484, 'Everything to one scale', INK, size=16)


def step6(w=1000, h=440, x=110, y=120, u=.084, p='k6w', s=20):
    """What the speed was spent on."""
    b = bg('k6' + str(h), '#050B18', '#1C3354', w, h) + stars(80, w, h, 86) + path(f'M0 {h} V{h - 34} Q{w / 2} {h - 96} {w} {h - 34} V{h} Z', '#4F86B8', None)
    v, n = O['v2'], O['need']
    return b + lab(x, y - 16, 'Speed in orbit', UP, 'start', s) + bar(x, y, v * u, 50, UP) + lab(x + 16, y + 34, f'{v / 1e3:.1f} km/s', INK, 'start', 25) + bar(x + v * u, y, (n - v) * u, 50, '#FF9A8A')


def wide6():
    b, x = step6(), 110 + O['v2'] * .084
    e = 110 + O['need'] * .084
    b += path(f'M{f(x + 4)} 188 V200 H{f(e)} V188 M{f((x + e) / 2)} 200 V212', stroke='#FF9A8A', w=2.5) + lab(e, 236, 'Spent on the climb, the air', '#FF9A8A', 'end', 20) + lab(e, 262, 'and turning', '#FF9A8A', 'end', 20) + lab(e, 104, f'{O["need"] / 1e3:.1f} km/s', PAPER, 'end', 22)
    return b + f'<g transform="translate(300 300)"><g class="fly">{sat(1.8)}</g></g>' + lab(376, 306, 'Engine off. Everything floats.', PAPER, 'start', 21)


def tall6():
    b, e = step6(500, 560, 30, 110, .047, 'k6t', 18), 30 + O['need'] * .047
    b += lab(e, 200, 'Spent on the climb, the air', '#FF9A8A', 'end', 18) + lab(e, 224, 'and turning', '#FF9A8A', 'end', 18) + lab(e, 94, f'{O["need"] / 1e3:.1f} km/s', PAPER, 'end', 20)
    return b + f'<g transform="translate(250 330)">{sat(2)}</g>' + lab(250, 410, 'Engine off. Everything floats.', PAPER, size=20)


if __name__ == '__main__':
    W, T = [x() for x in (wide1, wide2, wide3, wide4, wide5, wide6)], [x() for x in (tall1, tall2, tall3, tall4, tall5, tall6)]
    publish_lesson('climb', [lambda x=x: x for x in W], [lambda x=x: x for x in T], ''.join(mo.css))
