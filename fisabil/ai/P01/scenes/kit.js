// kit.js: problem video 1. The six problems as a chain, and the drawings borrowed from Lectures 1 and 2 (same colours: yes = blue, no = orange, weights = gold)
import * as B from 'board'; import { setChain, wr, fade, pop } from 'kit'; import { K, M, A, put, line, arrow, rrect, alpha, cl, num } from 'board';
export * from 'kit';
export { SIM, YES, NO, WG, UU, BAD, OK, DARK, PAPER, INK, w, linT, pt, halo, neuron, plane2, cutLine, boundary, sides, rain, exam, bulb, sw, person, say } from '../../L01/scenes/kit.js';
export { RL, GL, YEL, plane, vec, dash, digit, wmap, lemon, lamp, box } from '../../L02/scenes/kit.js';
setChain([A`حدّ القرار`, A`مدخل ثالث`, A`قاعدة التعلّم`, A`إحداثيّات اللون`, A`لماذا المتوسّط؟`, A`التعرّف إلى الأرقام`]);
export const X = 1850;
// the head of a problem: its number in a gold disc and its name
export const head = (n, m, id) => { const k = pop(id, 'w1', .5); if (k > 0) { B.dot(1790, 190, 52 * k, K.y); num(n, 1790, 215, 78 * k, { al: 'c', c: '#22303a' }); } wr(m, 1705, 215, 88, id, 'w2', { c: K.y }); };
// one question: a grey letter-free bullet and its text; it lights up when it is read
export const ask = (m, y, id, f, o = {}) => { const p = fade(id, f); if (p <= 0) return; alpha(p, () => rrect(X - 14, y - 40, 12, 56, 6, o.c || K.y)); wr(m, X - 40, y, o.z ?? 66, id, f, { c: K.w }); };
export const sumUp = (m1, m2, id, f1, f2) => { wr(A`الخلاصة`, 960, 190, 92, id, 'w1', { al: 'c', c: K.y }); wr(m1, 960, 880, 92, id, f1, { al: 'c' }); wr(m2, 960, 1015, 80, id, f2, { al: 'c', c: K.y }); };
