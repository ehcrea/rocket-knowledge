"""The lesson "Meeting and docking" (id dock). The numbers (D) are those of the exercise, tools/game/back.js."""
from backkit import *

D = json.loads(subprocess.run(['node', '-e', '''const fs = require('fs'), rd = (f) => fs.readFileSync(process.argv[1] + '/tools/' + f, 'utf8'), [P, A, K] = new Function(rd('phys.js') + rd('game/ascent.js') + rd('game/back.js') + ';return [PHYS, ASCENT, BACK]')();
const h = P.hop(K.DOCK.low, K.DOCK.h), v = (Math.sqrt(P.MU / (P.RE + K.DOCK.low) ** 3) - K.TN) * K.TR, way = []; for (let s = 0; s <= 1900; s += 50) { const q = K.drift({ x: -1000, y: 0, vx: 1, vy: 0 }, s); way.push([q.x, q.y]); }
console.log(JSON.stringify({ lead: K.LEAD / 1e3, half: K.HALF / 60, gain: v, push: h.first, way, turn: K.drift({ x: -1000, y: 0, vx: 1, vy: 0 }, 2 * Math.PI / K.TN).x }));''', ROOT], capture_output=True, text=True, check=True).stdout)
M = Motion('dock')
RED, BLUE, AIR = '#FF9A6B', '#8FC4FF', '#5FA8DC'
assert round(D['lead']) == 47 and round(D['half']) == 46 and round(D['gain']) == 34 and round(D['turn'] / 1e3, 1) == -17.6 and 5.6 < D['push'] < 5.75


def iss(x, y, k, turn=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(turn)})">{station(k)}</g>'


def off(cx, cy, k, p):
    """One push straight at the station, seen from the station (k points per km): the way it really goes."""
    pts = [(cx + x / 1e3 * k, cy - y / 1e3 * k) for x, y in D['way']]
    n = len(pts) - 1
    M.css.append(f'@@keyframes {p}w{{' + ''.join(f'{f(100 * i / n)}%{{transform:translate({f(a)}px,{f(b)}px)}}' for i, (a, b) in enumerate(pts)) + f'}}~ .{p}w{{animation:{p}w 7s linear infinite}}')
    a, b = pts[14]
    return path('M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in pts), stroke=RED, w=3, extra='stroke-dasharray="7 7"') + iss(cx, cy, .9) + path(f'M{f(cx - k)} {f(cy + 26)} H{f(cx)} M{f(cx - k)} {f(cy + 19)} v14 M{f(cx)} {f(cy + 19)} v14', stroke=PAPER, w=1.6) + lab(cx - k / 2, cy + 50, '1 km', PAPER, size=17) + f'<g class="{p}w" style="transform:translate({f(a)}px,{f(b)}px)">{pod(0, 0, 5, 90, True)}</g>'


def step1():
    return night('a1', 1000, 440, 5) + off(770, 336, 110, 'a') + lab(290, 96, 'It pushes towards the station', RED, size=21) + lab(290, 124, 'and flies up and away', PAPER, size=18) + side_arrow(420, 560, 900, UP, 9) + lab(540, 426, 'Both fly this way', UP, 'end', 17)


def tall1():
    return night('b1', 500, 560, 5) + off(400, 420, 92, 'b') + lab(250, 60, 'It pushes towards the station', RED, size=20) + lab(250, 86, 'and flies up and away', PAPER, size=17) + side_arrow(510, 230, 460, UP, 9) + lab(210, 516, 'Both fly this way', UP, 'end', 16)


def two(w, h, cx, cy, r, p):
    lo, hi = r * 1.2, r * 1.42
    b = night(p, w, h, 11) + ground(cx, cy, r, p, r * .07) + ring(cx, cy, lo, 0, 0, ORANGE, 2, DASH) + ring(cx, cy, hi, 0, 0, UP, 2, DASH)
    b += M.mover(station(.62), cx, cy, hi, 0, 0, 14, .12, .12, 1.12) + M.mover(dot(ORANGE, 9), cx, cy, lo, 0, 0, 14, .02, -.02, 1.12)
    return b


def ground(cx, cy, r, p, a=26):
    return circ(cx, cy, r + a, AIR, None, extra='opacity=".28"') + earth(cx, cy, r, p, 0)


def step2():
    return two(1000, 440, 300, 222, 140, 'a2') + lab(560, 130, 'High: 7,673 m/s', UP, 'start', 22) + lab(560, 160, 'and the longer way round', PAPER, 'start', 18) + lab(560, 256, 'Low: 7,684 m/s', ORANGE, 'start', 22) + lab(560, 286, 'and the shorter way round', PAPER, 'start', 18) + lab(560, 360, f'It gains {D["gain"]:.0f} m every second', PAPER, 'start', 20)


def tall2():
    return two(500, 560, 250, 214, 134, 'b2') + lab(250, 446, 'High: 7,673 m/s', UP, size=20) + lab(250, 478, 'Low: 7,684 m/s', ORANGE, size=20) + lab(250, 516, f'It gains {D["gain"]:.0f} m every second', PAPER, size=18)


def hop(w, h, cx, cy, r, p, second):
    """From the low ring to the high one, half a turn. The first push is on the right, the meeting on the left."""
    lo, hi = r * 1.18, r * 1.5
    a, e = (lo + hi) / 2, (hi - lo) / (hi + lo)
    b = night(p, w, h, 19) + ground(cx, cy, r, p, r * .07) + ring(cx, cy, lo, 0, 0, ORANGE, 1.6, DASH) + ring(cx, cy, hi, 0, 0, UP, 1.6, DASH) + arc(cx, cy, a, e, 90, 0, .5, ORANGE, 4)
    if second:
        return b + iss(cx - hi, cy, .62, 90) + pod(cx - hi, cy + 60, 5, 0, True, 2) + circ(cx - hi, cy + 34, 0, UP, None)
    x, y = cx + hi * math.cos(.26), cy + hi * math.sin(.26)
    return b + M.mover(dot(ORANGE, 9), cx, cy, a, e, 90, 7, .2, 0, .5) + M.mover(station(.62), cx, cy, hi, 0, 90, 7, .24, .06, .5) + circ(cx + lo, cy, 6, RED) + circ(cx - hi, cy, 11, 'none', UP, 3)


def step3():
    return hop(1000, 440, 300, 222, 130, 'a3', False) + lab(560, 130, 'First push', RED, 'start', 22) + lab(560, 160, f'when the station is {D["lead"]:.0f} km ahead', PAPER, 'start', 18) + lab(560, 256, 'Meeting point', UP, 'start', 22) + lab(560, 286, f'half a turn later, after {D["half"]:.0f} minutes', PAPER, 'start', 18)


def tall3():
    return hop(500, 560, 250, 216, 126, 'b3', False) + lab(250, 446, 'First push', RED, size=20) + lab(250, 472, f'when the station is {D["lead"]:.0f} km ahead', PAPER, size=17) + lab(250, 512, 'Meeting point', UP, size=20) + lab(250, 538, f'half a turn later, after {D["half"]:.0f} minutes', PAPER, size=17)


def step4():
    return hop(1000, 440, 300, 222, 130, 'a4', True) + lab(560, 130, 'Just as high', UP, 'start', 22) + lab(560, 160, f'but {D["push"]:.1f} m/s too slow to stay', PAPER, 'start', 18) + lab(560, 256, 'Second push', RED, 'start', 22) + lab(560, 286, 'now both are equally fast', PAPER, 'start', 18)


def tall4():
    return hop(500, 560, 250, 216, 126, 'b4', True) + lab(250, 446, 'Just as high', UP, size=20) + lab(250, 472, f'but {D["push"]:.1f} m/s too slow to stay', PAPER, size=17) + lab(250, 512, 'Second push', RED, size=20) + lab(250, 538, 'now both are equally fast', PAPER, size=17)


def rear(x, y, k, p):
    """The rear end of the station, its port on the left at x."""
    b = path(f'M{f(x + 3.2 * k)} {f(y - 2.05 * k)} V{f(y - 9 * k)} H{f(x + 6.4 * k)} V{f(y - 2.05 * k)} Z M{f(x + 3.2 * k)} {f(y + 2.05 * k)} V{f(y + 9 * k)} H{f(x + 6.4 * k)} V{f(y + 2.05 * k)} Z', '#2F5F8F') + path(' '.join(f'M{f(x + 3.2 * k)} {f(y + s * (2.6 + i * 1.6) * k)} h{f(3.2 * k)}' for s in (-1, 1) for i in range(4)), stroke='#A9C7E0', w=1)
    return defs(p) + b + rect(x, y - .75 * k, .9 * k, 1.5 * k, STEEL, rx=2) + path(f'M{f(x + .8 * k)} {f(y - 1.1 * k)} L{f(x + 1.4 * k)} {f(y - 2.05 * k)} H{f(x + 7.6 * k)} L{f(x + 8.4 * k)} {f(y - 1.45 * k)} H{f(x + 11 * k)} V{f(y + 1.45 * k)} H{f(x + 8.4 * k)} L{f(x + 7.6 * k)} {f(y + 2.05 * k)} H{f(x + 1.4 * k)} L{f(x + .8 * k)} {f(y + 1.1 * k)} Z', f'url(#{p}wh)')


def last(w, h, p, x, y, k, start):
    b = night(p, w, h, 23) + path(f'M{f(start - 40)} {f(y - 3.4 * k)} L{f(x)} {f(y - .5 * k)} V{f(y + .5 * k)} L{f(start - 40)} {f(y + 3.4 * k)} Z', UP, None, extra='opacity=".14"') + path(f'M{f(start - 40)} {f(y)} H{f(x)}', stroke=UP, w=3, extra='stroke-dasharray="10 8"') + rear(x, y, k, p)
    M.css.append(f'@@keyframes {p}n{{0%{{transform:translate({f(start)}px,{f(y)}px)}}45%{{transform:translate({f(x - 9 * k)}px,{f(y)}px)}}85%,100%{{transform:translate({f(x - 3.4 * k)}px,{f(y)}px)}}}}~ .{p}n{{animation:{p}n 8s linear infinite}}')
    return b + f'<g class="{p}n" style="transform:translate({f(x - 9 * k)}px,{f(y)}px)">{pod(0, 0, k, 90, True)}</g>'


def step5():
    b = last(1000, 440, 'a5', 700, 176, 17, 190)
    return b + lab(190, 366, '100 m away', PAPER, size=18) + lab(190, 396, '2 m/s', UP, size=22) + lab(430, 366, '10 m away', PAPER, size=18) + lab(430, 396, '0.5 m/s', UP, size=22) + lab(680, 366, 'At the port', PAPER, 'end', 18) + lab(680, 396, '0.2 m/s', UP, 'end', 22)


def tall5():
    b = last(500, 560, 'b5', 360, 200, 13, 90)
    return b + lab(90, 380, '100 m away', PAPER, size=17) + lab(90, 408, '2 m/s', UP, size=20) + lab(250, 380, '10 m away', PAPER, size=17) + lab(250, 408, '0.5 m/s', UP, size=20) + lab(410, 380, 'At the port', PAPER, size=17) + lab(410, 408, '0.2 m/s', UP, size=20)


def rings(w, h, p, cx, cy, k):
    """Both rings cut open: hooks hold them together, a seal keeps the air in."""
    b = night(p, w, h, 29)
    for s, c in ((-1, WHITE), (1, '#C9CFD2')):
        for q in (-1, 1):
            b += path(f'M{f(cx + s * 1)} {f(cy + q * 3 * k)} H{f(cx + s * 7 * k)} V{f(cy + q * 4.2 * k)} H{f(cx + s * 1)} Z', c) + path(f'M{f(cx + s * 1)} {f(cy + q * 2.7 * k)} H{f(cx + s * 1.3 * k)} V{f(cy + q * 5 * k)} H{f(cx + s * 1)} Z', STEEL)
    b += rect(cx - 7 * k, cy - 3 * k, 14 * k, 6 * k, '#27435A', None)
    for q in (-1, 1):
        b += circ(cx, cy + q * 3.1 * k, .22 * k, RED) + f'<g class="pl">{path(f"M{f(cx - 1.7 * k)} {f(cy + q * 4.6 * k)} V{f(cy + q * 5.5 * k)} H{f(cx + 1.7 * k)} V{f(cy + q * 4.6 * k)}", stroke=UP, w=6, extra="stroke-linejoin=round")}</g>'
    return b + swim(cx + .6 * k, cy, 4.6 * k)


def swim(x, y, h, c=ORANGE, turn=80):
    """Somebody floating; x, y the middle."""
    k = h / 100
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({turn}) scale({k:.3f})">' + path('M-5 14 L-9 36 L-4 56 M5 14 L11 34 L18 52', stroke='#5E7686', w=11, extra='stroke-linecap="round" stroke-linejoin="round"') + path('M-8 -20 L-24 -40 M8 -20 L26 -8', stroke=c, w=8, extra='stroke-linecap="round"') + path('M0 -20 V12', stroke=c, w=23, extra='stroke-linecap="round"') + circ(0, -42, 10, '#EBC6A0') + '</g>')


def step6():
    return rings(1000, 440, 'a6', 470, 220, 30) + lab(180, 62, 'Spacecraft', PAPER, size=20) + lab(760, 62, 'Station', PAPER, size=20) + lab(470, 34, 'Hooks', UP, size=20) + lab(710, 398, 'Rubber seal', RED, 'start', 20) + path('M702 392 L480 318', stroke=RED, w=1.6)


def tall6():
    return rings(500, 560, 'b6', 250, 250, 26) + lab(100, 90, 'Spacecraft', PAPER, size=18) + lab(400, 90, 'Station', PAPER, size=18) + lab(250, 78, 'Hooks', UP, size=19) + lab(250, 470, 'Rubber seal', RED, size=19) + path('M250 450 V338', stroke=RED, w=1.6)


if __name__ == '__main__':
    w, t = [fn() for fn in (step1, step2, step3, step4, step5, step6)], [fn() for fn in (tall1, tall2, tall3, tall4, tall5, tall6)]
    publish_lesson('dock', [lambda x=x: x for x in w], [lambda x=x: x for x in t], ''.join(M.css))
