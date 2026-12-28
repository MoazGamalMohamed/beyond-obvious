// kit.js: problem video 12. Its chain of six problems and the drawings its pages share (question and answers = gold, temperature = orange, the most likely = red, nucleus = blue, mask = grey, answer = green, LoRA = blue, old spring = grey, new spring = green)
import * as B from 'board'; import { setChain, wr, fade, pop } from 'kit'; import { K, A, M, put, q, at, on, line, dot, ring, rrect, poly, alpha, cl, lerp, num, group } from 'board'; import SIM from 'sim';
export * from '../../L25/scenes/kit.js';
export { SIM };
// a die: the random choice of the next token by its probability (sampling); was in Lecture 24's kit
export const die = (x, y, s, n, r = 0) => group(x, y, s, () => { const g = B.g; g.save(); g.rotate(r); rrect(-60, -60, 120, 120, 22, '#f3efe0', { s: '#22303a', w: 5 }); const D = { 1: [[0, 0]], 2: [[-1, -1], [1, 1]], 3: [[-1, -1], [0, 0], [1, 1]], 4: [[-1, -1], [1, 1], [-1, 1], [1, -1]], 5: [[-1, -1], [1, 1], [-1, 1], [1, -1], [0, 0]], 6: [[-1, -1], [1, 1], [-1, 1], [1, -1], [-1, 0], [1, 0]] }[n]; D.forEach(([a, b]) => dot(a * 31, b * 31, 11, '#22303a')); g.restore(); });
setChain([A`درجة الحرارة باليد`, A`العملة`, A`أخذ عيّنات النواة`, A`قناع الخسارة`, A`التكيّف منخفض الرتبة`, A`النسيان الكارثيّ`]);
export const AN = K.y, HOT = K.o, OLDC = '#8fa3ad', NEWC = K.g, LO = K.c;
// the head of a problem: its number in a gold disc and its name
export const head = (n, m, id) => { const k = pop(id, 'w1', .5); if (k > 0) { dot(1790, 190, 52 * k, K.y); num(n, 1790, 215, 78 * k, { al: 'c', c: '#22303a' }); } wr(m, 1705, 215, 88, id, 'w2', { c: K.y }); };
export const sumUp = (m1, m2, id, f1, f2) => { wr(A`الخلاصة`, 960, 190, 92, id, 'w1', { al: 'c', c: K.y }); wr(m1, 960, 890, 76, id, f1, { al: 'c' }); if (m2) wr(m2, 960, 1020, 66, id, f2, { al: 'c', c: K.y }); };
export const box = (m, x, y, W, H, z, k, c) => { if (k > 0) group(x, y, k, () => { rrect(-W / 2, -H / 2, W, H, 22, '#122730', { s: c, w: 7 }); put(m, 0, z * .34, z, { al: 'c', c }); }); };
// a spring drawn as a zigzag from x0 to x1 at height y, with n turns
export const spring = (x0, x1, y, c, n = 14, a = 30) => { const P = [[x0, y]]; for (let i = 1; i < n; i++) P.push([lerp(x0, x1, i / n), y + (i % 2 ? -a : a)]); P.push([x1, y]); line(P, { c, w: 7 }); };
