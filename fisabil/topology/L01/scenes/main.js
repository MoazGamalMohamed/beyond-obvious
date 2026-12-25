// main.js: Lecture 1, list of the board pages; LEC.frame(t) returns the finished picture at second t
import * as B from 'board'; import GL from 'glyphs'; import TLJ from 'timeline';
import { scenes as s0 } from './s0.js'; import { scenes as s1 } from './s1.js'; import { scenes as sg, poster as gp } from './goat3d.js'; import { scenes as sl } from './lab3d.js'; import { scenes as s2 } from './s2.js'; import { scenes as s3 } from './s3.js'; import { scenes as s4 } from './s4.js'; import { scenes as s5 } from './s5.js'; import { scenes as s6 } from './s6.js'; import { loadCards } from './card.js';
const S = [...sl, ...s0, s1[0], ...sg, ...s1.slice(1), ...s2, ...s3, ...s4, ...s5, ...s6]; let cv, layer, sc = 1;
export const at = (id, f) => B.at(id, f); export const dur = TLJ.dur;
export async function init(s = 1) {
  await loadCards();
  sc = s; cv = document.getElementById('c'); for (const c of [cv, layer = document.createElement('canvas')]) { c.width = B.W * s; c.height = B.H * s; c.getContext('2d').setTransform(s, 0, 0, s, 0, 0); }
  B.setData(GL, TLJ); S.forEach((x, i) => { x.a = i && x.from ? B.at(x.from) - (x.lead ?? .5) : 0; }); S.forEach((x, i) => { x.b = i < S.length - 1 ? S[i + 1].a : TLJ.dur; });
}
export const layout = t => { B.spy.on = 1; B.spy.L = []; draw(t); B.spy.on = 0; const k = new Map(); for (const a of ['M', 'A']) for (const [n, i] of Object.entries(GL[a])) if (!k.has(i)) k.set(i, n); return B.spy.L.map(([i, b, a, p]) => [k.get(i) || '?', b.map(Math.round), +a.toFixed(2), +p.toFixed(2)]); };      // for engine/layout.js
export const mute = v => { B.spy.mute = v; };                                      // for engine/over.js
export const list = () => S.map(x => [x.n, x.a, x.b]);
const X = .45;                                                                    // seconds of cross-fade between two pages
export function draw(t) {
  B.setT(t); const c = cv.getContext('2d'); let i = S.findIndex((x, k) => t >= x.a && (t < x.b || k === S.length - 1)); if (i < 0) i = 0; const s = S[i];
  B.use(c); c.globalAlpha = 1; if (i && t < s.a + X && !s.cut) { S[i - 1].f(t); const l = layer.getContext('2d'); B.use(l); l.globalAlpha = 1; l.clearRect(0, 0, B.W, B.H); s.f(t); B.use(c); c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = B.ss(0, X, t - s.a); c.drawImage(layer, 0, 0); c.restore(); } else s.f(t);
}
export const frame = (t, ql = .92) => { draw(t); return cv.toDataURL('image/jpeg', ql); };
export const poster = (o, ql = .95) => { B.setT(0); B.use(cv.getContext('2d')); gp(o); return cv.toDataURL('image/jpeg', ql); };
