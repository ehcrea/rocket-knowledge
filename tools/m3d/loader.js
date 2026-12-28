// The 3D models are not in the page's script: core.js (the viewer) and one file for each family of rockets are fetched when a visitor
// opens a model. model3d.py fills in the files and, for each model, its family and its last peel step.
const H3D = (() => {
  const FILES = /*FILES*/, IDS = /*IDS*/, got = {}, busy = {}; let core = null;
  const get = (f) => got[f] || (got[f] = new Promise((ok, no) => {
    const s = document.createElement('script'); s.src = (window.RK_BASE || '../../') + FILES[f]; s.onload = ok; s.onerror = no; document.head.appendChild(s);
  }));
  const ready = (id) => !!core && core.has(id);
  function load(id) {
    const fam = IDS[id][0];
    return Promise.all([get('core'), get(fam)]).then(() => { core = core || window.RK3D.core(); if (!core.has(id)) core.add(window.RK3D[fam]); })
      .catch((e) => { delete got.core; delete got[fam]; throw e; }); // so that a second try asks again
  }
  return {
    get cw() { return core ? core.cw : 1000; }, get ch() { return core ? core.ch : 560; },
    need: load, // fetch a model without showing it
    has: (id) => !!IDS[id], ready, peelMax: (id) => (IDS[id] ? IDS[id][1] : 0),
    // After each render: draw the model the page asks for, or fetch it first; done(true or false) tells the page how that went.
    sync(st, id, name, pick, done) {
      if (!IDS[id] || ready(id) || !document.querySelector('canvas[data-m3d]')) { if (core) core.sync(st, id, name, pick); return; }
      if (busy[id]) return;
      busy[id] = true; load(id).then(() => true, () => false).then((ok) => { busy[id] = false; done(id, ok); });
    },
    zoomBy(f) { if (core) core.zoomBy(f); }, reset() { if (core) core.reset(); }, look(at, z) { if (core) core.look(at, z); }, lookPart(n, z) { if (core) core.lookPart(n, z); }, turnTo(a, b, c) { if (core) core.turnTo(a, b, c); },
  };
})();
