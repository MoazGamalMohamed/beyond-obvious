// kit.js: problem video 11. Its chain of six problems and the drawings its pages share (query and outputs = gold, past and weights = blue, the covered future = grey with a red rim, key = blue, value = green, pieces = purple, wrong = red)
import * as B from 'board'; import { setChain, wr, fade, pop } from 'kit'; import { K, A, M, put, q, at, on, line, dot, ring, rrect, poly, alpha, cl, lerp, num, group } from 'board'; import SIM from 'sim';
export * from '../../L24/scenes/kit.js';
export { SIM };
// a die: the random choice of the next token by its probability (sampling); was in Lecture 24's kit
export const die = (x, y, s, n, r = 0) => group(x, y, s, () => { const g = B.g; g.save(); g.rotate(r); rrect(-60, -60, 120, 120, 22, '#f3efe0', { s: '#22303a', w: 5 }); const D = { 1: [[0, 0]], 2: [[-1, -1], [1, 1]], 3: [[-1, -1], [0, 0], [1, 1]], 4: [[-1, -1], [1, 1], [-1, 1], [1, -1]], 5: [[-1, -1], [1, 1], [-1, 1], [1, -1], [0, 0]], 6: [[-1, -1], [1, 1], [-1, 1], [1, -1], [-1, 0], [1, 0]] }[n]; D.forEach(([a, b]) => dot(a * 31, b * 31, 11, '#22303a')); g.restore(); });
setChain([A`القناع باليد`, A`ذاكرة المفاتيح والقيم`, A`الدمج باليد`, A`الخسارة الأولى`, A`حرف واحد من السياق`, A`تكلفة نموذج كبير`]);
export const AN = K.y, GO = K.g, KEY = '#5cc8ea', VAL = '#7fd18b', PIE = '#b58ae0';
// the head of a problem: its number in a gold disc and its name
export const head = (n, m, id) => { const k = pop(id, 'w1', .5); if (k > 0) { dot(1790, 190, 52 * k, K.y); num(n, 1790, 215, 78 * k, { al: 'c', c: '#22303a' }); } wr(m, 1705, 215, 88, id, 'w2', { c: K.y }); };
export const ask = (m, y, id, f, o = {}) => { const p = fade(id, f); if (p <= 0) return; alpha(p, () => rrect(1836, y - 40, 12, 56, 6, o.c || K.y)); wr(m, 1810, y, o.z ?? 72, id, f, { c: K.w }); };
export const sumUp = (m1, m2, id, f1, f2) => { wr(A`الخلاصة`, 960, 190, 92, id, 'w1', { al: 'c', c: K.y }); wr(m1, 960, 890, 84, id, f1, { al: 'c' }); if (m2) wr(m2, 960, 1032, 76, id, f2, { al: 'c', c: K.y }); };
export const box = (m, x, y, W, H, z, k, c) => { if (k > 0) group(x, y, k, () => { rrect(-W / 2, -H / 2, W, H, 22, '#122730', { s: c, w: 7 }); put(m, 0, z * .34, z, { al: 'c', c }); }); };
// a vertical bar with its writing under it and its value above it
export const vbar = (m, v, top, x, y, w, H, c, k, z = 72) => { if (k <= 0) return; const h = H * v / top * cl(k); rrect(x - w / 2, y - h, w, Math.max(6, h), 10, c); put(m, x, y + z * 1.05, z, { al: 'c', c: K.w }); if (k >= 1) num(v, x, y - h - 26, 80, { al: 'c', c }); };
