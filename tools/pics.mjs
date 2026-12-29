// The small pictures on the cards: pics/*.webp, taken from our own lessons, drawings and the game with Google Chrome (macOS).
//   python3 -m http.server 8767 &   node tools/pics.mjs [names…]      then tools/all.sh
// lesson: id, step, how far right the middle lies (0 to 1). game: exercise, seconds of flight, view (or [turn, tip, distance]).
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
const ROOT = path.resolve(import.meta.dirname, '..'), URL0 = 'http://localhost:8767/', want = process.argv.slice(2);
const LESSON = { push: [1, .5], engine: [6, .5], nozzle: [3, .5], fuels: [1, .5], equation: [2, .5], stages: [3, .5], climb: [4, .5], land: [6, .5], light: [2, .5], heat: [3, .3], fall: [3, .1], orbits: [1, .5], change: [2, .1], home: [4, .5], dock: [5, .5], living: [1, .5], moon: [4, .9] };
const GAME = { lift: [3.4, [0.42, 0.02, 125]], tip: [24, [0.3, 0.1, 105]], stage: [22, [0.2, 0.2, 95]], orbit: [420, [0.5, 0.3, 48]], higher: [30, [0.5, 0.45, 38]], own: [70, [-0.5, 0.2, 110]], home: [2560, [0.5, 0.35, 150]], land: [129.5, [0.6, 0.24, 120]], dock: [7345, [-0.72, 0.3, 120]], moon: [676, [-0.6, 0.2, 170]], hero: [5, [0.5, 0.05, 205]] };
const PAGE = { build: ['#build', '.rb svg'], nozzle: ['#nozzle', '.orb svg'], orbit: ['#orbit/push', '.orb svg'], rockets: ['#rockets/reusable/cut', '.pic svg'], history: ['#history/apollo11', '.shot svg'], world: ['#rockets/world', '.yard'], agencies: ['#agencies/tiangong', '.film .shot svg'] };
const jobs = [...Object.entries(LESSON).map(([k, v]) => ['lesson-' + k, `#learn/${k}/${v[0]}`, '.lsn svg', v[1]]), ...Object.entries(PAGE).map(([k, v]) => ['page-' + k, v[0], v[1], .5]), ...Object.entries(GAME).map(([k, v]) => [k === 'hero' ? k : 'fly-' + k, '#space/' + (k === 'hero' ? 'lift' : k), null, v])].filter((j) => !want.length || want.includes(j[0]));
async function worker(n, list) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'rkp')), port = 9850 + n, chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', '--remote-debugging-port=' + port, '--user-data-dir=' + dir, '--no-first-run', '--hide-scrollbars', 'about:blank'], { stdio: 'ignore' }), nap = (ms) => new Promise((r) => setTimeout(r, ms));
  try {
    let at; for (let i = 0; i < 80 && !at; i++) { try { at = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find((x) => x.type === 'page'); } catch { /* not up yet */ } await nap(120); }
    const ws = new WebSocket(at.webSocketDebuggerUrl); await new Promise((r) => { ws.onopen = r; }); let id = 0; const wait = new Map(); ws.onmessage = (e) => { const m = JSON.parse(e.data); if (m.id) { wait.get(m.id)(m.result || m); wait.delete(m.id); } };
    const send = (method, params = {}) => new Promise((ok) => { wait.set(++id, ok); ws.send(JSON.stringify({ id, method, params })); }), js = async (x) => { const r = await send('Runtime.evaluate', { expression: `(async () => {${x}})()`, awaitPromise: true, returnByValue: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception.description); return r.result.value; };
    await send('Page.enable'); await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: 'reduce' }] });
    for (const [name, hash, sel, how] of list) {
      await send('Emulation.setDeviceMetricsOverride', { width: name === 'hero' ? 1920 : 1280, height: 720, deviceScaleFactor: 1, mobile: false }); await send('Page.navigate', { url: 'about:blank' }); await send('Page.navigate', { url: URL0 + hash }); for (let i = 0; i < 60; i++) { await nap(120); try { if (await js(`return !!document.querySelector('${sel || '.rkg [data-e=start]'}')`)) break; } catch { /* still loading */ } } await nap(sel ? 400 : 900); let clip;
      if (sel) {
        const r = await js(`const s = document.createElement('style'); s.textContent = '${sel} text,${sel} .num,.scene .yr{display:none!important}.top{display:none!important}'; document.head.append(s); const e = document.querySelector('${sel}'); e.scrollIntoView({ block: 'center' }); await new Promise((r) => setTimeout(r, 250)); const b = e.getBoundingClientRect(); return [b.x + scrollX, b.y + scrollY, b.width, b.height];`);
        const w = Math.min(r[2], r[3] * 16 / 9), h = w * 9 / 16; clip = { x: r[0] + (r[2] - w) * how, y: r[1] + (r[3] - h) / 2, width: w, height: h, scale: 560 / w };
      } else {
        await js(`const A = GAME.api, G = A.G; document.querySelector('.rkg').classList.add('max'); document.querySelector('[data-e=start]').click(); G.pause = true; const pl = A.demo[G.ex] || ASCENT.pilot, s0 = G.S.t; if (G.S.phase === 'pad') ASCENT.act.launch(G.S); let n = 0; while (G.S.t - s0 < ${how[0]} && G.S.phase !== 'end' && n++ < 4e5) { pl(G.S); (G.S.fly || ASCENT.step)(G.S); } G.S.old = null; G.arm = 1; for (const q of ['ui', 'hud']) document.querySelector('[data-e=' + q + ']').style.display = 'none'; G.hand = true; [G.yaw, G.tip, G.dist] = ${JSON.stringify(how[1])}; G.dist *= G.ship.size || 1; dispatchEvent(new Event('resize')); await new Promise((r) => setTimeout(r, 900)); G.shift = 0; G.fit = 1; G.want = [${name === 'hero' ? -0.12 : 0}, 1]; await new Promise((r) => setTimeout(r, 500));`);
        clip = name === 'hero' ? { x: 64, y: 40, width: 1280, height: 640, scale: 1 } : { x: 0, y: 0, width: 1280, height: 720, scale: 560 / 1280 };
      }
      const shot = await send('Page.captureScreenshot', { format: 'webp', quality: 68, clip, captureBeyondViewport: !!sel }); fs.writeFileSync(path.join(ROOT, 'pics', name + '.webp'), Buffer.from(shot.data, 'base64'));
    }
    ws.close();
  } finally { chrome.kill(); await nap(300); fs.rmSync(dir, { recursive: true, force: true }); }
}
fs.mkdirSync(path.join(ROOT, 'pics'), { recursive: true });
const N = Math.min(4, jobs.length); await Promise.all(Array.from({ length: N }, (_, i) => worker(i, jobs.filter((_, j) => j % N === i))));
let sum = 0; for (const f of fs.readdirSync(path.join(ROOT, 'pics'))) sum += fs.statSync(path.join(ROOT, 'pics', f)).size; console.log(`${jobs.length} pictures taken; all together ${(sum / 1024).toFixed(0)} kB`);
