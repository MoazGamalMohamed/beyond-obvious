// kit.js: problem video 2. The six problems as a chain, and the drawings borrowed from Lectures 3 and 4 (first vector red, second green, gradient gold, minus the gradient green)
import * as B from 'board'; import { setChain, wr, fade, pop } from 'kit'; import { K, A, M, put, line, arrow, dot, rrect, alpha, cl, num, group } from 'board';
export * from 'kit';
export { RL, GL, YES, NO, BAD, OK, DARK, PAPER, INK, w, digit, wmap, SIM, CU, ST, SL, DN, mat, plot, curve, person, X } from '../../L04/scenes/kit.js';
import { BAD } from '../../L04/scenes/kit.js';
setChain([A`مصفوفة التحويل`, A`انعكاسان متتاليان`, A`الفضاء الصفريّ`, A`عدد الخطوات`, A`أفضل معدّل تعلّم`, A`حدّ الاستقرار`]);
// the head of a problem: its number in a gold disc and its name
export const head = (n, m, id) => { const k = pop(id, 'w1', .5); if (k > 0) { dot(1790, 190, 52 * k, K.y); num(n, 1790, 215, 78 * k, { al: 'c', c: '#22303a' }); } wr(m, 1705, 215, 88, id, 'w2', { c: K.y }); };
export const ask = (m, y, id, f, o = {}) => { const p = fade(id, f); if (p <= 0) return; alpha(p, () => rrect(1836, y - 40, 12, 56, 6, o.c || K.y)); wr(m, 1810, y, o.z ?? 66, id, f, { c: K.w }); };
export const sumUp = (m1, m2, id, f1, f2) => { wr(A`الخلاصة`, 960, 190, 92, id, 'w1', { al: 'c', c: K.y }); wr(m1, 960, 880, 84, id, f1, { al: 'c' }); if (m2) wr(m2, 960, 1015, 76, id, f2, { al: 'c', c: K.y }); };
// a person with one raised arm; side = +1: the arm on the right of the picture. back = seen from behind
export const hand = (x, y, s, side, o = {}) => group(x, y, s, () => { const c = o.c || '#8a4b3a', sk = '#e2b48e'; line([[side * 52, -10], [side * 104, -70], [side * 100, -150]], { c, w: 32 }); dot(side * 100, -172, 21, sk); line([[-side * 56, -10], [-side * 78, 90]], { c, w: 32 }); dot(-side * 78, 108, 19, sk); rrect(-66, -34, 132, 200, 40, c); dot(0, -96, 50, sk); if (o.back) dot(0, -102, 51, '#3b2b22'); else { rrect(-50, -148, 100, 34, 17, '#3b2b22'); dot(-18, -98, 6, '#2a2a2a'); dot(18, -98, 6, '#2a2a2a'); line([[-14, -72], [0, -66], [14, -72]], { c: '#2a2a2a', w: 5 }); } });
// a point on a circle round c, angle in degrees (counter-clockwise)
export const pol = (c, r, a) => [c[0] + r * Math.cos(a * Math.PI / 180), c[1] - r * Math.sin(a * Math.PI / 180)];
// a colour of the lamps (r, g, b), 5.75 = the brightest lamp of problem 3
export const lamp = v => 'rgb(' + v.map(x => Math.round(255 * Math.pow(cl(x / 5.75), .45))).join(',') + ')';
