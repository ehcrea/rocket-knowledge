// "Read to me" in the History: which texts are read, and cutting the recordings into one file for each text.
//
//   node tools/voice.mjs takes en [sputnik]           the takes to record, as JSON: one for each moment
//   node tools/voice.mjs cut en sputnik take.mp3      cut a recorded take, then list it in the design file
//   node tools/voice.mjs cut en folder/               the same for every folder/<moment>.mp3
//   node tools/voice.mjs list                         only refresh the list in the design file
//
// Recorded with ElevenLabs, model eleven_v4 with its own default settings; the voices are in tools/voice.json.
// A take starts with [warmly] and has [long pause] and a new line between its texts. MP3, 44.1 kHz, 128 kbps, mono.
// The site itself never contacts that service: it only plays the files in voice/.
import fs from 'node:fs';
import os from 'node:os';
import { execFileSync } from 'node:child_process';

const root = new URL('../', import.meta.url), MAIN = new URL('design/project/Main.dc.html', root), LANGS = ['en', 'tr', 'nl', 'de'], [cmd, lang, ...rest] = process.argv.slice(2);
const fail = (x) => { throw new Error(x); }, html = () => fs.readFileSync(MAIN, 'utf8'), H = html();
const hkey = new Function(/function hkey\(str\)\{.*\}/.exec(H)[0] + '; return hkey;')();
const [HISTORY, talk] = new Function(H.slice(H.indexOf('const HISTORY = ['), H.indexOf('\n];', H.indexOf('const HISTORY = [')) + 3) + '\n' + /const talk = .*/.exec(H)[0] + '\nreturn [HISTORY, talk];')();
const table = (l) => new Map(fs.readFileSync(new URL(`tools/i18n/${l}.tsv`, root), 'utf8').split('\n').filter((x) => x.includes('\t')).map((x) => x.split('\t')));
const T = Object.fromEntries(LANGS.map((l) => [l, l === 'en' ? new Map() : table(l)]));
export const texts = (l) => HISTORY.map((x) => ({ id: x[0], lines: talk(x, (s) => T[l].get(hkey(s)) || s) }));
// Units are written in full, and two numbers in a row get a comma, for the voice only; the page and the file names keep the text as shown.
const UNIT = { en: { km: 'kilometres', cm: 'centimetres', kg: 'kilograms', m: 'metres', t: 'tonnes' }, tr: { km: 'kilometre', cm: 'santimetre', kg: 'kilogram', m: 'metre', t: 'ton' }, nl: { km: 'kilometer', cm: 'centimeter', kg: 'kilogram', m: 'meter', t: 'ton' }, de: { km: 'Kilometer', cm: 'Zentimeter', kg: 'Kilogramm', m: 'Meter', t: 'Tonnen' } };
const say = (l, x) => x.replace(/(\d) (km|cm|kg|m|t)(?![\p{L}\d])(’(?=\p{L}))?/gu, (z, n, u) => n + ' ' + UNIT[l][u]).replace(/(\d) (?=\d)/g, '$1, ');
const take = (l, x) => '[warmly] ' + x.lines.map((s) => say(l, s)).join(' [long pause]\n');
const path = (l, x) => new URL(`voice/${l}/${hkey(x)}.mp3`, root);
function list(){
  const V = {};
  for (const l of LANGS) { const all = [...new Set(texts(l).flatMap((s) => s.lines))], K = all.filter((x) => fs.existsSync(path(l, x))).map(hkey); if (K.length) V[l] = K; console.log(`${l}: ${K.length} of ${all.length} texts recorded`); }
  fs.writeFileSync(MAIN, html().replace(/\/\*voice\*\/.*?\/\*end voice\*\//, () => '/*voice*/{' + Object.entries(V).map(([l, K]) => `${l}: '${K.join(' ')}'`).join(', ') + '}/*end voice*/'));
}
// One take of a moment, cut at its longest pauses. MP3 frames are copied as they are, so nothing is encoded again.
function cut(id, src){
  const T = texts(lang).find((x) => x.id === id); if (!T || !src) fail('Use: node tools/voice.mjs cut <lang> <moment> <take.mp3>');
  const lines = T.lines.map((x) => say(lang, x));
  const wav = `${os.tmpdir()}/voice-cut-${process.pid}.wav`; execFileSync('afconvert', ['-f', 'WAVE', '-d', 'LEI16', '-c', '1', src, wav]);
  const w = fs.readFileSync(wav); fs.unlinkSync(wav);
  const rate = w.readUInt32LE(24), at = w.indexOf('data', 36, 'latin1') + 8, n = (w.length - at) >> 1, step = Math.round(rate / 100), loud = [];
  for (let i = 0; i + step <= n; i += step) { let e = 0; for (let j = 0; j < step; j++) { const v = w.readInt16LE(at + 2 * (i + j)) / 32768; e += v * v; } loud.push(Math.sqrt(e / step) > 0.006); }
  for (let i = 0, j; i < loud.length; i = j) { for (j = i + 1; j < loud.length && loud[j] === loud[i]; j++); if (loud[i] && j - i < 4) loud.fill(false, i, j); } // a click in a pause is not speech
  // Which pauses lie between texts: those that make every part about as long as its text, long pauses first.
  const a = loud.indexOf(true), b = loud.lastIndexOf(true) + 1, gaps = []; let g = -1;
  for (let i = a; i < b; i++) { if (!loud[i]) { if (g < 0) g = i; } else if (g >= 0) { if (i - g > 12) gaps.push([g, i]); g = -1; } }
  const N = lines.length, P = gaps.length + 1; if (P < N) fail('Fewer pauses than texts; nothing was cut.');
  const long = (x) => x.length + 4 * (x.match(/\d/g) || []).length; // 1957 is short to write and long to say
  const sum = [0]; for (let i = 0; i < P; i++) sum.push(sum[i] + (i < P - 1 ? gaps[i][0] : b) - (i ? gaps[i - 1][1] : a));
  const rate100 = sum[P] / long(lines.join('')), C = [[0]], from = [];
  for (let t = 1; t <= N; t++) { C[t] = []; from[t] = []; for (let e = t; e <= P; e++) for (let q = t - 1; q < e; q++) {
    if (C[t - 1][q] === undefined) continue;
    const c = C[t - 1][q] + 4 * Math.log((sum[e] - sum[q] + 5) / (rate100 * (long(lines[t - 1]) + 3) + 5)) ** 2 - (e === P ? 0 : Math.log((gaps[e - 1][1] - gaps[e - 1][0]) / 50));
    if (C[t][e] === undefined || c < C[t][e]) { C[t][e] = c; from[t][e] = q; } } }
  const K = []; for (let t = N, e = P; t > 0; t--) { const q = from[t][e], f = (sum[e] - sum[q]) / (rate100 * (long(lines[t - 1]) + 3)); if (f < 0.55 || f > 1.7) fail(`"${lines[t - 1]}" would be ${f.toFixed(1)} times as long as expected; nothing was cut.`); e = q; if (t > 1) K.unshift(gaps[q - 1]); }
  const half = (x) => (x[1] - x[0]) / 200, parts = lines.map((x, i) => [i ? K[i - 1][1] / 100 - Math.min(0.12, half(K[i - 1])) : a / 100 - 0.12, i < N - 1 ? K[i][0] / 100 + Math.min(0.25, half(K[i])) : b / 100 + 0.25]);
  const mp3 = fs.readFileSync(src), F = [], KB = [0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320];
  let p = mp3.toString('latin1', 0, 3) === 'ID3' ? 10 + ((mp3[6] << 21) | (mp3[7] << 14) | (mp3[8] << 7) | mp3[9]) : 0;
  while (p + 4 <= mp3.length && mp3[p] === 255 && (mp3[p + 1] & 0xfe) === 0xfa) { const size = Math.floor(144000 * KB[mp3[p + 2] >> 4] / [44100, 48000, 32000][(mp3[p + 2] >> 2) & 3]) + ((mp3[p + 2] >> 1) & 1); if (!/Xing|Info/.test(mp3.toString('latin1', p, p + 60))) F.push([p, p + size]); p += size; }
  if (Math.abs(F.length * 1152 / rate - n / rate) > 0.2) fail('Could not read the MP3 frames; nothing was cut.');
  fs.mkdirSync(new URL(`voice/${lang}/`, root), { recursive: true });
  lines.forEach((x, i) => { const [s, e] = parts[i].map((q) => Math.max(0, Math.min(F.length - 1, Math.round(q * rate / 1152)))); fs.writeFileSync(path(lang, T.lines[i]), mp3.subarray(F[s][0], F[e][1])); });
  console.log(`${lang} ${id}: ${parts.map((p) => (p[1] - p[0]).toFixed(1)).join(' + ')} s, pauses ${K.map((x) => ((x[1] - x[0]) / 100).toFixed(1)).join(', ')} s`);
}
if (cmd === 'takes' && LANGS.includes(lang)) console.log(JSON.stringify(texts(lang).filter((x) => !rest[0] || x.id === rest[0]).map((x) => ({ id: x.id, text: take(lang, x) })), null, 1));
else if (cmd === 'cut' && LANGS.includes(lang) && rest[0]) {
  const D = rest[1] ? [[rest[0], rest[1]]] : fs.readdirSync(rest[0]).filter((f) => f.endsWith('.mp3')).map((f) => [f.slice(0, -4), rest[0].replace(/\/?$/, '/') + f]);
  for (const [id, src] of D) try { cut(id, src); } catch (e) { console.error(`${lang} ${id}: ${e.message}`); process.exitCode = 1; }
  list();
} else if (cmd === 'list') list();
else if (cmd) { console.error('Use: node tools/voice.mjs takes|cut <en|tr|nl|de> ..., or list'); process.exitCode = 1; }
