// kit.js: problem video 8. Its chain of six problems and the drawings its pages share (values = white, weights = orange, outputs = gold, right and small = green, wrong = red, sensitivities and derivatives = violet)
import * as B from 'board'; import { setChain, wr, fade, pop } from 'kit'; import { K, A, M, put, q, on, line, dot, ring, rrect, poly, alpha, cl, num, group } from 'board'; import SIM from 'sim';
export * from '../../L16/scenes/kit.js'; export { SIM };
import { bowl, DO, BO } from '../../L16/scenes/kit.js';
setChain([A`الفرق في الفرق`, A`البارامترات والحساب`, A`حرف التاء`, A`صغيران أم كبير؟`, A`المرور الخلفيّ`, A`عند الطرف`]);
export const MSG = K.p;
// the head of a problem: its number in a gold disc and its name
export const head = (n, m, id) => { const k = pop(id, 'w1', .5); if (k > 0) { dot(1790, 190, 52 * k, K.y); num(n, 1790, 215, 78 * k, { al: 'c', c: '#22303a' }); } wr(m, 1705, 215, 88, id, 'w2', { c: K.y }); };
export const ask = (m, y, id, f, o = {}) => { const p = fade(id, f); if (p <= 0) return; alpha(p, () => rrect(1836, y - 40, 12, 56, 6, o.c || K.y)); wr(m, 1810, y, o.z ?? 66, id, f, { c: K.w }); };
export const sumUp = (m1, m2, id, f1, f2) => { wr(A`الخلاصة`, 960, 190, 92, id, 'w1', { al: 'c', c: K.y }); wr(m1, 960, 890, 84, id, f1, { al: 'c' }); if (m2) wr(m2, 960, 1032, 76, id, f2, { al: 'c', c: K.y }); };
export const box = (m, x, y, W, H, z, k, c) => { if (k > 0) group(x, y, k, () => { rrect(-W / 2, -H / 2, W, H, 22, '#122730', { s: c, w: 7 }); put(m, 0, z * .34, z, { al: 'c', c }); }); };
export const bare = (m, x, y, W, H, z, k, c) => { if (k > 0) group(x, y, k, () => put(m, 0, z * .34, z, { al: 'c', c })); };   // an equation or a number: no frame
// a row of numbers in boxes, centres x + i d; a(i) = how far box i has come in; c = colour of its frame and number
export const seq = (V, x, y, d, a, c = K.w, o = {}) => V.forEach((v, i) => { const k = a(i); if (k <= 0) return; const S = o.S ?? d * .8, H = o.H ?? S * .72, C = typeof c === 'function' ? c(i) : c; alpha(cl(k), () => { rrect(x + i * d - S / 2, y - H / 2, S, H, 12, '#14252e', { s: C, w: 5 }); num(v, x + i * d, y + H * .24, H * .66, { al: 'c', c: C }); }); });
// the letter as it is written: a long flat dish and dots that are cut by the pen. D = how far each dot has come in [right, left, higher], o.b = 0: no dish
export const nib = (x, y, r, c = DO) => poly([[x, y - r], [x + r * 1.05, y], [x, y + r], [x - r * 1.05, y]], c);
export const letters = (x, y, w, D, o = {}) => { if (o.b !== 0 && o.b !== false) line(Array.from({ length: 41 }, (_, i) => { const t = i / 40 * Math.PI; return [x + w / 2 * Math.cos(t), y + w * .19 * Math.pow(Math.sin(t), .42)]; }), { c: o.c || BO, w: w * .075 }); [[.078, -.13], [-.078, -.13], [0, -.27]].forEach(([u, v], i) => { const k = D[i]; if (k > 0) nib(x + u * w, y + v * w, w * .066 * k, o.d || DO); }); };
export const bar = (x, y, W, H, k, c) => { rrect(x - W / 2, y - H * k, W, H * k, 8, c); };
