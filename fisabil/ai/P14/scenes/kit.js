// kit.js: problem video 14. Its chain of six problems and the drawings its pages share (question and answers = gold, right = green, wrong = red, one single thing = blue, the rare word and the coincidence = orange, a second case = purple)
import * as B from 'board'; import { setChain, wr, pop } from 'kit'; import { K, A, M, put, line, dot, rrect, poly, alpha, cl, num, group } from 'board'; import SIM from 'sim';
export * from '../../L30/scenes/kit.js'; import { plot } from '../../L27/scenes/kit.js';
export { fn, pts, diam, hline, key, plot } from '../../L27/scenes/kit.js';
export { SIM };
setChain([A`الأخطاء في سلسلة الخطوات`, A`كم محاولة للتصويت؟`, A`خطّ الأساس`, A`أيّ الكلمات تجد الصفحة؟`, A`كم حقيقة في متّجه؟`, A`متى نسأل المكتبة؟`]);
export const AN = K.y, RIGHT = K.g, WRONG = K.r, ONE = K.c, RARE = K.o, SEC = K.p, SOFT = '#8fa3ad';
// the head of a problem: its number in a gold disc and its name
export const head = (n, m, id) => { const k = pop(id, 'w1', .5); if (k > 0) { dot(1790, 190, 52 * k, K.y); num(n, 1790, 215, 78 * k, { al: 'c', c: '#22303a' }); } wr(m, 1705, 215, 88, id, 'w2', { c: K.y }); };
export const sumUp = (m1, m2, id, f1, f2) => { wr(A`الخلاصة`, 960, 190, 92, id, 'w1', { al: 'c', c: K.y }); wr(m1, 960, 890, 76, id, f1, { al: 'c' }); if (m2) wr(m2, 960, 1020, 66, id, f2, { al: 'c', c: K.y }); };
export const box = (m, x, y, W, H, z, k, c) => { if (k > 0) group(x, y, k, () => { rrect(-W / 2, -H / 2, W, H, 22, '#122730', { s: c, w: 7 }); put(m, 0, z * .34, z, { al: 'c', c }); }); };
// a tick (the second way agrees) at x, y, size s, drawn to the share p
export const tick = (x, y, s, p = 1) => { if (p > 0) line([[x - s * .5, y], [x - s * .15, y + s * .38], [x + s * .5, y - s * .45]], { c: K.g, w: 10, p }); };
// problem 1: a chain of n steps from right to left at x0, y; bad = the steps that hold an error; k = how much of it is drawn
export const chain = (x0, y, n, s, bad, k) => { for (let i = 0; i < n; i++) { const u = cl(k * n - i); if (u <= 0) return; const x = x0 - i * s, c = bad.includes(i) ? WRONG : RIGHT; if (i) line([[x + s - s * .3, y], [x + s * .3, y]], { c: K.s, w: 4, a: u }); alpha(u, () => rrect(x - s * .3, y - s * .3, s * .6, s * .6, s * .12, '#16323e', { s: c, w: 5 })); } };
// problem 3: the estimate of each of the two answers as an arrow from the zero line; v = [first, second] in units of `u` pixels
export const zero = (x0, x1, y, m) => { line([[x0, y], [x1, y]], { c: K.s, w: 4 }); if (m) put(m, x0 - 18, y + 14, 44, { al: 'r', c: K.s }); };
