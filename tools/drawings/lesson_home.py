"""The lesson "Coming home" (id home)."""
from backkit import *

A, Q, M = B['lean'], B['plain'], Motion('home')
RED, BLUE, AIR = '#FF9A6B', '#8FC4FF', '#5FA8DC'
KMS = lambda v: f'{v / 1e3:.1f} km/s'


def ground(cx, cy, r, p, a=26):
    return circ(cx, cy, r + a, AIR, None, extra='opacity=".28"') + circ(cx, cy, r + a * .5, AIR, None, extra='opacity=".3"') + earth(cx, cy, r, p, 0)


def step1():
    return (night('a1', 1000, 440, 5) + ground(500, 1190, 830, 'a1') + pod(250, 190, 17, -90, True, 9) + side_arrow(136, 520, 760, UP, 14) + lab(640, 108, 'It flies this way: ' + KMS(B['v4']), UP, size=21)
            + side_arrow(224, 700, 580, GAS, 12) + lab(640, 264, f'The engine takes away {A["dv"]:.0f} m/s', GAS, size=21))


def tall1():
    return (night('b1', 500, 560, 5) + ground(250, 1250, 760, 'b1') + pod(200, 240, 15, -90, True, 8) + side_arrow(120, 150, 350, UP, 13) + lab(250, 92, 'It flies this way: ' + KMS(B['v4']), UP, size=20)
            + side_arrow(330, 330, 200, GAS, 12) + lab(250, 372, 'The engine takes away', GAS, size=20) + lab(250, 398, f'{A["dv"]:.0f} m/s', GAS, size=20))


def round_(w, h, cx, cy, r, p, tx, ty, tall=False):
    a = r * 1.27
    b = night(p, w, h, 11) + ground(cx, cy, r, p, r * .1) + ring(cx, cy, a, 0, 0, '#6F8199', 2, DASH)
    # half an ellipse from the orbit down to the top of the air, on the other side of the Earth
    lo, e = r * 1.05, (a - r * 1.05) / (a + r * 1.05)
    b += arc(cx, cy, (a + lo) / 2, e, 90, .5, 1, UP, 4)
    b += M.mover(dot(GAS, 8), cx, cy, (a + lo) / 2, e, 90, 6, .7, .5, 1)
    b += circ(cx - a, cy, 7, RED) + circ(cx + lo, cy, 7, BLUE)
    return b


def step2():
    return round_(1000, 440, 500, 226, 150, 'a2', 0, 0) + lab(290, 220, 'Brake here', RED, 'end', 21) + lab(290, 248, 'for 101 seconds', PAPER, 'end', 17) + lab(704, 220, 'Down here', BLUE, 'start', 21) + lab(704, 248, 'it meets the air', PAPER, 'start', 17)


def tall2():
    return round_(500, 560, 250, 270, 140, 'b2', 0, 0) + lab(24, 60, 'Brake here', RED, 'start', 20) + lab(24, 84, 'for 101 seconds', PAPER, 'start', 17) + path('M70 96 V252', stroke=RED, w=1.5) + lab(476, 470, 'Down here', BLUE, 'end', 20) + lab(476, 496, 'it meets the air', PAPER, 'end', 17) + path('M400 446 V282', stroke=BLUE, w=1.5)


def ways(w, h, p, y0, tall):
    """The Earth's edge, the air above it and three ways in."""
    b = night(p, w, h, 17) + rect(0, y0 - 90, w, 100, AIR, None, extra='opacity=".22"') + rect(0, y0 - 45, w, 55, AIR, None, extra='opacity=".3"') + rect(0, y0, w, h - y0, '#2F6A9C', None)
    x = 40 if tall else 90
    e = w - 30
    flat = path(f'M{x} {y0 - 190} Q{f(w * .5)} {f(y0 - 25)} {e} {f(y0 - 150)}', stroke=BLUE, w=4, extra='stroke-dasharray="10 8"')
    good = path(f'M{x} {y0 - 190} Q{f(w * .42)} {f(y0 - 62)} {f(w * .6)} {f(y0 - 45)} Q{f(w * .72)} {f(y0 - 34)} {f(w * .75)} {y0}', stroke=UP, w=5)
    steep = path(f'M{x} {y0 - 190} L{f(w * .3)} {y0}', stroke=RED, w=4, extra='stroke-dasharray="10 8"')
    return b + flat + good + steep


def step3():
    return ways(1000, 440, 'a3', 330, False) + lab(300, 366, 'Too steep', RED, size=21) + lab(300, 394, 'too hard, too hot', PAPER, size=17) + lab(750, 366, 'Just right', UP, size=21) + lab(750, 394, 'long and gentle', PAPER, size=17) + lab(850, 152, 'Too flat', BLUE, size=21) + lab(850, 126, 'out of the air again', PAPER, size=17)


def tall3():
    return ways(500, 560, 'b3', 400, True) + lab(136, 440, 'Too steep', RED, size=20) + lab(136, 466, 'too hard, too hot', PAPER, size=17) + lab(376, 440, 'Just right', UP, size=20) + lab(376, 466, 'long and gentle', PAPER, size=17) + lab(380, 212, 'Too flat', BLUE, size=20) + lab(380, 186, 'out of the air again', PAPER, size=17)


def hot(cx, cy, k, p, turn=0):
    """The capsule in the hot air, falling to the left and down."""
    o = f'<defs><radialGradient id="{p}g"><stop offset="0" stop-color="#FFE9B0"/><stop offset=".45" stop-color="#FF9A4A" stop-opacity=".85"/><stop offset="1" stop-color="#FF5A2A" stop-opacity="0"/></radialGradient></defs>'
    o += f'<g class="pl"><ellipse cx="0" cy="{f(-.4 * k)}" rx="{f(3.5 * k)}" ry="{f(2.6 * k)}" fill="url(#{p}g)"/></g>'
    for d in (-1, 1):
        for i, q in enumerate((2.3, 2.9, 3.5)):
            o += path(f'M{f(d * q * k)} {f(-.4 * k)} Q{f(d * (q + .7) * k)} {f(-3 * k)} {f(d * (q - .1 * i) * k)} {f(-7 * k)}', stroke=('#FFC56B', '#FF9A4A', '#FF7A3A')[i], w=3, extra='class="run" stroke-dasharray="14 8" opacity=".85"')
    o += path(f'M{f(-3 * k)} {f(-.1 * k)} Q0 {f(1.9 * k)} {f(3 * k)} {f(-.1 * k)}', stroke='#FFF3D0', w=5, extra='class="pl"')
    return f'<g transform="translate({f(cx)} {f(cy)}) rotate({turn})">{o}{pod(0, 0, k, 0, glow=True)}</g>'


def step4():
    b = night('a4', 1000, 440, 23, '#0B1730', '#3A2A3E') + hot(340, 270, 34, 'a4', 62)
    return b + lab(660, 120, 'A cushion of hot air', RED, 'start', 21) + lab(660, 150, 'It glows, and stays in front', PAPER, 'start', 17) + lab(660, 262, 'Heat shield', '#FFC56B', 'start', 21) + lab(660, 292, 'on Soyuz up to 1,600 °C', PAPER, 'start', 17) + lab(660, 322, 'on ours about 1,250 °C', PAPER, 'start', 17)


def tall4():
    b = night('b4', 500, 560, 23, '#0B1730', '#3A2A3E') + hot(230, 230, 30, 'b4', 62)
    return b + lab(250, 400, 'A cushion of hot air', RED, size=21) + lab(250, 426, 'It glows, and stays in front', PAPER, size=17) + lab(250, 476, 'Heat shield', '#FFC56B', size=21) + lab(250, 502, 'on Soyuz up to 1,600 °C', PAPER, size=17)


def lean(cx, cy, k, p, on):
    """Falling to the right: with its base square to the wind, or leaning, so that the air also lifts it."""
    o = ''.join(path(f'M{f(cx + 5.4 * k)} {f(cy + y * k)} H{f(cx + 3 * k)}', stroke=BLUE, w=3, extra='class="run" stroke-dasharray="10 8"') for y in (-1.6, 0, 1.6))
    o += pod(cx + .9 * k, cy, k, -90 + (20 if on else 0), glow=True)
    return o + (arrow(cx - 1 * k, cy - 2 * k, cy - 5 * k, UP, 13) if on else '')


def bars(x, y, h, w):
    o = ''
    for i, (g, c) in enumerate(((A['g'], UP), (Q['g'], RED))):
        o += f'<g class="grow">{rect(x + i * w * 1.6, y - g * h, w, g * h, c, INK, 2, 4)}</g>' + lab(x + i * w * 1.6 + w / 2, y - g * h - 12, f'{g:.1f} g', c, size=21)
    return o


def step5():
    b = night('a5', 1000, 440, 29) + lean(190, 180, 17, 'a5', True) + lean(470, 180, 17, 'a5b', False)
    return b + lab(200, 300, 'It leans, and glides', UP, size=20) + lab(490, 300, 'It just falls', RED, size=20) + lab(345, 370, 'At its hardest the air pushes', PAPER, size=18) + lab(345, 396, 'as many times the weight as shown', PAPER, size=18) + bars(700, 360, 34, 80) + lab(740, 392, 'leaning', UP, size=18) + lab(868, 392, 'falling', RED, size=18)


def tall5():
    b = night('b5', 500, 560, 29) + lean(110, 150, 13, 'b5', True) + lean(350, 150, 13, 'b5b', False)
    return b + lab(124, 236, 'It leans, and glides', UP, size=18) + lab(374, 236, 'It just falls', RED, size=18) + bars(144, 510, 26, 80) + lab(184, 540, 'leaning', UP, size=17) + lab(312, 540, 'falling', RED, size=17)


def step6():
    b = bg('a6', '#5E93C4', '#BFD9EA') + rect(0, 392, 1000, 48, '#2F6A9C', None)
    b += pod(180, 120, 12) + f'<g>{path("M176 80 L150 40 M184 80 L210 40", stroke=INK, w=1.2)}{canopy(150, 42, 15)}{canopy(210, 42, 15)}</g>' + chutes(490, 250, 40, 60, 10) + chutes(800, 398, 52, 80, 11)
    b += path('M0 392 H1000 V440 H0 Z', '#2F6A9C', None, extra='opacity=".85"')
    return b + lab(180, 168, '8 km up', INK, size=21) + lab(180, 194, f'{A["open"] * 3.6:.0f} km/h: small ones', INK, size=17) + lab(490, 292, '3 km up', INK, size=21) + lab(490, 318, 'three large ones', INK, size=17) + lab(800, 424, f'{A["v"] * 3.6:.0f} km/h at the sea', PAPER, size=20)


def tall6():
    b = bg('b6', '#5E93C4', '#BFD9EA', 500, 560) + pod(110, 110, 11) + path('M106 74 L82 36 M114 74 L138 36', stroke=INK, w=1.2) + canopy(82, 38, 14) + canopy(138, 38, 14) + chutes(350, 220, 38, 54, 9) + chutes(180, 486, 50, 78, 11) + rect(0, 482, 500, 78, '#2F6A9C', None)
    return b + lab(110, 150, '8 km up', INK, size=20) + lab(110, 176, f'{A["open"] * 3.6:.0f} km/h: small ones', INK, size=17) + lab(360, 256, '3 km up', INK, size=20) + lab(360, 282, 'three large ones', INK, size=17) + lab(250, 528, f'{A["v"] * 3.6:.0f} km/h at the sea', PAPER, size=20)


if __name__ == '__main__':
    w, t = [fn() for fn in (step1, step2, step3, step4, step5, step6)], [fn() for fn in (tall1, tall2, tall3, tall4, tall5, tall6)]
    publish_lesson('home', [lambda x=x: x for x in w], [lambda x=x: x for x in t], ''.join(M.css))
