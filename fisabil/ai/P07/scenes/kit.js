// kit.js: problem video 7. The six sick networks as a chain, and the drawings its pages share (sick = red, cured = green, what we expected = gold, weights = orange, signal = blue)
import * as B from 'board'; import { setChain, wr, fade, pop } from 'kit'; import { K, A, M, put, q, on, line, arrow, dot, ring, rrect, poly, alpha, cl, lerp, num, group, clip } from 'board'; import SIM from 'sim';
export * from '../../L14/scenes/kit.js'; export { SIM };
import { plot } from '../../L14/scenes/kit.js';
setChain([A`الصامتة`, A`المتهوّرة`, A`التي تاهت`, A`رأت الامتحان`, A`المرض الآخر`, A`تتبع جيرانها`]);
export const SICK = K.r, WELL = K.g, GO = K.g;
// the head of a problem: its number in a gold disc and its name
export const head = (n, m, id) => { const k = pop(id, 'w1', .5); if (k > 0) { dot(1790, 190, 52 * k, K.y); num(n, 1790, 215, 78 * k, { al: 'c', c: '#22303a' }); } wr(m, 1705, 215, 88, id, 'w2', { c: K.y }); };
export const ask = (m, y, id, f, o = {}) => { const p = fade(id, f); if (p <= 0) return; alpha(p, () => rrect(1836, y - 40, 12, 56, 6, o.c || K.y)); wr(m, 1810, y, o.z ?? 66, id, f, { c: K.w }); };
export const sumUp = (m1, m2, id, f1, f2) => { wr(A`الخلاصة`, 960, 190, 92, id, 'w1', { al: 'c', c: K.y }); wr(m1, 960, 890, 84, id, f1, { al: 'c' }); wr(m2, 960, 1020, 76, id, f2, { al: 'c', c: K.y }); };
// the chart of a patient: a clipboard with the loss against the steps. C = list of [values, colour, how far it is drawn]; top = largest loss shown; n = number of steps
const NS = { 60: M`60`, 600: M`600`, 1000: M`1000`, 1500: M`1500` };
export const chart = (C, o = {}) => { const top = o.top ?? 3, [x, y, W, H] = [220, 300, 900, 560], n = o.n ?? 1000; rrect(90, 190, 1100, 790, 26, '#2b2320', { s: '#5a463a', w: 6 }); rrect(500, 160, 280, 70, 18, '#8c9aa3'); dot(640, 180, 12, '#2b2320');
  const F = plot(x, y, W, H, [0, n, 0, top], { gx: [[0, M`0`], [n, NS[n]]], gy: o.gy || [[0, M`0`], [1, M`1`], [2, M`2`], [3, M`3`]], z: 46 }); put(A`الخسارة`, x, y - 22, 50, { al: 'l', c: K.s }); put(A`الخطوات`, x + W / 2, y + H + 66, 50, { al: 'c', c: K.s });
  if (o.ln) line([[x, F.Y(Math.log(10))], [x + W, F.Y(Math.log(10))]], { c: K.y, w: 4, dash: [16, 14], a: .7 }); C.forEach(([v, c, p, m]) => { if (p > 0) clip(x, y, W, H, () => line(v.map((s, i) => [x + (i + .5) / (m || v.length) * W, F.Y(s)]), { c, w: 8, p: cl(p) })); }); return F; };
// a written result in a coloured frame
export const box = (m, x, y, W, H, z, k, c) => { if (k > 0) group(x, y, k, () => { rrect(-W / 2, -H / 2, W, H, 22, '#122730', { s: c, w: 7 }); put(m, 0, z * .34, z, { al: 'c', c }); }); };
export const bare = (m, x, y, W, H, z, k, c) => { if (k > 0) group(x, y, k, () => put(m, 0, z * .34, z, { al: 'c', c })); };   // an equation or a number: no frame
