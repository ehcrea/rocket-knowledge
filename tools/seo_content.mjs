// node tools/seo_content.mjs <Main.dc.html>  ->  JSON on stdout: the page's text per language.
// Runs the page logic outside the browser (DOM stubbed) and reads its data in each language,
// so tools/build.py can write plain HTML that search engines and link previews can read.
import fs from 'node:fs';
import vm from 'node:vm';
import path from 'node:path';

const src = fs.readFileSync(process.argv[2], 'utf8');
const logic = src.match(/<script[^>]*data-dc-script[^>]*>([\s\S]*?)<\/script>/)[1];
const stub = new Proxy(function () {}, { get: (t, k) => (k === Symbol.toPrimitive ? () => '' : stub), apply: () => stub, construct: () => stub });
const ctx = {
  document: stub, history: stub, console,
  localStorage: { getItem() { return null; }, setItem() {} },
  navigator: { language: 'en' }, location: { hash: '', search: '' },
  setTimeout() {}, requestAnimationFrame() {}, DCLogic: class {},
};
ctx.window = ctx;
vm.createContext(ctx);
for (const l of ['tr', 'nl', 'de']) { const f = path.join(path.dirname(process.argv[2]), '../../lang', l + '.js'); if (fs.existsSync(f)) vm.runInContext(fs.readFileSync(f, 'utf8'), ctx); } // tools/i18n/embed.py
vm.runInContext(logic + '\n;globalThis.__rk = { ROCKETS, GLOSS, LANGS, LESSONS, HISTORY, seoText, t, setLang: (l) => { LANG = l; } };', ctx);
const K = ctx.__rk;

const out = {};
for (const [lang] of K.LANGS) {
  K.setLang(lang);
  const t = K.t;
  out[lang] = {
    seo: K.seoText(),
    h: { rockets: t('Rockets'), learn: t('How it works'), history: t('History'), gloss: t('Glossary'), quiz: t('Quiz'), site: t('Rocket Knowledge') },
    rockets: K.ROCKETS.map((s) => ({ id: s.id, title: t(s.title), intro: t(s.intro), parts: s.list.map((p) => t(p)) })),
    lessons: K.LESSONS.map((l) => ({ id: l.id, title: t(l.title), steps: l.steps.map(([h, p]) => [t(h), t(p)]) })),
    history: K.HISTORY.map(([id, , year, , title, text]) => ({ id, year: t(year), title: t(title), text: t(text) })),
    gloss: K.GLOSS.map(([id, term, def]) => ({ id, term: t(term), def: t(def) })),
  };
}
process.stdout.write(JSON.stringify(out));
