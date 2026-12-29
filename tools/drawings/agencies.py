"""The scenes of the page "Who flies to space?" that the history does not have yet. -> draw/agencies.js

    python3 tools/drawings/agencies.py

The parts, the shades (history-tones) and the movements are those of history.py. Programmes that have a
moment in the history show that picture, so nothing is drawn twice. No emblems, no flags.
"""
from history import *

LINE = '#3F4A51'
MARS = '<defs><radialGradient id="agMars" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#F2B587"/><stop offset=".5" stop-color="#C4683C"/><stop offset="1" stop-color="#5A2413"/></radialGradient></defs>'


def ground(c='Moon', seed=0):
    return path('M0 104 Q34 90 66 99 T132 97 Q176 88 240 101 V150 H0 Z', '#8E9496' if c == 'Moon' else '#9C5735', None) + path('M0 116 Q70 104 140 112 T240 110 V150 H0 Z', u(c) if c == 'Moon' else '#C27C4E', None)


def crater(x, y, r, c='#7E8587', e='#EDEDE8'):
    return el(x, y, r, r * .3, c) + path(f'M{f(x - r)} {y} A{r} {f(r * .3)} 0 0 0 {f(x + r)} {y}', stroke=e, w=.8)


def dish(x, y, r, a=0):
    return put(x, y, path(f'M{-r} 0 Q0 {f(r * .9)} {r} 0 Z', u('Tube'), LINE, .6) + el(0, 0, r, r * .22, '#C9D0D3', f'stroke="{LINE}" stroke-width=".5"') + path(f'M{f(-r * .6)} 0 L0 {f(-r * .7)} L{f(r * .6)} 0', stroke='#C9D3DA', w=.7) + circ(0, -r * .7, 1.3, '#E3A95B', None), a)


def tube(x, y, w, h, c='Tube', r=1.5):
    return rect(x, y, w, h, u(c), LINE, .7, r)


def scenes2():
    P = {}
    # ---- Soviet Union, Russia
    steppe = hills(112, 8, '#C9B184', 5) + path('M0 118 Q70 110 140 117 T240 115 V150 H0 Z', u('Sand'), None)
    P['soyuz'] = sky('Day') + cloud(190, 32, 1.1, .7) + cloud(62, 60, .8, .6, 80) + steppe + tower(142, 124, 9, 74, '#6F7E88', 9) + path('M142 66 h-9 M142 88 h-9', stroke='#6F7E88', w=1.6) + rising('soyuz', 118, 96, 1.6, 123, .75, 36, (-5, 0, 5)) + billow(118, 128, 56)
    base = path('M-14 6 L-28 26 M14 6 L28 26 M-6 8 L-9 25 M6 8 L9 25', stroke='#C9D3DA', w=1.6) + ''.join(el(x, 26, 4.4, 1.3, '#AEB9BF') for x in (-28, -9, 9, 28)) + ''.join(circ(x, 3, 8, u('Ball'), LINE, .6) for x in (-13, 13, 0)) + tube(-15, -9, 30, 8, 'Steel') + path('M15 -4 L30 -10 L34 8', stroke='#C9D3DA', w=1.2)
    up = flame(0, 6, .6, 26) + ''.join(circ(x, 2, 4.4, u('Ball'), LINE, .5) for x in (-5, 5, 0)) + tube(-4, -10, 8, 9, 'Steel') + circ(0, -15, 5.6, u('Tan'), '#3F3324', .6)
    P['luna'] = sky('Space', 0) + circ(206, 34, 11, u('World'), None) + path('M200 31 q5 -5 11 -1 q0 5 -6 5 Z', '#5F9560', None) + ground() + crater(34, 132, 15) + crater(204, 138, 18) + el(118, 126, 38, 4, '#4E5558', op(.4)) + put(118, 99, base) + mv('grow', trail(118, 62, 88, 2, 5)) + mv('rise', put(118, 52, up), '--y:30px')
    mir = cells(-70, -34, 13, 26, 2, 5) + cells(-70, 12, 13, 26, 2, 5) + rect(-65, -8, 3, 20, '#AEB9BF', None) + tube(-78, -5, 24, 11, 'Olive', 4) + tube(-54, -8, 16, 16) + tube(-38, -10, 34, 21) + circ(2, 0, 9, u('Ball'), LINE, .7) + tube(-4, -50, 13, 41, 'TubeV', 3) + tube(-4, 10, 13, 42, 'TubeV', 3) + tube(10, -7, 40, 14, 'Tube', 3) + tube(50, -4, 15, 8, 'Olive', 3)
    mir += cells(-31, -40, 12, 28, 2, 5) + rect(-26, -12, 2, 3, '#AEB9BF', None) + cells(-24, -46, 19, 9, 4, 2) + cells(10, -46, 19, 9, 4, 2) + cells(-24, 38, 19, 9, 4, 2) + cells(10, 38, 19, 9, 4, 2) + cells(24, -32, 10, 24, 2, 5) + cells(24, 8, 10, 24, 2, 5) + path('M-28 -10 v21 M-14 -10 v21 M22 -7 v14 M38 -7 v14 M-4 -24 h13 M-4 26 h13', stroke='#8E999E', w=.6) + ''.join(circ(x, -1, 1.9, '#FFD98F', '#59656D', .5) for x in (-46, -21, 16, 30, 44))
    P['mir'] = sky('Space', 0) + earth(118, 13) + mv('float', put(0, 0, mir, -7, .98), '--a:1deg', 'translate(130 62)')
    # ---- United States
    P['mercury'] = sky('Dawn') + el(44, 104, 60, 42, u('Sun')) + rect(0, 110, 240, 40, u('Sea'), None) + shine(44, 112, '#FFE9B8', 5) + path('M0 124 Q60 116 130 119 T240 122 V150 H0 Z', '#55614B', None) + tower(142, 123, 12, 78, '#A4574A', 9) + rising('mercury', 118, 94, 2.5, 122, .75, 34, (-3.4, 3.4)) + billow(118, 128, 52)
    gem = path('M-30 -14 L-8 -11 V11 L-30 14 Z', u('Tube'), LINE, .7) + path('M-22 -13 v26', stroke='#8E999E', w=.6) + path('M-8 -11 L14 -5 V5 L-8 11 Z', '#28333D', '#0E161D', .7) + path('M-3 -8.500 L6 -6 V-2 L-3 -2 Z', '#8FC8F2', None, extra=op(.8)) + rect(14, -4.4, 10, 8.8, '#3F4A51', '#0E161D', .6) + rect(24, -3.4, 4, 6.8, '#59656D', '#0E161D', .5)
    P['gemini'] = sky() + el(222, 112, 50, 34, u('Sun'), op(.7)) + earth(114, 8) + mv('nudge', put(94, 72, gem, -4, 1.15), '--x:9px') + mv('float', f'<g transform="scale(-1 1)">{put(0, 0, gem, 5, .95)}</g>', '--a:2deg', 'translate(178 48)')
    lab = path('M-62 -16 H4 V16 H-62 Z', u('Tube'), LINE, .8) + rect(-62, -16, 66, 32, u('Gold'), None, extra=op(.35)) + path('M4 -16 L18 -10 V10 L4 16 Z', u('Tube'), LINE, .7) + tube(18, -8, 20, 16) + cells(-54, 17, 22, 26, 3, 5) + cells(-30, 17, 22, 26, 3, 5) + path('M-46 -16 v32 M-28 -16 v32 M-10 -16 v32', stroke='#8E7A4C', w=.6)
    lab += put(26, -26, ''.join(put(0, 0, cells(7, -4.5, 32, 9, 6, 2), a) for a in (45, 135, 225, 315)) + circ(0, 0, 8, u('Steel'), LINE, .7) + circ(0, 0, 3.4, '#14202B', None)) + path('M26 -18 V-8', stroke='#AEB9BF', w=2) + tube(38, -9, 22, 18, 'Steel', 1) + path('M60 -9 L72 0 L60 9 Z', u('Steel'), LINE, .6) + path('M38 -5 L33 0 L38 5', stroke=LINE, w=1)
    P['skylab'] = sky('Space', 0) + earth(118, 10) + mv('float', put(0, 0, lab, -6, .98), '--a:1deg', 'translate(132 62)')
    ring = lambda half: path(f'M-62 0 A62 13 0 0 {half} 62 0', stroke='#D9C08C', w=6, extra=op(.75)) + path(f'M-52 0 A52 10 0 0 {half} 52 0', stroke='#8F7A52', w=3, extra=op(.8))
    voy = path('M6 6 L52 30 M4 8 L-6 46 M-6 8 L-40 26', stroke='#C9D3DA', w=1.1) + path('M10 8 l6 6 l5 -5 l5 9 l6 -3 l5 8', stroke='#8E999E', w=.7) + tube(-12, 2, 24, 9, 'Steel', 1) + rect(-9, 4, 6, 5, u('Gold'), None) + rect(-46, 22, 9, 9, '#3F4A51', '#C9D3DA', .5, 1) + dish(0, 0, 24) + rect(48, 27, 7, 6, '#59656D', None)
    P['voyager'] = sky() + put(190, 98, ring(1) + circ(0, 0, 33, u('Tan'), None) + path('M-31 -9 Q0 -3 31 -9 M-33 2 Q0 9 33 2 M-30 13 Q0 20 30 13', stroke='#8F7A52', w=1.6, extra=op(.55)) + ring(0), -18) + mv('float', put(0, 0, voy, -24, 1), '--a:3deg', 'translate(92 72)') + waves(76, 40, -70, 3, 12, 9)
    # ---- Japan
    rock = path('M-52 4 L-30 -26 L-4 -38 L24 -30 L54 0 L34 26 L6 38 L-26 30 Z', '#6E716F', None) + path('M-30 -26 L-4 -38 L24 -30 L10 -12 L-18 -8 Z', '#8E918D', None) + path('M54 0 L34 26 L6 38 L16 8 Z', '#3D4143', None) + path('M-52 4 L-18 -8 L-10 14 L-26 30 Z', '#7D807D', None) + ''.join(el(x, y, r, r * .7, '#565A5B') + path(f'M{f(x - r)} {y} q{r} {f(r * .8)} {2 * r} 0', stroke='#A3A6A2', w=.6) for x, y, r in ((-28, 4, 5), (-6, -22, 4), (6, 2, 7), (22, -14, 4), (-10, 24, 5), (28, 10, 3)))
    haya = cells(-46, -7, 30, 14, 6, 3) + cells(16, -7, 30, 14, 6, 3) + path('M-16 0 H-11 M16 0 H11', stroke='#AEB9BF', w=1.6) + rect(-11, -9, 22, 18, u('Gold'), '#6B4818', .7, 1) + path('M-4 -9 V9 M4 -9 V9', stroke='#7F5620', w=.5) + dish(-5, -11, 5) + dish(6, -11, 5) + path('M-2.500 9 L-3.500 22 H3.500 L2.500 9 Z', '#C9D0D3', LINE, .6)
    P['hayabusa'] = sky() + el(14, 20, 54, 44, u('Sun'), op(.8)) + put(140, 146, rock, 8, 1.75) + mv('hover', put(140, 57, haya, 0, 1.05)) + circ(48, 116, 2, '#8FC8F2', None)
    slim = path('M-15 -9 H12 L17 0 L12 9 H-15 Z', u('Gold'), '#6B4818', .7) + cells(-13, -13, 24, 5, 6, 1) + path('M-6 -9 V9 M4 -9 V9', stroke='#7F5620', w=.6) + path('M-15 -5 L-21 -8 V-2 L-15 -1 Z M-15 5 L-21 8 V2 L-15 1 Z', '#4C5860', LINE, .5)
    P['slim'] = sky('Space', 0) + el(236, 30, 52, 42, u('Sun'), op(.85)) + ground() + crater(38, 134, 17) + crater(206, 140, 14) + path('M88 128 L60 131 L126 131 Z', '#4E5558', None, extra=op(.55)) + put(110, 107, slim, 90, 1.4) + mv('drive', put(166, 124, circ(-3.2, 0, 4, u('Ball'), LINE, .6) + circ(3.2, 0, 4, u('Ball'), LINE, .6) + rect(-2, -3, 4, 5, '#28333D', None) + circ(0, -1, 1, '#8FC8F2', None))) + path('M136 129 H160', stroke='#666D70', w=.9, extra='stroke-dasharray="1.600 1.400"')
    # ---- China
    legs = path('M-15 8 L-31 26 M15 8 L31 26 M-8 10 L-14 26 M8 10 L14 26', stroke='#C9D3DA', w=1.7) + ''.join(el(x, 26.4, 4.6, 1.4, '#AEB9BF') for x in (-31, -14, 14, 31))
    P['change'] = sky('Space', 1) + ground() + crater(30, 130, 18) + crater(212, 134, 20) + crater(120, 143, 10) + path('M112 124 L70 129 L140 128 Z', '#4E5558', None, extra=op(.45)) + put(98, 97, legs + rect(-18, -8, 36, 18, u('Gold'), '#6B4818', .7, 1.5) + path('M-7 -8 V10 M7 -8 V10 M-18 1 H18', stroke='#7F5620', w=.6) + cells(-46, -12, 27, 7, 6, 1) + cells(19, -12, 27, 7, 6, 1) + dish(0, -14, 7, 12), 0, 1.05)
    rover = ''.join(mv('roll', circ(0, 0, 3.4, '#59656D', '#20282E', .7) + path('M-3.200 0 H3.200 M0 -3.200 V3.200', stroke='#D8DEE1', w=.6), '', f'translate({x} 9)') for x in (-10, 0, 10)) + path('M-10 9 L-6 3 H6 L10 9', stroke='#AEB9BF', w=1.2) + rect(-10, -4, 20, 8, u('Gold'), '#6B4818', .6, 1)
    P['change'] += mv('track', path('M136 130 H172', stroke='#666D70', w=.9, extra='stroke-dasharray="1.600 1.200"')) + mv('drive', put(178, 120, cells(-22, -7, 13, 3, 3, 1) + cells(9, -7, 13, 3, 3, 1) + rover + path('M0 -4 V-13', stroke='#C9D3DA', w=1) + rect(-3, -16, 6, 3.6, LINE, None)))
    tg = lambda x: tube(x, -8, 34, 16, 'Tube', 2) + path(f'M{x + 11} -8 v16 M{x + 23} -8 v16', stroke='#8E999E', w=.6)
    wing = lambda x: cells(x, -46, 12, 36, 2, 9, 'Amber', '#FFE0A8') + cells(x, 10, 12, 36, 2, 9, 'Amber', '#FFE0A8') + rect(x + 4.6, -11, 2.8, 22, '#AEB9BF', None)
    P['tiangong'] = sky() + earth(120, 6) + mv('float', put(0, 0, wing(-58) + wing(46) + tg(-43) + tg(9) + tube(-9, -4, 18, 42, 'TubeV', 2) + cells(-31, 22, 21, 9, 5, 2) + cells(10, 22, 21, 9, 5, 2) + circ(0, -1, 10, u('Ball'), LINE, .7) + tube(-6, -30, 12, 20, 'TubeV', 2) + path('M-6 -30 L-4 -36 H4 L6 -30 Z', u('Olive'), LINE, .6) + cells(-20, -25, 13, 5, 3, 1) + cells(7, -25, 13, 5, 3, 1) + path('M-9 12 h18 M-9 30 h18', stroke='#8E999E', w=.6), -8, 1), '--a:1deg', 'translate(134 66)')
    dust = rect(0, 0, 240, 150, '#D9A679', None) + rect(0, 0, 240, 60, '#B97F55', None, extra=op(.45)) + el(178, 34, 26, 26, u('Sun'), op(.7))
    P['tianwen'] = dust + hills(106, 22, '#A9653F', 7) + ground('Mars') + ''.join(el(x, y, r, r * .5, '#7E4327') for x, y, r in ((24, 128, 7), (44, 138, 4), (210, 126, 6), (226, 140, 8), (82, 142, 5))) + el(126, 131, 44, 4, '#6B351D', op(.45)) + mv('track', path('M20 133 H92', stroke='#8E5232', w=1.4, extra='stroke-dasharray="2 1.600"')) + mv('drive', put(126, 116, rover + path('M-3 -4 L-34 -13 L-32 -25 L-3 -11 Z M3 -4 L34 -13 L32 -25 L3 -11 Z', u('Cell'), '#1A2A3C', .6) + path('M-13 -7 L-13 -16 M-23 -10 L-23 -20 M13 -7 L13 -16 M23 -10 L23 -20', stroke='#8FB7DC', w=.5) + path('M0 -4 V-24', stroke='#C9D3DA', w=1.4) + rect(-5, -28, 10, 5, '#EFEEE8', LINE, .5, 1) + circ(-2.4, -25.5, 1.2, '#14202B', None) + circ(2.4, -25.5, 1.2, '#14202B', None), 0, 1.35))
    # ---- Europe
    comet = path('M-50 10 Q-56 -14 -36 -22 Q-16 -28 -8 -10 Q0 -20 16 -30 Q42 -40 54 -16 Q62 12 40 26 Q18 36 2 18 Q-6 10 -14 20 Q-38 34 -50 10 Z', '#5E625F', None) + path('M-36 -22 Q-16 -28 -8 -10 Q-22 -14 -40 -2 Q-48 -14 -36 -22 Z M16 -30 Q42 -40 54 -16 Q36 -24 12 -10 Q8 -22 16 -30 Z', '#8B8F8A', None) + path('M54 -16 Q62 12 40 26 Q18 36 2 18 Q34 20 54 -16 Z', '#33383A', None) + ''.join(el(x, y, r, r * .7, '#4A4E4D') for x, y, r in ((-32, 4, 6), (22, -6, 7), (38, 4, 4), (12, 12, 4)))
    P['rosetta'] = sky('Space', 0) + el(234, 22, 48, 40, u('Sun'), op(.85)) + ''.join(mv('puff', el(0, 0, 12, 7, u('Soft'), op(.5)), f'--x:{x}px;--y:{y}px;animation-delay:-{d}s', f'translate({a} {b})') for x, y, d, a, b in ((-26, -30, 0, 134, 84), (18, -34, 1.5, 158, 72), (-34, -12, 3, 112, 88))) + put(152, 106, comet, -8, 1.12) + mv('float', put(0, 0, cells(-52, -4.5, 40, 9, 9, 2) + cells(12, -4.5, 40, 9, 9, 2) + path('M-12 0 H12', stroke='#AEB9BF', w=1.6) + rect(-8, -9, 16, 18, '#28333D', '#8E999E', .7, 1) + dish(0, 14, 7, 180), -16), '--a:2deg', 'translate(76 52)')
    # ---- India
    P['mangalyaan'] = sky() + MARS + circ(186, 88, 58, 'url(#agMars)', None) + path('M144 66 Q166 58 186 68 T226 66 M136 92 Q160 100 190 92 T240 100 M150 122 Q176 112 204 124', stroke='#7A3318', w=5, extra=op(.35) + ' stroke-linecap="round"') + path('M160 36 Q186 27 212 36 Q200 43 186 41 Q172 44 160 36 Z', '#F7EDE2', None, extra=op(.85)) + mv('float', put(0, 0, path('M9 0 H16', stroke='#AEB9BF', w=2) + cells(16, -10, 15, 20, 3, 4) + cells(32, -10, 15, 20, 3, 4) + cells(48, -10, 15, 20, 3, 4) + rect(-13, -13, 24, 26, u('Gold'), '#6B4818', .8, 1) + path('M-13 -4 H11 M-13 5 H11 M-1 -13 V13', stroke='#7F5620', w=.6) + dish(-16, 0, 13, -90) + path('M-4 13 L-7 21 H5 L2 13 Z', '#4C5860', LINE, .6), -14, 1.05), '--a:3deg', 'translate(52 74)')
    # ---- together
    apollo = path('M-62 -7 L-50 -4 V4 L-62 7 Z', '#4C5860', LINE, .6) + tube(-50, -13, 40, 26, 'Steel', 1) + path('M-40 -13 v26 M-26 -13 v26', stroke='#7E888D', w=.7) + path('M-10 -13 L10 -4 V4 L-10 13 Z', u('Steel'), LINE, .7) + path('M-5 -7 l6 2.500 v3 l-6 -.5 Z', '#14202B', None) + tube(10, -5.5, 14, 11, 'Tube', 1)
    soy = tube(24, -3.5, 4, 7, 'Steel', 1) + circ(37, 0, 10.5, u('Olive'), '#2F3A2D', .7) + path('M46 -7 Q57 -12 60 -11 V11 Q57 12 46 7 Z', u('Olive'), '#2F3A2D', .7) + tube(60, -11, 22, 22, 'Olive', 1) + path('M82 -11 l5 -2 v26 l-5 -2 Z', u('Olive'), '#2F3A2D', .6) + cells(62, -47, 15, 33, 2, 6) + cells(62, 14, 15, 33, 2, 6) + path('M69.500 -14 v3 M69.500 14 v-3', stroke='#AEB9BF', w=1.6) + circ(36, -2, 2.4, '#FFD98F', '#59656D', .5)
    P['handshake'] = sky() + el(226, 112, 50, 34, u('Sun'), op(.7)) + earth(118, 15) + put(108, 62, mv('dock', apollo) + soy, -5, 1.05)
    P['interkosmos'] = sky('Dawn') + el(196, 102, 62, 44, u('Sun')) + hills(112, 9, '#9C7F6B', 8) + tower(184, 118, 8, 62, '#6F6470', 9) + craft('soyuz', 170, 116, 1.25) + path('M0 118 Q80 111 160 117 T240 116 V150 H0 Z', '#7A6250', None) + el(66, 143, 20, 2.6, '#3B2E26', op(.5)) + el(108, 143, 20, 2.6, '#3B2E26', op(.5)) + mv('hover', put(66, 106, suit(.94, True))) + put(108, 106, suit(.94))
    return P


def main():
    P = {'agencies-' + k: f'<svg class="rk-dr" viewBox="0 0 {W0} {H0}" aria-hidden="true">{v}</svg>' for k, v in scenes2().items()}
    print(f'agencies: {len(P)} moving scenes, {publish("agencies", P):,} bytes')


if __name__ == '__main__':
    main()
