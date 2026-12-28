// kit.js: problem video 9. Its chain of six problems and the drawings its pages share (state, true values and answers = gold, context = blue, surprise and gradient = orange, counting model = violet, right = green, wrong = red)
import * as B from 'board'; import { setChain, wr, fade, pop } from 'kit'; import { K, A, M, put, q, at, on, line, dot, ring, rrect, poly, alpha, cl, lerp, num, group } from 'board'; import SIM from 'sim';
export * from '../../L19/scenes/kit.js';
export { cell, loop, valley, ball, V } from '../../L18/scenes/kit.js';
export { SIM };
import { PAPER, INK } from '../../L19/scenes/kit.js';
setChain([A`إلى النقطة الثابتة`, A`كم يعيش التدرّج؟`, A`كتاب من أربع كلمات`, A`كم تخسر الثقة؟`, A`الترميز الحسابيّ`, A`كاتب أم ناسخ؟`]);
export const AN = K.y, GO = K.g, MSG = K.o;
// the head of a problem: its number in a gold disc and its name
export const head = (n, m, id) => { const k = pop(id, 'w1', .5); if (k > 0) { dot(1790, 190, 52 * k, K.y); num(n, 1790, 215, 78 * k, { al: 'c', c: '#22303a' }); } wr(m, 1705, 215, 88, id, 'w2', { c: K.y }); };
export const ask = (m, y, id, f, o = {}) => { const p = fade(id, f); if (p <= 0) return; alpha(p, () => rrect(1836, y - 40, 12, 56, 6, o.c || K.y)); wr(m, 1810, y, o.z ?? 72, id, f, { c: K.w }); };
export const sumUp = (m1, m2, id, f1, f2) => { wr(A`الخلاصة`, 960, 190, 92, id, 'w1', { al: 'c', c: K.y }); wr(m1, 960, 890, 84, id, f1, { al: 'c' }); if (m2) wr(m2, 960, 1032, 76, id, f2, { al: 'c', c: K.y }); };
export const box = (m, x, y, W, H, z, k, c) => { if (k > 0) group(x, y, k, () => { rrect(-W / 2, -H / 2, W, H, 22, '#122730', { s: c, w: 7 }); put(m, 0, z * .34, z, { al: 'c', c }); }); };
// a coin that turns about its horizontal axis: t = angle; its two sides are the picture and the writing
export const coin = (x, y, r, t, k = 1) => { if (k <= 0) return; const s = Math.cos(t), h = Math.max(.05, Math.abs(s)), g = B.g; group(x, y, k, () => { g.save(); g.scale(1, h); dot(0, 0, r, s > 0 ? '#e9bd4a' : '#c9973a'); ring(0, 0, r * .86, { c: '#8a6420', w: 7 }); put(s > 0 ? A`صورة` : A`كتابة`, 0, r * .18, r * .56, { al: 'c', c: '#4a3208' }); g.restore(); }); };
// what a player says: a bubble whose tail points down
export const bubble = (m, x, y, W, H, z, k, c = K.w) => { if (k > 0) group(x, y, Math.min(k, 1.05), () => { poly([[-40, H / 2 - 4], [30, H / 2 - 4], [-60, H / 2 + 58]], c); rrect(-W / 2, -H / 2, W, H, 34, c); put(m, 0, z * .32, z, { al: 'c', c: INK }); }); };
// the sign of the space, and a card that holds it
export const gap = (x, y, w, c) => line([[x - w / 2, y - w * .22], [x - w / 2, y + w * .12], [x + w / 2, y + w * .12], [x + w / 2, y - w * .22]], { c, w: w * .13 });
export const gapCard = (x, y, z, k, o = {}) => { if (k > 0) group(x, y, Math.min(k, 1.1), () => { rrect(-z * .62, -z * .725, z * 1.24, z * 1.45, z * .18, o.f || PAPER, { s: o.c || '#b9a878', w: o.c ? 8 : 3 }); gap(0, z * .2, z * .6, INK); }); };
// a bar that stands on y
export const bar = (x, y, W, h, c) => { if (h > 0) rrect(x - W / 2, y - h, W, h, Math.min(10, h / 2), c); };
// the ruler of the fifth problem: [letter, where its piece starts, how long it is, colour]
export const LS = [[A`ر`, 0, .1, '#4d8a56'], [A`م`, .1, .2, '#a86a34'], [A`ل`, .3, .3, '#7a5b9c'], [A`ا`, .6, .4, '#2f6f88']];
export const rule = (x0, y, W, H, z, a, hit = -1, lit = 0) => { LS.forEach(([m, s, w, c], i) => { const k = a(i); if (k > 0) alpha(k, () => { rrect(x0 + s * W + 3, y - H / 2, w * W - 6, H, 8, c); put(m, x0 + (s + w / 2) * W, y + z * .3, z, { al: 'c' }); }); }); if (hit >= 0 && lit > 0) alpha(lit, () => { const [, s, w] = LS[hit]; rrect(x0 + s * W + 3, y - H / 2, w * W - 6, H, 8, null, { s: K.y, w: 11 }); }); };
