// kit.js: problem video 13. Its chain of six problems and the drawings its pages share (question and answers = gold, cost of the model = orange, cost of reading = green, size = blue, the whole answer = orange, the letters = blue, truth = green, exaggeration = red, the old model = grey, the new = green)
import * as B from 'board'; import { setChain, wr, fade, pop } from 'kit'; import { K, A, M, put, q, at, on, line, dot, ring, rrect, poly, alpha, cl, lerp, num, group } from 'board'; import SIM from 'sim';
export * from '../../L27/scenes/kit.js'; import { plot } from '../../L27/scenes/kit.js';
export { bars } from '../../L25/scenes/kit.js';
export { SIM };
setChain([A`منحنى الحساب الثابت`, A`التقسيم الأمثل للميزانيّة`, A`القدرات الطارئة`, A`قاعدة تقييم صادقة`, A`الكتلة المفقودة`, A`المكافأة والتباعد`]);
export const AN = K.y, MOD = K.o, READ = K.g, OLDC = '#8fa3ad', NEWC = K.g, LET = K.c, WHOLE = K.o, TRUE = K.g, BAD = K.r;
// the head of a problem: its number in a gold disc and its name
export const head = (n, m, id) => { const k = pop(id, 'w1', .5); if (k > 0) { dot(1790, 190, 52 * k, K.y); num(n, 1790, 215, 78 * k, { al: 'c', c: '#22303a' }); } wr(m, 1705, 215, 88, id, 'w2', { c: K.y }); };
export const sumUp = (m1, m2, id, f1, f2) => { wr(A`الخلاصة`, 960, 190, 92, id, 'w1', { al: 'c', c: K.y }); wr(m1, 960, 890, 76, id, f1, { al: 'c' }); if (m2) wr(m2, 960, 1020, 66, id, f2, { al: 'c', c: K.y }); };
export const box = (m, x, y, W, H, z, k, c) => { if (k > 0) group(x, y, k, () => { rrect(-W / 2, -H / 2, W, H, 22, '#122730', { s: c, w: 7 }); put(m, 0, z * .34, z, { al: 'c', c }); }); };
// a balance with two pans at x, y, size s, beam turned by the angle t (radians)
export const scale = (x, y, s, t = 0, c = '#c9d3d8') => group(x, y, s, () => { const g = B.g; line([[0, -150], [0, 150]], { c, w: 12 }); line([[-90, 150], [90, 150]], { c, w: 14 }); dot(0, -150, 16, c);
  const ex = 230 * Math.cos(t), ey = 230 * Math.sin(t); line([[-ex, -150 + ey], [ex, -150 - ey]], { c, w: 10 });
  [[-ex, -150 + ey], [ex, -150 - ey]].forEach(([a, b]) => { line([[a, b], [a - 70, b + 150]], { c, w: 4 }); line([[a, b], [a + 70, b + 150]], { c, w: 4 }); poly([[a - 95, b + 150], [a + 95, b + 150], [a + 60, b + 185], [a - 60, b + 185]], c); }); });
// the three points of problem 1 and the parabola through them, in the units of plot F
export const VX = [6, 6.5, 7], VY = [2.34, 2.20, 2.26];
export const par = x => 2.196 + 0.4 * (x - 6.6) * (x - 6.6);
export const valleyPlot = (x0, y0, W, H, z = 38) => plot(x0, y0, W, H, [5.8, 7.2, 2.16, 2.40], { gx: [[6, M`6`], [6.5, M`6.5`], [7, M`7`]], gy: [[2.2, M`2.2`], [2.3, M`2.3`], [2.4, M`2.4`]], x: M`x`, y: M`\mathcal{L}`, z });
