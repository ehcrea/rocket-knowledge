"""The lesson "Light and strong" (id light)."""
from lessonkit import *

M = json.loads(subprocess.run(['node', '-e', '''const P = new Function(require('fs').readFileSync(process.argv[1], 'utf8') + ';return PHYS')(), w = P.wall(P.WALL.p, P.ROCKET.d, P.WALL.s), dry = (mat) => P.build({ ...P.OURS, mat }).st.reduce((a, s) => a + s.dry, 0), a = dry('aluminium'), s = dry('steel'), tank = (s - a) / (P.MATS.steel - 1);
console.log(JSON.stringify({ wall: w * 1e3, can: 0.1 / 66 * P.ROCKET.d * 1e3, tank: tank / 1e3, mats: P.MATS }));''', os.path.join(ROOT, 'tools', 'phys.js')], capture_output=True, text=True, check=True).stdout)
ALU, STL, CAR = '#D5DADC', '#A9B4BA', '#5B6872'


def night(p, w, h, seed):
    return bg(p, NIGHT, NIGHT2, w, h) + stars(30, w, h, seed)


def can(cx, base, k, dent=0):
    w, h = 62 * k, 200 * k
    side = lambda s: (f'C{f(cx + s * (w - dent * 34 * k))} {f(base - h * .35)} {f(cx + s * (w - dent * 30 * k))} {f(base - h * .6)} {f(cx + s * w)} {f(base - h + 14 * k)}')
    d = f'M{f(cx + w)} {f(base - 8 * k)} {side(1)} L{f(cx + w * .84)} {f(base - h)} H{f(cx - w * .84)} L{f(cx - w)} {f(base - h + 14 * k)} C{f(cx - w + dent * 12 * k)} {f(base - h * .6)} {f(cx - w + dent * 26 * k)} {f(base - h * .35)} {f(cx - w)} {f(base - 8 * k)} L{f(cx - w * .84)} {f(base)} H{f(cx + w * .84)} Z'
    return path(d, ORANGE) + path(f'M{f(cx - w * .5)} {f(base - h + 20 * k)} V{f(base - 16 * k)}', stroke='#FFD2A8', w=8 * k, extra='opacity=".6"')


def slab(cx, top, k, t, c):
    """A piece of wall seen from its edge, t thick."""
    return rect(cx - t / 2, top, t, 120 * k, c, INK, 1.5)


def step1():
    b = night('l1', 1000, 440, 3) + can(180, 330, 1.25) + part(640, 372, 5.6, 'l1')
    return b + lab(180, 370, 'A drinks can', PAPER, size=20) + lab(180, 402, 'wall 0.1 mm', UP, size=23) + lab(720, 130, 'Our rocket', PAPER, 'start', 20) + lab(720, 164, f'wall {M["wall"]:.1f} mm', UP, 'start', 26) + lab(720, 240, 'As wide as our rocket,', PAPER, 'start', 18) + lab(720, 266, 'a can would have', PAPER, 'start', 18) + lab(720, 300, f'{M["can"]:.0f} mm', DOWN, 'start', 26) + path('M340 220 H520', stroke=PAPER, w=2, extra='stroke-dasharray="6 6" opacity=".6"')


def tall1():
    b = night('k1', 500, 560, 3) + can(110, 330, 1.05) + part(330, 350, 5.2, 'k1')
    return b + lab(110, 372, 'A drinks can', PAPER, size=19) + lab(110, 402, 'wall 0.1 mm', UP, size=21) + lab(350, 392, 'Our rocket', PAPER, size=19) + lab(350, 424, f'wall {M["wall"]:.1f} mm', UP, size=23) + lab(250, 484, 'As wide as our rocket,', PAPER, size=17) + lab(250, 508, 'a can would have', PAPER, size=17) + lab(250, 542, f'{M["can"]:.0f} mm', DOWN, size=25)


def tankup(cx, base, k, full):
    w, h = 74 * k, 210 * k
    o = (can(cx, base, 1.05 * k, 1.25).replace(ORANGE, STL).replace('#FFD2A8', '#F3F6F7') if not full else rect(cx - w, base - h, 2 * w, h, STL, INK, 2.5, 34 * k))
    if full:
        o += ''.join(side_arrow(base - h * u, cx + s * 14 * k, cx + s * 62 * k, UP, 10) for u in (.28, .5, .72) for s in (1, -1))
    y = base - (h if full else 186 * k)
    return o + rect(cx - 46 * k, y - 46 * k, 92 * k, 46 * k, '#5C6B75', INK, 2, 5) + arrow(cx, y - 96 * k, y - 52 * k, DOWN, 12)


def step2():
    b = night('l2', 1000, 440, 7) + rect(0, 352, 1000, 88, '#31415A', None) + tankup(270, 352, 1, False) + tankup(730, 352, 1, True)
    return b + lab(270, 392, 'Empty: it buckles', PAPER, size=21) + lab(730, 392, 'Under pressure: it stands firm', PAPER, size=21)


def tall2():
    b = night('k2', 500, 560, 7) + rect(0, 420, 500, 140, '#31415A', None) + tankup(130, 420, 1, False) + tankup(370, 420, 1, True)
    return b + lab(130, 460, 'Empty:', PAPER, size=20) + lab(130, 486, 'it buckles', PAPER) + lab(370, 460, 'Under pressure:', PAPER, size=20) + lab(370, 486, 'it stands firm', PAPER)


def plate(x, y, k, ribs):
    """A plate lying at a slant, solid or with pockets cut out."""
    P = lambda u, v, z=0: (x + (u * 200 + v * 90) * k, y + (-v * 90 - z * 26) * k)
    poly = lambda q, c: path('M' + ' L'.join(f'{f(a)} {f(b)}' for a, b in q) + ' Z', c, INK, 1.3)
    o = poly([P(0, 0), P(1.4, 0), P(1.4, 0, 1), P(0, 0, 1)], '#8E9BA2') + poly([P(1.4, 0), P(1.4, 1.5), P(1.4, 1.5, 1), P(1.4, 0, 1)], '#6F7C84') + poly([P(0, 0, 1), P(1.4, 0, 1), P(1.4, 1.5, 1), P(0, 1.5, 1)], ALU)
    if ribs:
        for i in range(5):
            for j in range(4):
                u0, v0 = .035 + i * .273, .04 + j * .365
                u1, v1 = u0 + .235, v0 + .32
                o += poly([P(u0, v0, 1), P(u1, v0, 1), P(u1, v1, 1), P(u0, v1, 1)], '#46545D') + poly([P(u0, v1, 1), P(u1, v1, 1), P(u1, v1, .55), P(u0, v1, .55)], '#89969E')
    return o


def step3():
    b = night('l3', 1000, 440, 11) + plate(50, 290, .95, False) + side_arrow(220, 465, 530, UP, 15) + plate(560, 290, .95, True)
    return b + lab(230, 350, 'A thick plate', PAPER, size=21) + lab(740, 350, 'Thin, with ribs', PAPER, size=21) + lab(500, 404, 'Most of the metal is cut away. The ribs keep it stiff', PAPER)


def tall3():
    b = night('k3', 500, 560, 11) + plate(60, 180, .93, False) + arrow(250, 236, 290, UP, 15) + plate(60, 440, .93, True)
    return b + lab(250, 222, 'A thick plate', PAPER, size=20) + lab(250, 480, 'Thin, with ribs', PAPER, size=20) + lab(250, 516, 'Most of the metal is cut away.', PAPER, size=17) + lab(250, 540, 'The ribs keep it stiff', PAPER, size=17)


MAT = (('Aluminium', 'aluminium', ALU), ('Steel', 'steel', STL), ('Carbon fibre', 'carbon', CAR))


def step4():
    b = night('l4', 1000, 440, 17) + lab(500, 48, 'All the tanks of our rocket', PAPER, size=21) + rect(0, 366, 1000, 74, '#31415A', None)
    for i, (n, k, c) in enumerate(MAT):
        x, m = 200 + i * 300, M['tank'] * M['mats'][k]
        b += f'<g class="grow">{rect(x - 62, 366 - m * 9.6, 124, m * 9.6, c, PAPER, 2, 4)}</g>' + lab(x, 350 - m * 9.6, f'{m:.0f} t', UP if k == 'carbon' else PAPER, size=28) + lab(x, 408, n, PAPER, size=21)
    return b


def tall4():
    b = night('k4', 500, 560, 17) + lab(250, 50, 'All the tanks of our rocket', PAPER, size=21) + rect(0, 460, 500, 100, '#31415A', None)
    for i, (n, k, c) in enumerate(MAT):
        x, m = 92 + i * 158, M['tank'] * M['mats'][k]
        b += f'<g class="grow">{rect(x - 46, 460 - m * 12.6, 92, m * 12.6, c, PAPER, 2, 4)}</g>' + lab(x, 444 - m * 12.6, f'{m:.0f} t', UP if k == 'carbon' else PAPER, size=27) + lab(x, 500, n, PAPER, size=18)
    return b


HOTT = (('Aluminium', 150, ALU), ('Carbon fibre', 150, CAR), ('Steel', 820, STL))


def bars(x, y, dy, w, p):
    o = ''
    for i, (n, c, k) in enumerate(HOTT):
        yy, L = y + i * dy, w * c / 1000
        o += lab(x, yy - 12, n, PAPER, 'start', 20) + rect(x, yy, w, 30, '#1B2B44', None, 0, 6) + rect(x, yy, L, 30, f'url(#{p}h)', INK, 1.5, 6) + lab(x + L + 14, yy + 23, f'{c} °C', '#FF9A6B', 'start', 23)
    return '<defs>' + f'<linearGradient id="{p}h" gradientUnits="userSpaceOnUse" x1="{f(x)}" y1="0" x2="{f(x + w)}" y2="0"><stop offset="0" stop-color="#7FB2FF"/><stop offset=".25" stop-color="#F5B04A"/><stop offset="1" stop-color="#D8431F"/></linearGradient></defs>' + o


def step5():
    return night('l5', 1000, 440, 23) + lab(500, 50, 'How hot it may get in the long run', PAPER, size=21) + bars(140, 124, 88, 700, 'l5') + lab(500, 404, 'In great cold, steel even gets stronger', UP)


def tall5():
    return night('k5', 500, 560, 23) + lab(250, 56, 'How hot it may get in the long run', PAPER, size=20) + bars(40, 150, 112, 420, 'k5') + lab(250, 514, 'In great cold, steel even gets stronger', UP, size=18)


def et(cx, base, k):
    """The orange tank of the Space Shuttle."""
    w, h = 42 * k, 235 * k
    return path(f'M{f(cx - w)} {f(base)} V{f(base - h * .66)} C{f(cx - w)} {f(base - h * .88)} {f(cx - 10 * k)} {f(base - h * .97)} {f(cx)} {f(base - h)} C{f(cx + 10 * k)} {f(base - h * .97)} {f(cx + w)} {f(base - h * .88)} {f(cx + w)} {f(base - h * .66)} V{f(base)} Q{f(cx)} {f(base + 26 * k)} {f(cx - w)} {f(base)} Z', '#C8702E')


def step6():
    b = night('l6', 1000, 440, 29) + et(240, 356, 1.25) + et(560, 356, 1.25)
    b += lab(240, 418, 'Older alloy', PAPER, size=20) + lab(560, 418, 'Aluminium with lithium', PAPER, size=20) + side_arrow(230, 340, 450, UP, 15) + lab(395, 200, '3.4 t lighter', UP, size=22)
    return b + rect(760, 190, 150, 110, '#C7CFD3', INK, 2, 14) + path('M785 190 V300 M885 190 V300', stroke='#8E9CA5', w=3) + lab(835, 346, 'So much more', PAPER, size=19) + lab(835, 372, 'can go to orbit', PAPER, size=19) + side_arrow(245, 650, 736, UP, 12)


def tall6():
    b = night('k6', 500, 560, 29) + et(110, 300, 1) + et(390, 300, 1) + side_arrow(210, 184, 312, UP, 14) + lab(250, 182, '3.4 t lighter', UP, size=21)
    b += lab(110, 354, 'Older alloy', PAPER, size=18) + lab(376, 354, 'Aluminium with lithium', PAPER, size=17) + arrow(250, 372, 412, UP, 12)
    return b + rect(185, 422, 130, 72, '#C7CFD3', INK, 2, 12) + lab(250, 524, 'So much more', PAPER, size=18) + lab(250, 548, 'can go to orbit', PAPER, size=18)


if __name__ == '__main__':
    publish_lesson('light', (step1, step2, step3, step4, step5, step6), (tall1, tall2, tall3, tall4, tall5, tall6))
