// kit.js: Lecture 12's logic chain, its colours (input = blue, weight = orange, sum = violet, loss = gold, delta and the backward pass = red, good = green) and the drawings its pages share
import * as B from 'board'; import { setChain, wr, pop, fade } from 'kit'; import { K, M, A, q, on, at, put, line, arrow, dot, ring, rrect, poly, alpha, group, lerp, cl, num } from 'board'; import SIM from 'sim';
export * from '../../L11/scenes/kit.js'; export { SIM }; import { web, panel } from '../../L11/scenes/kit.js';
setChain([A`قاعدة السلسلة`, A`حسّاسيّة العصبون`, A`حساب كامل باليد`, A`الانتشار العكسيّ`, A`تكلفة التدرّج`]);
export const IN = K.c, WT = K.o, SU = K.p, LO = K.y, DE = K.r, GO = K.g;
// the derivative of the pointer's position with respect to each of the nine arms (size and sign)
export const PU = [.6, -.9, .25, .12, 1, -.35, .7, -.15, .55];
// the machine of connected levers: nine arms on the right, small levers inside a wooden frame, one pointer on the left. n = [angle of the pointer], d(i) = how far arm i stands out
export const machine = (x, y, s, o = {}) => group(x, y, s, () => { const d = o.d || (() => 0), n = o.n || 0, Y = i => (i - 4) * 82;
  rrect(-330, -400, 640, 800, 30, '#3b2a1c', { s: '#8a5f36', w: 12 }); rrect(-296, -366, 572, 732, 18, '#1a2830');
  const C = [[270, PU.map((_, i) => Y(i))], [90, [-240, -80, 80, 240]], [-90, [-130, 130]], [-290, [0]]]; const lit = o.lit || (() => 0);
  C.forEach(([a, P], c) => { if (c < 3) P.forEach((u, i) => C[c + 1][1].forEach((v, j) => { line([[a, u], [C[c + 1][0], v]], { c: K.d, w: 3 }); })); });
  C.slice(1, 3).forEach(([a, P], c) => P.forEach((u, i) => { const f = .16 + .3 * n * ((i + c) % 2 ? 1 : -1), p = 46 * Math.cos(f), r = 46 * Math.sin(f); poly([[a - 16, u + 40], [a + 16, u + 40], [a, u + 4]], '#8ea3ae'); line([[a - p, u + r], [a + p, u - r]], { c: '#b98452', w: 13 }); dot(a, u, 6, '#0a1216'); }));
  PU.forEach((g, i) => { const e = d(i), X = 310 + 90 + e, h = lit(i); line([[270, Y(i)], [X, Y(i)]], { c: h ? LO : K.s, w: 10 }); dot(X + 18, Y(i), 30, h ? LO : WT); ring(X + 18, Y(i), 30, { c: '#0a1216', w: 4 }); });
  line([[-290, 0], [-420, 0]], { c: K.s, w: 10 }); dot(-560, 0, 150, '#e9ece8'); ring(-560, 0, 150, { c: '#8ea3ae', w: 10 }); for (let i = -4; i <= 4; i++) { const a = Math.PI / 2 + i * .3; line([[-560 + 120 * Math.cos(a), -120 * Math.sin(a)], [-560 + 138 * Math.cos(a), -138 * Math.sin(a)]], { c: '#22303a', w: 5 }); }
  const a = Math.PI / 2 - n; line([[-560 - 30 * Math.cos(a), 30 * Math.sin(a)], [-560 + 112 * Math.cos(a), -112 * Math.sin(a)]], { c: '#c43c30', w: 12 }); dot(-560, 0, 16, '#22303a'); });
// three levers in a row: ratios 2, 3, 1/2. m = displacement of the first end in millimetres; the drawing makes 24 px of one millimetre
export const LV = { a: [1570, 1440, 1200, 1020], y: [330, 560, 790] };
export const levers = (m, o = {}) => { const z = 24 * m, bar = (px, y, x1, h1) => { const dx = x1 - px, len = Math.sign(dx) * 26; line([[px - len, y - h1 * 26 / Math.abs(dx)], [x1 + len, y + h1 * (1 + 26 / Math.abs(dx))]], { c: '#b98452', w: 22 }); poly([[px - 34, y + 66], [px + 34, y + 66], [px, y + 4]], '#8ea3ae'); dot(px, y, 11, '#0a1216'); }, [i1, o1, o2, o3] = LV.a, [y1, y2, y3] = LV.y;
  line([[o1, y1 + 2 * z], [o1, y2 + 2 * z]], { c: K.s, w: 8 }); line([[o2, y2 + 6 * z], [o2, y3 + 6 * z]], { c: K.s, w: 8 }); bar(1700, y1, o1, 2 * z); bar(1560, y2, o2, 6 * z); bar(840, y3, o2, 6 * z);
  line([[o3, y3 + 3 * z], [o3, y3 + 120 + 3 * z], [716, y3 + 120 + 3 * z]], { c: '#c43c30', w: 9 }); for (let i = 0; i <= 4; i++) line([[660, y3 + 120 + 24 * i], [700, y3 + 120 + 24 * i]], { c: K.s, w: 5 }); line([[680, y3 + 108], [680, y3 + 228]], { c: K.s, w: 6 }); [[i1, y1 + z], [o1, y1 + 2 * z], [o1, y2 + 2 * z], [o2, y2 + 6 * z], [o2, y3 + 6 * z], [o3, y3 + 3 * z]].forEach(([x, y]) => dot(x, y, 13, K.w)); };
// ten layers of 100, drawn as ten columns of six
export const TEN = Array.from({ length: 10 }, (_, i) => [1740 - i * 172, [330, 450, 570, 690, 810, 930].map(y => y - 40), i ? SU : IN, 25]);
export const ten = (o = {}) => web(TEN, { w: 2, ec: () => K.d, ...o });
export const route = (P, c, p, w = 8) => line(P.map((r, i) => [TEN[i][0], TEN[i][1][r]]), { c, w, p });
// a number that travels on an edge
export const chip = (m, x, y, k, c = DE, z = 58, W = 96) => { if (k > 0) group(x, y, k, () => { rrect(-W / 2, -47, W, 94, 18, '#2a1518', { s: c, w: 5 }); put(m, 0, 17, z, { al: 'c', c }); }); };
export const learnt = SIM.run;
