// kit.js: problem video 3. The six problems as a chain, and the drawings borrowed from Lectures 4 to 6 (values = blue, impact and answer = gold, what an arrow carries = green, knobs = orange, error = red)
import * as B from 'board'; import { setChain, wr, fade, pop } from 'kit'; import { K, A, M, put, line, arrow, dot, ring, rrect, alpha, cl, num, group } from 'board';
export * from 'kit';
export { YES, NO, BAD, OK, PAPER, INK, w, code, plot, curve, mat, digit, person, X, SIM } from '../../L05/scenes/kit.js';
export { VA, IM, LO, KN } from '../../L06/scenes/kit.js';
setChain([A`كسر لا ينتهي`, A`الأرقام الضائعة`, A`خطأ بلا رسالة`, A`بارامتر في عمليّتين`, A`قاعدة خارج القسمة`, A`بندول متخامد`]);
// the head of a problem: its number in a gold disc and its name
export const head = (n, m, id) => { const k = pop(id, 'w1', .5); if (k > 0) { dot(1790, 190, 52 * k, K.y); num(n, 1790, 215, 78 * k, { al: 'c', c: '#22303a' }); } wr(m, 1705, 215, 88, id, 'w2', { c: K.y }); };
export const ask = (m, y, id, f, o = {}) => { const p = fade(id, f); if (p <= 0) return; alpha(p, () => rrect(1836, y - 40, 12, 56, 6, o.c || K.y)); wr(m, 1810, y, o.z ?? 66, id, f, { c: K.w }); };
export const sumUp = (m1, m2, id, f1, f2) => { wr(A`الخلاصة`, 960, 190, 92, id, 'w1', { al: 'c', c: K.y }); wr(m1, 960, 880, 84, id, f1, { al: 'c' }); wr(m2, 960, 1015, 76, id, f2, { al: 'c', c: K.y }); };
// a jug of water with sugar: h = how full (0..1), n = spoons of sugar, sw = colour depth
export const jug = (x, y, s, h, n, o = {}) => { if ((o.k ?? 1) <= 0) return; group(x, y, s * (o.k ?? 1), () => { ring(148, 10, 74, { c: '#8fb3c0', w: 18 }); rrect(-130, -190, 260, 380, 34, '#152a34', { s: '#8fb3c0', w: 9 }); const H = 350 * h; rrect(-116, 176 - H, 232, H, 24, o.c || '#4a90a8'); for (let i = 0; i < n; i++) { const a = i * 2.4, r = 26 + 13 * (i % 5); rrect(Math.cos(a) * r * 1.15 - 13, 166 - H * .5 + Math.sin(a) * r * Math.min(1, h * 1.6) - 13, 26, 26, 5, '#fff8e6', { s: '#c9b98f', w: 3 }); } }); };
// a pendulum hanging at (x, y), length r, angle th
export const pend = (x, y, r, th, o = {}) => { const a = x + r * Math.sin(th), b = y + r * Math.cos(th); rrect(x - 130, y - 20, 260, 20, 6, '#8a5a2c'); if (o.arc) line(Array.from({ length: 31 }, (_, i) => { const u = (i - 15) / 15 * .75; return [x + r * Math.sin(u), y + r * Math.cos(u)]; }), { c: K.d, w: 4, dash: [12, 12] }); line([[x, y], [a, b]], { c: '#cfd8da', w: 7 }); dot(x, y, 10, '#cfd8da'); dot(a, b, o.R ?? 44, K.y); dot(a - 13, b - 13, 11, '#fff3c0'); return [a, b]; };
