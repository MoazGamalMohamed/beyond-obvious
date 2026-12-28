// kit.js: problem video 10. Its chain of six problems and the drawings its pages share (query and outputs = gold, key = blue, value and right = green, weight = orange, position = violet, wrong = red)
import * as B from 'board'; import { setChain, wr, fade, pop } from 'kit'; import { K, A, M, put, q, at, on, line, dot, ring, rrect, poly, alpha, cl, lerp, num, group } from 'board'; import SIM from 'sim';
export * from '../../L22/scenes/kit.js';
export { SIM };
import { INK } from '../../L22/scenes/kit.js';
setChain([A`استعلام وثلاثة أدراج`, A`من المتردّد إلى الواثق`, A`كم موضعًا يميّز الترميز؟`, A`الآراء تذوب`, A`طرق في المحوّل`, A`خلط المقاعد`]);
export const AN = K.y, GO = K.g, ONE = '#e0786a', TWO = '#e8c56a', THR = '#5cc8ea';
// the head of a problem: its number in a gold disc and its name
export const head = (n, m, id) => { const k = pop(id, 'w1', .5); if (k > 0) { dot(1790, 190, 52 * k, K.y); num(n, 1790, 215, 78 * k, { al: 'c', c: '#22303a' }); } wr(m, 1705, 215, 88, id, 'w2', { c: K.y }); };
export const ask = (m, y, id, f, o = {}) => { const p = fade(id, f); if (p <= 0) return; alpha(p, () => rrect(1836, y - 40, 12, 56, 6, o.c || K.y)); wr(m, 1810, y, o.z ?? 72, id, f, { c: K.w }); };
export const sumUp = (m1, m2, id, f1, f2) => { wr(A`الخلاصة`, 960, 190, 92, id, 'w1', { al: 'c', c: K.y }); wr(m1, 960, 890, 84, id, f1, { al: 'c' }); if (m2) wr(m2, 960, 1032, 76, id, f2, { al: 'c', c: K.y }); };
export const box = (m, x, y, W, H, z, k, c) => { if (k > 0) group(x, y, k, () => { rrect(-W / 2, -H / 2, W, H, 22, '#122730', { s: c, w: 7 }); put(m, 0, z * .34, z, { al: 'c', c }); }); };
export const bar = (x, y, W, h, c) => { if (h > 0) rrect(x - W / 2, y - h, W, h, Math.min(10, h / 2), c); };
// a clock with two hands; a, b = how many turns each has made; k = how far it has come in
// a guest at the round table, seen from above (was in Lecture 21's kit)
export const guest = (x, y, s, c, a = 0) => { if (s <= 0) return; group(x, y, s, () => { const g = B.g; g.save(); g.rotate(a); rrect(-78, -30, 156, 58, 29, c); dot(-58, 44, 15, '#b98058'); dot(58, 44, 15, '#b98058'); dot(0, 8, 31, '#b98058'); dot(0, -4, 33, '#2b2018'); g.restore(); }); };
export const two = (x, y, r, a, b, k = 1, o = {}) => { if (k <= 0) return; group(x, y, Math.min(k, 1.05), () => { dot(0, 0, r, o.f || '#f0e8d2'); ring(0, 0, r, { c: o.c || K.p, w: Math.max(5, r * .08) }); const h = (t, l, w, c) => { if (t !== null) line([[0, 0], [r * l * Math.sin(t * 6.2832), -r * l * Math.cos(t * 6.2832)]], { c, w: r * w }); }; h(b, .56, .13, '#1f6f92'); h(a, .8, .08, '#c0392b'); dot(0, 0, r * .09, INK); }); };
// a friend with an opinion: a head and shoulders of one colour, seen from the front, without a face
export const friend = (x, y, s, c, k = 1) => { if (k <= 0) return; group(x, y, s * Math.min(k, 1.05), () => { const g = B.g; g.fillStyle = c; g.beginPath(); g.moveTo(-105, 130); g.bezierCurveTo(-105, 20, -50, 0, 0, 0); g.bezierCurveTo(50, 0, 105, 20, 105, 130); g.closePath(); g.fill(); dot(0, -58, 56, '#b98058'); g.fillStyle = '#2b2018'; g.beginPath(); g.arc(0, -66, 58, Math.PI * 1.02, Math.PI * 1.98); g.closePath(); g.fill(); }); };
// three opinions on a line from 0 to 10
export const views = (V, x, y, W, C = [ONE, TWO, THR], r = 26) => { line([[x, y], [x + W, y]], { c: K.d, w: 9 }); V.forEach((v, i) => dot(x + v / 10 * W, y, r, C[i])); };
// the small tower as a circuit: three floors, each with a lift (straight) and a room (a bend); c[i] = 1: the road goes through room i; col = colour of the road
export const road = (c, x, y, h, w, col, p = 1, o = {}) => { const P = [[x, y]]; c.forEach((v, i) => { const a = y - i * h, b = a - h; if (v) P.push([x, a - h * .18], [x + w, a - h * .18], [x + w, b + h * .18], [x, b + h * .18]); P.push([x, b]); }); line(P, { c: col, w: o.w ?? 9, p }); };
export const plan = (x, y, h, w, n = 3, k = 1, o = {}) => alpha(k, () => { for (let i = 0; i < n; i++) { road([1], x, y - i * h, h, w, K.d, 1, { w: 6 }); line([[x, y - i * h], [x, y - i * h - h]], { c: K.s, w: 6 }); rrect(x + w - h * .22, y - i * h - h * .68, h * .44, h * .36, 6, '#23424f', { s: K.s, w: 4 }); } });
