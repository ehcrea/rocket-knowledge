"""The lesson "Living in space" (id living)."""
from lesson_dock import *

M2 = Motion('living')
SKIN, WATER, ROOM = '#EBC6A0', '#4F9BD0', '#27435A'


def room(x, y, w, h):
    """A module of the station, cut open."""
    b = rect(x - 14, y - 14, w + 28, h + 28, '#E3E1D8', INK, 2, 26) + rect(x, y, w, h, ROOM, INK, 1.5, 14)
    n = round(w / 70)
    return b + ''.join(rect(x + 8 + i * (w - 16) / n, q, (w - 16) / n - 5, 20, ('#8FA9B8', '#DDE5E8', '#C9D8C8')[(i + j) % 3], INK, .8, 3) for j, q in enumerate((y + 7, y + h - 27)) for i in range(n))


def drift_(icon, x, y, n, dx, dy, turn=0):
    M2.css.append(f'@@keyframes fl{n}{{50%{{transform:translate({dx}px,{dy}px) rotate({turn}deg)}}}}~ .fl{n}{{animation:fl{n} 7s ease-in-out infinite}}')
    return f'<g transform="translate({f(x)} {f(y)})"><g class="fl{n}">{icon}</g></g>'


def apple(r=11):
    return circ(0, 0, r, '#D9483B', INK, 1.4) + path(f'M0 {-r} q2 -7 7 -9', stroke='#5C4A2A', w=2.4) + path(f'M2 {-r - 3} q9 -7 13 1 q-7 5 -13 -1', '#6FA36A', INK, .8)


def step1():
    b = night('a1', 1000, 440, 5) + ground(500, 1270, 900, 'a1') + room(230, 70, 540, 200)
    return b + drift_(swim(0, 0, 120, ORANGE, 62), 420, 168, 1, 16, -9, 6) + drift_(apple(), 580, 150, 2, -12, 12, 50) + drift_(rect(-26, -16, 52, 32, '#16242F', PAPER, 1.5, 3) + rect(-21, -11, 42, 22, '#7FD0F0', None), 680, 176, 3, 8, 10, -8) + ''.join(f'<g transform="translate({x} 0) scale(1 -1)">{arrow(0, -304, -362, DOWN, 11)}</g>' for x in (290, 500, 710)) + lab(500, 408, 'Everything falls together', PAPER, size=20)


def tall1():
    b = night('b1', 500, 560, 5) + ground(250, 1290, 800, 'b1') + room(50, 110, 400, 200)
    return b + drift_(swim(0, 0, 116, ORANGE, 62), 180, 206, 4, 14, -8, 6) + drift_(apple(), 300, 190, 5, -10, 12, 50) + drift_(rect(-26, -16, 52, 32, '#16242F', PAPER, 1.5, 3) + rect(-21, -11, 42, 22, '#7FD0F0', None), 380, 216, 6, 8, 10, -8) + ''.join(f'<g transform="translate({x} 0) scale(1 -1)">{arrow(0, -344, -410, DOWN, 11)}</g>' for x in (110, 250, 390)) + lab(250, 466, 'Everything falls together', PAPER, size=20)


def day(w, h, cx, cy, r, p):
    a = r * 1.2
    b = night(p, w, h, 11) + ''.join(path(f'M{f(cx - r * 2.05)} {f(cy + d * r)} H{f(cx - r * 1.5)}', stroke='#FFD98A', w=4, extra='class="run" stroke-dasharray="14 8"') for d in (-.8, -.27, .27, .8))
    b += rect(cx, cy - r, w - cx, 2 * r, '#050A14', None, extra='opacity=".62"') + ground(cx, cy, r, p, r * .05) + path(f'M{f(cx)} {f(cy - r)} A{f(r)} {f(r)} 0 0 1 {f(cx)} {f(cy + r)} Z', '#050A14', None, extra='opacity=".6"')
    b += ring(cx, cy, a, 0, 0, '#FFD98A', 2, DASH)
    s = math.asin(1 / 1.2)
    y = a * math.sin(s)
    b += path(f'M{f(cx + a * math.cos(s))} {f(cy - y)} A{f(a)} {f(a)} 0 0 1 {f(cx + a * math.cos(s))} {f(cy + y)}', stroke='#7FB2FF', w=5)
    return b + M2.mover(station(.62), cx, cy, a, 0, 0, 12, .8)


def step2():
    return day(1000, 440, 360, 220, 150, 'a2') + lab(660, 130, 'In the Earth’s shadow', '#7FB2FF', 'start', 21) + lab(660, 160, '36 minutes of night', PAPER, 'start', 18) + lab(660, 256, 'Once around', '#FFD98A', 'start', 21) + lab(660, 286, '92 minutes', PAPER, 'start', 18) + lab(660, 316, 'about 16 times a day', PAPER, 'start', 18)


def tall2():
    return day(500, 560, 250, 210, 130, 'b2') + lab(250, 420, 'In the Earth’s shadow', '#7FB2FF', size=20) + lab(250, 446, '36 minutes of night', PAPER, size=17) + lab(250, 490, 'Once around', '#FFD98A', size=20) + lab(250, 516, '92 minutes, about 16 times a day', PAPER, size=17)


def drop(x, y, r, c=WATER):
    return path(f'M{f(x)} {f(y - 1.5 * r)} C{f(x + .5 * r)} {f(y - .7 * r)} {f(x + r)} {f(y - .3 * r)} {f(x + r)} {f(y + .2 * r)} A{f(r)} {f(r)} 0 0 1 {f(x - r)} {f(y + .2 * r)} C{f(x - r)} {f(y - .3 * r)} {f(x - .5 * r)} {f(y - .7 * r)} {f(x)} {f(y - 1.5 * r)} Z', c, INK, 1.6)


def loop(w, h, p, cx, cy, rx, ry, k):
    b = night(p, w, h, 17, '#12263A', '#1D3A52')
    b += pipe(f'M{f(cx - rx)} {f(cy - 30 * k)} C{f(cx - rx)} {f(cy - ry)} {f(cx + rx)} {f(cy - ry)} {f(cx + rx)} {f(cy - 40 * k)}', '#C9A23A', 12) + pipe(f'M{f(cx + rx)} {f(cy + 50 * k)} C{f(cx + rx)} {f(cy + ry)} {f(cx - rx)} {f(cy + ry)} {f(cx - rx)} {f(cy + 40 * k)}', WATER, 12)
    b += swim(cx - rx, cy, 110 * k, ORANGE, 8)
    b += rect(cx + rx - 62 * k, cy - 52 * k, 124 * k, 104 * k, '#C9CFD2', INK, 2, 10) + wheel(cx + rx - 26 * k, cy, 26 * k, '#8FA9B8') + wheel(cx + rx + 30 * k, cy + 8 * k, 18 * k, '#8FA9B8')
    return b


def step3():
    return loop(1000, 440, 'a3', 500, 224, 280, 180, 1.05) + lab(500, 50, 'Sweat, breath and urine', '#F0C96B', size=21) + lab(500, 418, 'Drinking water', '#9CD2FF', size=21) + lab(500, 218, '98%', PAPER, size=44) + lab(500, 250, 'comes back', PAPER, size=19)


def tall3():
    return loop(500, 560, 'b3', 250, 270, 160, 190, .9) + lab(250, 104, 'Sweat, breath and urine', '#F0C96B', size=19) + lab(250, 452, 'Drinking water', '#9CD2FF', size=19) + lab(250, 274, '98%', PAPER, size=36) + lab(250, 302, 'comes back', PAPER, size=17)


def runner(x, y, k):
    """Running on a treadmill, held down by straps."""
    legs = path('M0 0 L16 22 L4 44', stroke='#5E7686', w=11, extra='stroke-linecap="round" stroke-linejoin="round" class="lga"') + path('M0 0 L-6 24 L-26 34', stroke='#4C6679', w=11, extra='stroke-linecap="round" stroke-linejoin="round" class="lgb"')
    return (f'<g transform="translate({f(x)} {f(y)}) scale({k})">' + rect(-80, 52, 160, 16, STEEL, INK, 2, 8) + path('M-70 60 H70', stroke=INK, w=3, extra='class="run" stroke-dasharray="12 10"') + path('M-8 -26 L-62 52 M10 -26 L62 52', stroke='#FFC56B', w=3.5) + legs
            + path('M0 -34 V0', stroke=ORANGE, w=24, extra='stroke-linecap="round"') + path('M-4 -36 L-22 -18 L-8 -6 M4 -36 L22 -22 L32 -38', stroke=ORANGE, w=8, extra='stroke-linecap="round" stroke-linejoin="round"') + circ(3, -62, 12, SKIN) + '</g>')


def bone(x, y, h, c, hollow):
    """The end of a bone, cut open; hollow: how large its holes are."""
    w = h * .3
    b = path(f'M{f(x - w * .5)} {f(y + h * .5)} V{f(y - h * .12)} C{f(x - w * 1.25)} {f(y - h * .2)} {f(x - w * 1.1)} {f(y - h * .52)} {f(x - w * .3)} {f(y - h * .47)} Q{f(x)} {f(y - h * .4)} {f(x + w * .3)} {f(y - h * .47)} C{f(x + w * 1.1)} {f(y - h * .52)} {f(x + w * 1.25)} {f(y - h * .2)} {f(x + w * .5)} {f(y - h * .12)} V{f(y + h * .5)} Z', c, INK, 2)
    return b + ''.join(circ(x + dx * w, y + dy * h, hollow * w * (1 + .2 * ((i * 7) % 3)), '#A88B62', None) for i, (dx, dy) in enumerate(((-.6, -.33), (-.25, -.28), (.15, -.31), (.55, -.35), (-.4, -.2), (0, -.18), (.42, -.22), (-.2, -.07), (.2, -.05), (0, .05), (-.24, .14), (.22, .17), (0, .27), (-.2, .36), (.2, .38))))


def step4():
    return night('a4', 1000, 440, 19, '#12263A', '#1D3A52') + bone(150, 200, 230, '#F1E9D2', .05) + bone(340, 200, 230, '#F1E9D2', .105) + lab(150, 356, 'Strong bone', UP, size=20) + lab(340, 356, 'Bone without work', RED, size=20) + lab(340, 382, '1 to 1.5% lost a month', PAPER, size=17) + runner(730, 180, 1.9) + lab(730, 372, 'Two hours of training a day', UP, size=20) + lab(730, 398, 'Straps pull the runner down', '#FFC56B', size=17)


def tall4():
    return night('b4', 500, 560, 19, '#12263A', '#1D3A52') + bone(120, 130, 170, '#F1E9D2', .05) + bone(360, 130, 170, '#F1E9D2', .105) + lab(120, 244, 'Strong bone', UP, size=18) + lab(360, 244, 'Bone without work', RED, size=18) + lab(360, 268, '1 to 1.5% lost a month', PAPER, size=16) + runner(250, 400, 1.4) + lab(250, 524, 'Two hours of training a day', UP, size=19)


def cabin(x, y, w, h, k=1):
    b = rect(x, y, w, h, '#3E6E94', PAPER, 2.5, 10)
    m = x + w / 2
    return b + rect(m - 34 * k, y + h * .24, 68 * k, h * .64, '#4B7F52', INK, 2, 26 * k) + path(f'M{f(m)} {f(y + h * .32)} V{f(y + h * .84)}', stroke='#DDE5E8', w=2, extra='stroke-dasharray="5 4"') + circ(m, y + h * .2, 17 * k, SKIN) + path(f'M{f(m - 9 * k)} {f(y + h * .2)} q4 4 8 0 M{f(m + 2 * k)} {f(y + h * .2)} q4 4 8 0', stroke=INK, w=1.8) + path(f'M{f(m - 34 * k)} {f(y + h * .4)} H{f(x)} M{f(m + 34 * k)} {f(y + h * .4)} H{f(x + w)}', stroke='#FFC56B', w=3)


def plant(x, y, k):
    return f'<g transform="translate({f(x)} {f(y)}) scale({k})">' + rect(-60, 0, 120, 26, STEEL, INK, 2, 5) + ''.join(path(f'M{a} 0 q-14 -20 -4 -40 q16 14 4 40 M{a} 0 q16 -14 24 -30 q4 22 -24 30', '#6FA36A', INK, 1.2) for a in (-38, 0, 34)) + rect(-60, -78, 120, 9, '#E58BD0', INK, 1.5, 3) + '</g>'


def step5():
    b = night('a5', 1000, 440, 31, '#12263A', '#1D3A52') + cabin(110, 60, 190, 280) + plant(500, 250, 1.35) + drift_(swim(0, 0, 150, '#8FC4FF', 24), 800, 196, 7, -8, 10, 5) + rect(850, 70, 70, 260, '#C9CFD2', INK, 2, 8) + ''.join(rect(860, 82 + i * 62, 50, 48, c, INK, 1.2, 4) for i, c in enumerate(('#8FA9B8', '#7FD0F0', '#8FA9B8', '#C9D8C8')))
    return b + lab(205, 384, 'Sleeping bag on the wall', PAPER, size=19) + lab(500, 384, 'Salad from space', UP, size=19) + lab(800, 384, 'Experiments', '#8FC4FF', size=19)


def tall5():
    b = night('b5', 500, 560, 31, '#12263A', '#1D3A52') + cabin(40, 60, 170, 240, .9) + drift_(swim(0, 0, 130, '#8FC4FF', 24), 330, 176, 8, -8, 10, 5) + rect(384, 60, 66, 240, '#C9CFD2', INK, 2, 8) + ''.join(rect(393, 72 + i * 57, 48, 44, c, INK, 1.2, 4) for i, c in enumerate(('#8FA9B8', '#7FD0F0', '#8FA9B8', '#C9D8C8'))) + plant(250, 470, 1.15)
    return b + lab(125, 332, 'Sleeping bag', PAPER, size=18) + lab(366, 332, 'Experiments', '#8FC4FF', size=18) + lab(250, 532, 'Salad from space', UP, size=18)


def step6():
    b = bg('a6', '#6FA3D0', '#D8E7EE') + path('M0 330 Q260 306 520 326 T1000 318 V440 H0 Z', '#C2A56B', '#8D743F', 2) + pod(230, 334, 24, 12) + path('M270 246 C330 200 360 330 470 320 C520 316 560 336 610 330', stroke='#F1EFE8', w=3)
    b += path('M600 334 V276 H664 V334 M600 276 V226', stroke='#5C6B75', w=6) + f'<g transform="translate(634 268)">{path("M0 6 H34 V62", stroke="#5E7686", w=13, extra=RND)}{path("M0 -36 V4", stroke=ORANGE, w=26, extra=RND)}{circ(0, -64, 13, SKIN)}</g>' + person(740, 336, 118, '#8FC4FF') + person(560, 338, 114, '#7BD88F')
    return b + lab(840, 120, 'Weight again', INK, size=21) + lab(840, 148, 'after months without it', INK, size=17)


RND = 'stroke-linecap="round" stroke-linejoin="round"'


def tall6():
    b = bg('b6', '#6FA3D0', '#D8E7EE', 500, 560) + path('M0 400 Q130 376 260 396 T500 388 V560 H0 Z', '#C2A56B', '#8D743F', 2) + pod(130, 404, 20, 12)
    b += path('M300 408 V350 H364 V408 M300 350 V300', stroke='#5C6B75', w=6) + f'<g transform="translate(334 342)">{path("M0 6 H34 V62", stroke="#5E7686", w=13, extra=RND)}{path("M0 -36 V4", stroke=ORANGE, w=26, extra=RND)}{circ(0, -64, 13, SKIN)}</g>' + person(436, 408, 112, '#8FC4FF')
    return b + lab(250, 110, 'Weight again', INK, size=20) + lab(250, 136, 'after months without it', INK, size=17)


if __name__ == '__main__':
    M2.css.append('@@keyframes lgs{50%{transform:rotate(-38deg)}}@@keyframes lgt{50%{transform:rotate(38deg)}}~ .lga{animation:lgs .7s ease-in-out infinite}~ .lgb{animation:lgt .7s ease-in-out infinite}')
    w, t = [fn() for fn in (step1, step2, step3, step4, step5, step6)], [fn() for fn in (tall1, tall2, tall3, tall4, tall5, tall6)]
    publish_lesson('living', [lambda x=x: x for x in w], [lambda x=x: x for x in t], ''.join(M2.css))
