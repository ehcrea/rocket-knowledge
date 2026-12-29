"""Shared helpers for the translation scripts."""
import glob, json, os, re, subprocess
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(HERE, '..', '..', 'design', 'project', 'Main.dc.html')
LANGS = ['tr', 'nl', 'de']


def hkey(text):
    """FNV-1a over UTF-16 code units, base 36: the same as hkey() in the page."""
    h = 0x811c9dc5
    b = text.encode('utf-16-le')
    for i in range(0, len(b), 2):
        h ^= b[i] | (b[i + 1] << 8)
        h = (h * 0x01000193) & 0xffffffff
    digits = '0123456789abcdefghijklmnopqrstuvwxyz'
    out = ''
    while True:
        h, r = divmod(h, 36)
        out = digits[r] + out
        if h == 0:
            return out


def esc(text):
    return text.replace('\\', '\\\\').replace('\t', '\\t').replace('\n', '\\n')


def unesc(text):
    return re.sub(r'\\(.)', lambda m: {'t': '\t', 'n': '\n', '\\': '\\'}.get(m.group(1), m.group(1)), text)


class Texts(HTMLParser):
    """The English a visitor sees in a piece of HTML or SVG: text and labels, without the {{holes}}. As say() in dc-runtime.js."""
    def __init__(self):
        super().__init__()
        self.out, self.skip = [], 0

    def add(self, x):
        x = (x or '').strip()
        if '{{' not in x and re.search(r'[^\W\d_]', x):
            self.out.append(x)

    def handle_starttag(self, tag, attrs):
        self.skip += tag in ('style', 'script')
        for k, v in attrs:
            if k in ('aria-label', 'title', 'placeholder', 'alt'):
                self.add(v)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        self.skip -= tag in ('style', 'script')

    def handle_data(self, d):
        if not self.skip:
            self.add(d)


def texts(code):
    p = Texts()
    p.feed(code)
    p.close()
    return p.out


# The data tables, in reading order: [section, text]
TABLES = r"""
const fs = require('fs'), vm = require('vm'), logic = fs.readFileSync(0, 'utf8'), out = [];
const ctx = { console, location: { hash: '' }, DCLogic: class {} }; ctx.window = ctx; vm.createContext(ctx);
vm.runInContext(logic + ';globalThis.K = { ROCKETS, LESSONS, GLOSS, TABS, EXERCISES, VIEWS, PEEL, DEEP, ASK, PICKS, SLIDES, GOALS, ORB_GOALS, NOZ_GOALS, PATH, LABS, ERAS, HISTORY, WORLD, WSORT, WSHOW, WLAND, SEE, AGENCIES, PROGS, MORE };', ctx);
const K = ctx.K, add = (sec, ...x) => x.flat(9).forEach((s) => { if (s) out.push([sec, s]); });
add('nozzle lab', K.NOZ_GOALS.map((x) => x[0]), 'Nozzle lab');
add('front page', K.PATH.map((x) => x.slice(1)), K.LABS.map((x) => x.slice(1)));
add('orbit lab', K.ORB_GOALS.map((x) => x[0]), 'Orbit lab', ['Newton’s cannon', 'Forwards and backwards', 'Two pushes forwards: {x} and {y} m/s.', 'Two pushes backwards: {x} and {y} m/s.']);
add('builder', Object.values(K.PICKS).map((p) => [p[0], p[1].map((x) => x[1])]), K.SLIDES.map((x) => x[1]), K.GOALS.map((x) => x[0]), 'Rocket builder', ['The only stage: {v} km/s', 'First stage: {v} km/s', 'Second stage: {v} km/s', 'Third stage: {v} km/s']);
add('ui', K.VIEWS.map((x) => x[1]), K.PEEL, K.ASK, ['Taken apart', 'Whole spacecraft', 'Whole rocket', 'Whole engine', 'Fly it home'], K.TABS.map((x) => x.slice(1)), K.EXERCISES.map((x) => x.slice(1, 3)));
for (const R of K.ROCKETS) { add('rocket ' + R.id, R.label, R.title, R.kicker, R.intro, R.facts); R.list.forEach((n, i) => add('rocket ' + R.id, n, R.text[i])); }
for (const L of K.LESSONS) { add('lesson ' + L.id, L.group, L.title, L.lead, L.steps, L.alt, L.storyTitle, L.story, L.questions.map((q) => [q.q, q.a, q.why]), L.eqs.map((e) => e[1]), L.syms.map((e) => e[1])); add('lesson ' + L.id, K.DEEP[L.id].calc.map((c) => c[1])); }
add('history', K.ERAS.map((x) => x[1]), 'History', 'Which of these came first?'); for (const h of K.HISTORY) add('history', /[a-z]/.test(h[2]) ? h[2] : '', h[4], h[5], h[6]);
add('world', 'Rockets of the world', K.SEE.map((x) => x.slice(2)), K.WSORT.map((x) => x[1]), K.WSHOW.map((x) => x[1]), K.WLAND.map((x) => x[1])); for (const w of K.WORLD) add('world', w[1], w[2].split(', '), w[11]);
add('agencies', 'Who flies to space?', K.AGENCIES.map((a) => [a[1], a[2], a[4], a[5]]), K.PROGS.map((p) => [p[2], p[7]]), K.MORE.map((m) => [m[0], m[3]]));
for (const g of K.GLOSS) add('glossary', g[1], g[2]);
process.stdout.write(JSON.stringify(out));
"""


def english_strings():
    """All English strings shown on the page, in reading order, as (section, text)."""
    s = open(MAIN, encoding='utf-8').read()
    body = re.sub(r'<helmet>.*?</helmet>', '', re.search(r'<x-dc>(.*?)</x-dc>', s, re.S).group(1), flags=re.S)
    logic = re.search(r'<script[^>]*data-dc-script[^>]*>(.*?)</script>', s, re.S).group(1)
    raw = [('ui', x) for x in texts(body)]
    raw += [('ui', m.replace("\\'", "'")) for m in re.findall(r"\bt[f]?\('((?:[^'\\]|\\.)*)'", logic)]
    game = open(os.path.join(HERE, '..', 'game', 'launch.js'), encoding='utf-8').read()
    raw += [('game', m) for m in re.findall(r"\bt[f]?\('((?:[^'\\]|\\.)*)'", game)]
    raw += json.loads(subprocess.run(['node', '-e', TABLES], input=logic, capture_output=True, text=True, check=True).stdout)
    for f in sorted(glob.glob(os.path.join(HERE, '..', '..', 'draw', '*.js'))):   # the words in the drawings
        js = open(f, encoding='utf-8').read()
        for svg in json.loads(js[js.index('{}, {') + 4:js.rindex(');')]).values():
            raw += [('drawing ' + os.path.basename(f)[:-3], x) for x in texts(svg)]
    seen, out = set(), []
    for sec, text in raw:
        if text not in seen:
            seen.add(text)
            out.append((sec, text))
    return out


def read_tsv(path):
    d = {}
    if not os.path.exists(path):
        return d
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        if not line or line.startswith('#'):
            continue
        key, _, text = line.partition('\t')
        d[key] = unesc(text)
    return d
