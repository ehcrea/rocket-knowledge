// Clumsy pilots, to find out whether a person could fly this: they look at the dial only now and then, react late, misread it and hold
// a key too long or too short. Not proof that people can; tools/tests/launch.test.mjs uses them as a warning light.
export const rand = (n) => () => { n = (n + 0x6D2B79F5) | 0; let t = Math.imul(n ^ (n >>> 15), 1 | n); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const RAD = Math.PI / 180;
export function person(A, seed, o = {}) {
  const r = rand(seed), k = o.clumsy || 1, S = A.start(); S.help = o.help !== false;
  let look = 0, press = 0, release = 0, dir = 0, wait = 0, tip = (o.marks === false ? 4 + 5 * r() : 0) * RAD, aim = null;
  const pilot = (S) => {
    const t = S.t + S.count, n = A.next(S);
    if (n === 'launch') A.act.launch(S);
    if (n === 'drop') { wait = wait || t + 1 + 5 * r() * k; if (t > wait) A.act.drop(S); }
    if (S.phase === 'push' && !S.help && S.on && A.look(S).peri > 170000) { wait = wait > t - 60 ? wait : t + r() * k; if (t > wait) A.act.engine(S); }
    if (t > look && t > release) {
      look = t + (0.4 + 1.2 * r()) * k; const L = A.look(S);
      if (o.marks !== false) aim = A.mark(S, L);
      // without the green mark: tip once, then follow the little arrow that shows the way the rocket flies; later aim for 200 km by the height
      else aim = S.phase === 'pad' || S.t < 13 ? 0 : S.phase === 'up' ? (S.t < 25 ? tip : L.wind) : S.phase === 'coast' ? 80 * RAD : (90 - A.clamp((200000 - L.h) / 2500 + (60 - L.vr) / 12 , -8, 45)) * RAD;
      const e = A.wrap(aim - L.tilt) + (r() - 0.5) * 3 * RAD * k;
      if (Math.abs(e) > 1.5 * RAD && !(S.help && S.phase === 'up' && S.tipped && S.t > 26)) { dir = Math.sign(e); press = t + (0.25 + 0.3 * r()) * k; release = press + Math.min(6, Math.abs(e) / ((S.k ? 4 : 2.5) * RAD) * (0.6 + 0.8 * r())); }
    }
    S.cmd.turn = t > press && t < release ? dir : 0;
  };
  while (S.phase !== 'end' && !S.seen && S.t < 1500 && !(S.k && S.prop[1] <= 0 && !S.seen)) { pilot(S); A.step(S); }
  const L = A.look(S); return { ok: !!S.seen && L.peri > A.SAFE, S, L };
}
