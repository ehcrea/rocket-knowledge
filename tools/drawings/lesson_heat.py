"""The lesson "Surviving the heat" (id heat)."""
from lessonkit import *

H = json.loads(subprocess.run(['node', '-e', '''const P = new Function(require('fs').readFileSync(process.argv[1], 'utf8') + ';return PHYS')(), o = P.round(2e5), s = 2800;
console.log(JSON.stringify({ orbit: o, e: P.heat(o) / 1e6, water: P.heat(o) / P.BOIL, stage: s, es: P.heat(s) / 1e6, ratio: P.heat(o) / P.heat(s) }));''', os.path.join(ROOT, 'tools', 'phys.js')], capture_output=True, text=True, check=True).stdout)
RED, COOL = '#FF9A6B', '#E3A95B'


def night(p, w, h, seed):
    return bg(p, NIGHT, NIGHT2, w, h) + stars(30, w, h, seed)


def wall(x, y, w, h, p):
    """The wall of the chamber, much enlarged: fire at the left, channels with cool fuel, outside at the right."""
    o = '<defs>' + shade(p + 'f', [(0, '#FFE2A0'), (.6, '#FFC56B'), (1, '#F2793A')], 1, 0) + shade(p + 'c', [(0, '#D8703A'), (.3, '#B98A5E'), (1, '#8D6D52')], 1, 0) + '</defs>'
    o += rect(x, y, w * .48, h, f'url(#{p}f)', None) + rect(x + w * .48, y, w * .3, h, f'url(#{p}c)', INK, 2)
    n = 4
    for i in range(n):
        yy = y + h * (i + .5) / n
        o += rect(x + w * .55, yy - h * .075, w * .15, h * .15, COOL, INK, 2, 4) + path(f'M{f(x + w * .57)} {f(yy)} H{f(x + w * .69)}', stroke='#FFF', w=3, extra='class="run" stroke-dasharray="4 18"')
        o += side_arrow(yy, x + w * .32, x + w * .46, '#D8431F', 9)
    return o


def step1():
    b = night('h1', 1000, 440, 3) + wall(243, 60, 660, 290, 'h1')
    return b + lab(400, 386, 'Fire: 3,400 °C', RED, size=23) + lab(400, 414, 'Copper melts at 1,085 °C', PAPER, size=17) + lab(672, 386, 'Channels with cool fuel', COOL, size=20) + lab(672, 414, 'It carries the heat away', PAPER, size=17)


def tall1():
    b = night('j1', 500, 560, 3) + wall(70, 50, 460, 360, 'j1')
    return b + lab(180, 446, 'Fire: 3,400 °C', RED, size=20) + lab(180, 472, 'Copper melts', PAPER, size=17) + lab(180, 494, 'at 1,085 °C', PAPER, size=17) + lab(370, 446, 'Cool fuel', COOL, size=20) + lab(370, 472, 'It carries', PAPER, size=17) + lab(370, 494, 'the heat away', PAPER, size=17)


def glow(cx, top, k, p):
    e, (a, b, c) = engine(cx, top, k, p)
    o = f'<defs><radialGradient id="{p}gl"><stop offset="0" stop-color="#FF7A3A" stop-opacity=".7"/><stop offset="1" stop-color="#FF7A3A" stop-opacity="0"/></radialGradient></defs><g class="pl">{circ(cx, (b + c) / 2 + 20 * k, 170 * k, f"url(#{p}gl)", None)}</g>' + e
    w = lambda s: path(f'M{f(cx + s * 60 * k)} {f(b + 54 * k)} C{f(cx + s * 80 * k)} {f(b + 84 * k)} {f(cx + s * 92 * k)} {f(c - 30 * k)} {f(cx + s * 97 * k)} {f(c)}', stroke='#FF5A2A', w=12 * k)
    o += w(1) + w(-1)
    for s in (1, -1):
        for u in (0, 1, 2):
            y = b + (62 + u * 34) * k
            o += path(f'M{f(cx + s * (112 + u * 8) * k)} {f(y)} q{f(s * 12 * k)} {f(-9 * k)} {f(s * 24 * k)} 0 t{f(s * 24 * k)} 0 t{f(s * 24 * k)} 0', stroke=RED, w=3)
    return o, (b, c)


def step2():
    g, (b1, c1) = glow(420, 36, 1.3, 'h2')
    return night('h2', 1000, 440, 9) + g + lab(680, 110, 'Up here: cooled by fuel', COOL, 'start', 19) + path('M670 104 H490', stroke=COOL, w=2) + lab(680, 280, 'Down here: glowing metal', RED, 'start', 21) + lab(680, 310, 'gives its heat away as light', PAPER, 'start')


def tall2():
    g, (b1, c1) = glow(250, 90, 1.12, 'j2')
    return night('j2', 500, 560, 9) + g + lab(250, 60, 'Up here: cooled by fuel', COOL, size=19) + lab(250, 470, 'Down here: glowing metal', RED, size=21) + lab(250, 500, 'gives its heat away as light', PAPER)


def bottle(x, base, k):
    return path(f'M{f(x - 13 * k)} {f(base)} V{f(base - 46 * k)} Q{f(x - 13 * k)} {f(base - 58 * k)} {f(x - 5 * k)} {f(base - 64 * k)} V{f(base - 76 * k)} H{f(x + 5 * k)} V{f(base - 64 * k)} Q{f(x + 13 * k)} {f(base - 58 * k)} {f(x + 13 * k)} {f(base - 46 * k)} V{f(base)} Z', '#7FB2FF', PAPER, 1.5) + path(f'M{f(x - 6 * k)} {f(base - 84 * k)} q{f(5 * k)} {f(-8 * k)} 0 {f(-16 * k)} t0 {f(-14 * k)} M{f(x + 6 * k)} {f(base - 84 * k)} q{f(5 * k)} {f(-8 * k)} 0 {f(-16 * k)} t0 {f(-14 * k)}', stroke=PAPER, w=2, extra='class="pl"')


def kilo(cx, cy, k):
    return path(f'M{f(cx - 34 * k)} {f(cy + 34 * k)} L{f(cx - 25 * k)} {f(cy - 24 * k)} H{f(cx + 25 * k)} L{f(cx + 34 * k)} {f(cy + 34 * k)} Z', '#5C6B75', PAPER, 2) + path(f'M{f(cx - 11 * k)} {f(cy - 24 * k)} a{f(11 * k)} {f(11 * k)} 0 1 1 {f(22 * k)} 0', stroke=PAPER, w=5 * k) + lab(cx, cy + 16 * k, '1 kg', PAPER, size=round(20 * k))


def step3():
    n = round(H['water'])
    b = night('h3', 1000, 440, 15) + kilo(190, 200, 1.5) + ''.join(path(f'M{70 - i * 16} {166 + i * 30} H{128 - i * 6}', stroke=PAPER, w=3) for i in range(3))
    b += lab(190, 300, f'{H["orbit"] / 1e3:.1f} km/s', GAS, size=28) + side_arrow(200, 300, 400, UP, 16)
    b += ''.join(bottle(470 + (i % 6) * 84, 190 + (i // 6) * 140, 1.05) for i in range(n))
    return b + lab(680, 386, f'boils away {n} litres of water', PAPER, size=21)


def tall3():
    n = round(H['water'])
    b = night('j3', 500, 560, 15) + kilo(150, 100, 1.3) + lab(340, 112, f'{H["orbit"] / 1e3:.1f} km/s', GAS, size=28) + arrow(250, 160, 214, UP, 15)
    b += ''.join(bottle(60 + (i % 6) * 76, 350 + (i // 6) * 124, .92) for i in range(n))
    return b + lab(250, 520, f'boils away {n} litres of water', PAPER, size=20)


def shock(cx, cy, k, blunt, p):
    """A body falling down through the air, with the hot layer in front of it."""
    if blunt:
        o = path(f'M{f(cx - 130 * k)} {f(cy - 30 * k)} Q{f(cx - 108 * k)} {f(cy + 78 * k)} {f(cx)} {f(cy + 84 * k)} Q{f(cx + 108 * k)} {f(cy + 78 * k)} {f(cx + 130 * k)} {f(cy - 30 * k)}', stroke='#FF7A3A', w=20 * k, extra='class="pl" stroke-linecap="round"')
        o += path(f'M{f(cx - 78 * k)} {f(cy + 14 * k)} Q{f(cx)} {f(cy + 50 * k)} {f(cx + 78 * k)} {f(cy + 14 * k)} L{f(cx + 30 * k)} {f(cy - 74 * k)} H{f(cx - 30 * k)} Z', '#C7CFD3') + path(f'M{f(cx - 78 * k)} {f(cy + 14 * k)} Q{f(cx)} {f(cy + 50 * k)} {f(cx + 78 * k)} {f(cy + 14 * k)}', stroke='#6B4A35', w=11 * k)
    else:
        o = path(f'M{f(cx - 60 * k)} {f(cy - 70 * k)} L{f(cx)} {f(cy + 82 * k)} L{f(cx + 60 * k)} {f(cy - 70 * k)}', stroke='#FF7A3A', w=18 * k, extra='class="pl" stroke-linejoin="round"')
        o += path(f'M{f(cx - 40 * k)} {f(cy - 74 * k)} L{f(cx)} {f(cy + 66 * k)} L{f(cx + 40 * k)} {f(cy - 74 * k)} Z', '#C7CFD3') + path(f'M{f(cx - 14 * k)} {f(cy + 18 * k)} L{f(cx)} {f(cy + 66 * k)} L{f(cx + 14 * k)} {f(cy + 18 * k)} Z', '#E8431F')
    return o + arrow(cx, cy - 150 * k, cy - 92 * k, PAPER, 11)


def step4():
    b = night('h4', 1000, 440, 21) + shock(270, 200, 1.1, False, 'h4') + shock(720, 200, 1.1, True, 'h4')
    return b + lab(270, 352, 'Pointed: the hot air', PAPER, size=20) + lab(270, 380, 'touches the tip', RED, size=20) + lab(720, 352, 'Blunt: the hot air', PAPER, size=20) + lab(720, 380, 'keeps its distance', UP, size=20)


def tall4():
    b = night('j4', 500, 560, 21) + shock(120, 260, .9, False, 'j4') + shock(360, 260, .9, True, 'j4')
    return b + lab(120, 402, 'Pointed:', PAPER, size=20) + lab(120, 430, 'the hot air', PAPER) + lab(120, 456, 'touches the tip', RED) + lab(360, 402, 'Blunt:', PAPER, size=20) + lab(360, 430, 'the hot air', PAPER) + lab(360, 456, 'keeps its distance', UP)


def burn(x, y, w, h, p):
    """A shield that burns away: cabin wall above, layer in the middle, fire below."""
    o = rect(x, y, w, h * .2, '#C7CFD3', INK, 2) + path(f'M{f(x)} {f(y + h * .2)} H{f(x + w)} V{f(y + h * .62)} ' + ' '.join(f'l{f(-w / 10)} {f(h * (.06 if i % 2 else -.06))}' for i in range(10)) + ' Z', '#6B4A35')
    o += ''.join(circ(x + w * (i + .5) / 9, y + h * (.72 + .07 * (i % 3)), 5, RED, None, extra='class="pl"') for i in range(9))
    return o + rect(x, y + h * .88, w, h * .12, '#FF7A3A', None, extra='class="pl"')


def tile(x, y, w, h, p):
    o = rect(x, y, w, h * .2, '#C7CFD3', INK, 2) + ''.join(rect(x + w * i / 4 + 2, y + h * .22, w / 4 - 4, h * .44, '#F1EFE8', INK, 1.5, 3) + rect(x + w * i / 4 + 2, y + h * .58, w / 4 - 4, h * .08, '#23282D', None) for i in range(4))
    v = 7
    for i in range(46):
        v = v * 16807 % 2147483647
        o += circ(x + 8 + v % 1000 / 1000 * (w - 16), y + h * (.26 + .29 * ((v // 1000) % 100) / 100), 2.4, '#B9C6CC', None)
    return o + rect(x, y + h * .88, w, h * .12, '#FF7A3A', None, extra='class="pl"')


def step5():
    b = night('h5', 1000, 440, 27) + burn(90, 50, 360, 270, 'h5') + tile(550, 50, 360, 270, 'h5')
    return b + lab(270, 360, 'Burns away, and takes the heat along', PAPER, size=19) + lab(270, 392, 'Apollo, Soyuz, Orion', GAS, size=18) + lab(730, 360, 'Tiles: 94% air, they keep the heat out', PAPER, size=19) + lab(730, 392, 'Space Shuttle', GAS, size=18)


def tall5():
    b = night('j5', 500, 560, 27) + burn(70, 24, 360, 170, 'j5') + tile(70, 296, 360, 170, 'j5')
    return b + lab(250, 228, 'Burns away, and takes the heat along', PAPER, size=18) + lab(250, 256, 'Apollo, Soyuz, Orion', GAS, size=17) + lab(250, 502, 'Tiles: 94% air, they keep the heat out', PAPER, size=18) + lab(250, 530, 'Space Shuttle', GAS, size=17)


def step6():
    b = night('h6', 1000, 440, 33) + lab(500, 48, 'Heat for every kilogram that comes back', PAPER, size=21) + rect(0, 366, 1000, 74, '#31415A', None)
    for x, e, v, n, c in ((330, H['e'], H['orbit'], 'From orbit', RED), (670, H['es'], H['stage'], 'First stage', UP)):
        b += f'<g class="grow">{rect(x - 60, 366 - e * 7.6, 120, e * 7.6, c, INK, 2, 4)}</g>' + lab(x + 76, 366 - max(e * 7.6, 60) + 24, f'{v / 1e3:.1f} km/s', PAPER, 'start', 22) + lab(x + 76, 366 - max(e * 7.6, 60) + 52, f'{e:.0f} MJ', c, 'start', 22) + lab(x, 408, n, PAPER, size=20)
    return b


def tall6():
    b = night('j6', 500, 560, 33) + lab(250, 50, 'Heat for every kilogram', PAPER, size=20) + lab(250, 76, 'that comes back', PAPER, size=20) + rect(0, 470, 500, 90, '#31415A', None)
    for x, e, v, n, c in ((110, H['e'], H['orbit'], 'From orbit', RED), (340, H['es'], H['stage'], 'First stage', UP)):
        b += f'<g class="grow">{rect(x - 46, 470 - e * 9, 92, e * 9, c, INK, 2, 4)}</g>' + lab(x, 470 - e * 9 - 44, f'{v / 1e3:.1f} km/s', PAPER, size=21) + lab(x, 470 - e * 9 - 16, f'{e:.0f} MJ', c, size=21) + lab(x, 510, n, PAPER, size=19)
    return b


if __name__ == '__main__':
    publish_lesson('heat', (step1, step2, step3, step4, step5, step6), (tall1, tall2, tall3, tall4, tall5, tall6))
