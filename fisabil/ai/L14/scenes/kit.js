// kit.js: Lecture 14's logic chain, its colours (signal = blue, too small = violet, too large = red, right = green, weights = orange, eta = gold) and the drawings its pages share
import * as B from 'board'; import { setChain } from 'kit'; import { K, M, A, put, line, dot, ring, rrect, poly, group, alpha } from 'board'; import SIM from 'sim';
export * from '../../L13/scenes/kit.js'; export { SIM };
setChain([A`تهيئة الأوزان`, A`التسوية`, A`العصبونات الميّتة`, A`لكلّ بارامتر خطوته`, A`الكلّ معًا`]);
export const SIG = K.c, LOW = K.p, BIG = K.r, OK = K.g, WT = K.o, ET = K.y;
// ten layers as a row of bars that carry the loudness of the signal: v(l) = height between 0 and 1, c = colour
export const relay = (x, y, W, H, v, c, o = {}) => { const n = o.n ?? 11, d = W / (n - 1); for (let l = 0; l < n; l++) { const h = Math.max(.012, Math.min(1, v(l))) * H, X = x - l * d; rrect(X - 24, y - H / 2, 48, H, 10, '#12232c', { s: K.d, w: 3 }); rrect(X - 24, y + H / 2 - h, 48, h, 10, c); if (l < n - 1) line([[X - 30, y], [X - d + 30, y]], { c: K.d, w: 4 }); } };
// a chain reaction: generations of dots from right to left; each dot gives `k` dots (0.5, 1 or 2 in the drawing); u = how many generations are shown
export const react = (x, y, W, H, k, u, c) => { const G = k > 1 ? [1, 2, 4, 8, 16] : k < 1 ? [8, 4, 2, 1, 0] : [4, 4, 4, 4, 4], d = W / 4, Y = (g, i) => y + (G[g] > 1 ? (i / (G[g] - 1) - .5) * H * Math.min(1, G[g] / 8) : 0); G.forEach((n, g) => { const p = Math.max(0, Math.min(1, u - g)); if (p <= 0) return; for (let i = 0; i < n; i++) { if (g) { const a = k > 1 ? Math.floor(i / 2) : k < 1 ? i * 2 : i; line([[x - (g - 1) * d, Y(g - 1, a)], [x - g * d, Y(g, i)]], { c: K.d, w: 4, p }); } dot(x - g * d, Y(g, i), 17 * p, c, { glow: 1.4 }); } }); };
