// play.js: plays a list of scenes. scene = {n: name, from: id of its first line, cue: place in that line ('w5' = fifth word; default its beginning), f: draws it, lead: seconds before it, cut: no cross-fade}
// frame(t) returns the finished picture at second t, a pure function of the time
import * as B from 'board'; import GL from 'glyphs'; import TLJ from 'timeline'; import { loadCards } from 'card';
const X = .45;                                                                    // seconds of cross-fade between two pages
export function play(S, o = {}) {                                                 // o.poster(opt) draws the cover of the video, o.over(t) something above every page (paper tags)
  let cv, layer; const at = (id, f) => B.at(id, f), dur = TLJ.dur;
  const init = async (s = 1) => {
    await loadCards(); if (o.load) await o.load();
    cv = document.getElementById('c'); for (const c of [cv, layer = document.createElement('canvas')]) { c.width = B.W * s; c.height = B.H * s; c.getContext('2d').setTransform(s, 0, 0, s, 0, 0); }
    B.setData(GL, TLJ); S.forEach((x, i) => { x.a = i && x.from ? B.at(x.from, x.cue ?? 0) - (x.lead ?? .5) : 0; }); S.forEach((x, i) => { x.b = i < S.length - 1 ? S[i + 1].a : TLJ.dur; });
  };
  const draw = t => {
    B.setT(t); const c = cv.getContext('2d'); let i = S.findIndex((x, k) => t >= x.a && (t < x.b || k === S.length - 1)); if (i < 0) i = 0; const s = S[i];
    B.use(c); c.globalAlpha = 1; if (i && t < s.a + X && !s.cut) { S[i - 1].f(t); const l = layer.getContext('2d'); B.use(l); l.globalAlpha = 1; l.clearRect(0, 0, B.W, B.H); s.f(t); B.use(c); c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = B.ss(0, X, t - s.a); c.drawImage(layer, 0, 0); c.restore(); } else s.f(t); if (o.over) { B.use(c); c.globalAlpha = 1; o.over(t); }
  };
  const layout = t => { B.spy.on = 1; B.spy.L = []; draw(t); B.spy.on = 0; const k = new Map(); for (const a of ['M', 'A']) for (const [n, i] of Object.entries(GL[a])) if (!k.has(i)) k.set(i, n); return B.spy.L.map(([i, b, a, p]) => [k.get(i) || '?', b.map(Math.round), +a.toFixed(2), +p.toFixed(2)]); };      // for layout.js
  const frame = (t, ql = .92) => { draw(t); return cv.toDataURL('image/jpeg', ql); }, poster = (q, ql = .95) => { B.setT(0); B.use(cv.getContext('2d')); o.poster(q); return cv.toDataURL('image/jpeg', ql); };
  return { at, dur, init, draw, frame, layout, poster, mute: v => { B.spy.mute = v; }, list: () => S.map(x => [x.n, x.a, x.b]) };                            // mute: for over.js
}
