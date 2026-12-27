"""Pieces shared by the lesson drawings, and the numbers they show (N, all worked out by tools/phys.js)."""
from lesson_push import *

N = json.loads(subprocess.run(['node', '-e', '''const P = new Function(require('fs').readFileSync(process.argv[1], 'utf8') + ';return PHYS')(), R = P.ROCKET, O = P.OURS, m0 = P.launchMass(R), q = P.flow(R.s1.T0, R.s1.isp0) / R.s1.n;
const at = (r) => { const n = P.nozzle(r); return { v: n.v, T: n.T - 273, p: n.p / 1e5 }; }, sum = (a) => a.reduce((x, y) => x + y, 0), stages = [1, 2, 3].map((s) => sum(P.speed(P.build({ ...O, stages: s }))));
const change = (f) => { const r = structuredClone(R); f(r); return sum(P.speed(r)) - sum(P.speed(R)); }, pay = change((r) => { r.payload += 10; });
console.log(JSON.stringify({ m0, q, pump: P.pump(q, P.PUMP.dp, P.FUELS.kerosene.rho, P.PUMP.eta), pc: P.GAS.pc / 1e5, Tc: P.GAS.T - 273, throat: at(1), end: at(P.BELL.pad),
  d1: 2 * Math.sqrt(P.throat(q) * P.BELL.pad / Math.PI), d2: 2 * Math.sqrt(P.throat(P.flow(R.s2.Tv, R.s2.ispv)) * P.BELL.space / Math.PI), v1: P.ve(R.s1.ispv), v2: P.ve(R.s2.ispv), v0: P.ve(R.s1.isp0),
  need: P.NEED, orbit: Math.sqrt(P.MU / (P.RE + 2e5)), fuels: Object.entries(P.FUELS).map(([k, x]) => [k, P.ve(R.s1.ispv * x.isp), 1e5 / x.rho]), speed: P.speed(R), stages,
  swap: pay / change((r) => { r.s1.dry += 10; }), empty1: m0 - R.s1.prop, prop: R.s1.prop + R.s2.prop, dry: R.s1.dry + R.s2.dry + R.fairing, payload: R.payload, dry1: R.s1.dry, w1: R.s1.dry + R.s1.prop, w2: R.s2.dry + R.s2.prop }));''',
    os.path.join(ROOT, 'tools', 'phys.js')], capture_output=True, text=True, check=True).stdout)
NIGHT, NIGHT2, HOT = '#0B1730', '#22344F', '#FFC56B'


def bar(x, y, w, h, c, stroke=INK):
    return rect(x, y, w, h, c, stroke, 1.5, 3)


def person(x, y, h, c=ORANGE):
    """Standing on y, h high."""
    k = h / 100
    return (f'<g transform="translate({f(x)} {f(y)}) scale({k:.3f})">' + path('M-9 0 L-6 -46 H6 L9 0', stroke='#5E7686', w=11, extra='stroke-linecap="round" stroke-linejoin="round"')
            + path('M0 -50 V-74', stroke=c, w=23, extra='stroke-linecap="round"') + circ(0, -93, 9, '#EBC6A0') + '</g>')


def check(x, y, r=11, ok=True):
    return circ(x, y, r, '#2E7D46' if ok else '#B8441A', PAPER, 1.6) + (path(f'M{f(x - r * .45)} {f(y)} l{f(r * .35)} {f(r * .4)} l{f(r * .6)} {f(-r * .8)}', stroke=PAPER, w=2.6) if ok else path(f'M{f(x - r * .4)} {f(y - r * .4)} l{f(r * .8)} {f(r * .8)} m0 {f(-r * .8)} l{f(-r * .8)} {f(r * .8)}', stroke=PAPER, w=2.6))


def wheel(x, y, r, c, n=8, cls='spin'):
    """A pump or turbine wheel that turns."""
    import math
    b = ''.join(path(f'M{f(r * .25 * math.cos(a))} {f(r * .25 * math.sin(a))} Q{f(r * .7 * math.cos(a + .1))} {f(r * .7 * math.sin(a + .1))} {f(r * .88 * math.cos(a + .55))} {f(r * .88 * math.sin(a + .55))}', stroke=INK, w=max(2, r * .09)) for a in (i * 2 * math.pi / n for i in range(n)))
    return circ(x, y, r * 1.12, '#5C6B75') + f'<g transform="translate({f(x)} {f(y)})"><g class="{cls}">{circ(0, 0, r, c)}{b}{circ(0, 0, r * .24, STEEL)}</g></g>'


def pipe(d, c, w=14, flow=True):
    return path(d, stroke=INK, w=w + 4) + path(d, stroke=c, w=w) + (path(d, stroke='#FFFFFF', w=3, extra='class="run" stroke-dasharray="4 18" stroke-linecap="round" opacity=".85"') if flow else '')


def part(cx, base, s, p, first=True, second=True, nose=True):
    """Our rocket standing, or only some of its stages; heights stay those of the whole rocket."""
    return f'<g transform="translate({f(cx)} {f(base)}) rotate(-90)">{defs(p)}{Side(s, 0, 0, p).outside(first=first, second=second, nose=nose)}</g>'


SHARED = ('@keyframes lk-spin{to{transform:rotate(360deg)}}@keyframes lk-run{to{stroke-dashoffset:-44}}@keyframes lk-gas{0%{transform:translate(0,0);opacity:0}12%{opacity:1}45%{transform:translate(0,var(--m))}100%{transform:translate(var(--x),var(--y));opacity:.25}}'
          '@keyframes lk-pl{50%{opacity:.45}}@keyframes lk-fl{50%{transform:scale(.93,.86)}}@keyframes lk-up{0%{transform:scaleY(0)}}')


def publish_lesson(name, wide, tall, css=''):
    """Six wide and six upright pictures; css may use @ for the lesson's class."""
    a = f'.an-{name}'
    st = (f'{a} .sc{{display:none}}' + ''.join(f'{a}.c{i} .s{i}{{display:inline}}' for i in range(1, 7)) + SHARED
          + f'{a} .spin{{animation:lk-spin 1.6s linear infinite}}{a} .run{{animation:lk-run .7s linear infinite}}{a} .gs{{animation:lk-gas 1.4s linear infinite}}{a} .pl{{animation:lk-pl 1.2s ease-in-out infinite}}{a} .fl{{animation:lk-fl .22s ease-in-out infinite}}{a} .grow{{transform-box:fill-box;transform-origin:bottom;animation:lk-up 1s ease-out both}}'
          + css.replace('@@', '@').replace('~', a))
    body = lambda fs: ''.join(f'<g class="sc s{i}">{fn()}</g>' for i, fn in enumerate(fs, 1))
    wrap = lambda w, h, x: f'<svg class="{{{{an.cls}}}}" viewBox="0 0 {w} {h}" role="img" aria-label="{{{{an.alt}}}}"><style>{st}</style>{x}</svg>'
    print(f'{name}: drawings {publish(name, {name: wrap(1000, 440, body(wide)), name + "-m": wrap(500, 560, body(tall))}):,} bytes')
