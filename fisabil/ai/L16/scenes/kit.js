// kit.js: Lecture 16's logic chain, its colours (dot = blue, bowl = orange, the neuron that detects the arrangement = green, weights = orange, outputs = gold, error = red) and the drawings its pages share
import * as B from 'board'; import { setChain, wr } from 'kit'; import { K, M, A, put, line, dot, ring, rrect, poly, group, alpha, clip, arrow } from 'board'; import SIM from 'sim';
export * from '../../L15/scenes/kit.js'; export { SIM };
setChain([A`كيس الرقع`, A`التفاف على الخريطة`, A`مجال الاستقبال`, A`أرقام بخطّ اليد`, A`ماذا تعلّمت؟`]);
export const DO = K.c, BO = K.o, SEE = K.g;
// the bowl of the letter, w wide, and its dot; up = above
export const bowl = (x, y, w, c = BO, o = {}) => line(Array.from({ length: 41 }, (_, i) => { const t = i / 40 * Math.PI; return [x + w / 2 * Math.cos(t), y + w * .3 * Math.pow(Math.sin(t), .7)]; }), { c, w: w * .07, ...o });
export const letter = (x, y, w, up, o = {}) => { bowl(x, y, w, o.c || BO, { p: o.p ?? 1 }); if ((o.k ?? 1) > 0) dot(x, y + (up ? -.24 : .58) * w, w * .06 * (o.k ?? 1), o.d || DO); };
// a stack of n maps, seen a little from the side
export const stack = (x, y, S, n, c, o = {}) => { for (let j = n - 1; j >= 0; j--) rrect(x + j * (o.g ?? 16), y - j * (o.g ?? 16), S, S, 6, '#182831', { s: c, w: o.w ?? 5 }); };
// the layers above one line of the picture, and the receptive field of the top neuron; u = how many rows of the cone are lit, from the top down
const ROW = [[1, 64, 0], [1, 60, 2], [2, 30, 2.5], [2, 26, 6.5], [4, 13, 7.5], [4, 9, 15.5]];   // spacing in points, how many, where the first one stands
export const tower = (x, y, W, H, o = {}) => { const px = W / 66, Y = r => y - r * H / 5, n = o.rows ?? 5, X = v => x + (v + 1.5) * px, mid = 31.5, lo = [], hi = []; let r = o.top ?? 5, a = mid, b = mid; lo[r] = hi[r] = mid; for (; r > 0; r--) { const w = r % 2 ? 2 * ROW[r - 1][0] : ROW[r - 1][0] / 2; a -= w; b += w; lo[r - 1] = a; hi[r - 1] = b; } const T = o.top ?? 5, u = o.u ?? 0;
  if (u > 0) { const L = [], R = []; for (let k = 0; k <= T; k++) { const s = T - k; if (k > u) break; L.push([X(lo[s] - (s ? .8 : .6)), Y(s)]); R.unshift([X(hi[s] + (s ? .8 : .6)), Y(s)]); } if (L.length > 1) poly([...L, ...R], B.rgba(SEE, .16)); }
  for (let k = 0; k <= n; k++) { const [d, m, f] = ROW[k]; for (let i = 0; i < m; i++) { const v = f + i * d, on_ = u > 0 && k <= T && T - k <= u && v >= lo[k] - .01 && v <= hi[k] + .01; if (k) dot(X(v), Y(k), Math.min(11, 5 + d * 1.6), on_ ? (k === T ? SEE : K.y) : K.d); else rrect(X(v) - px * .42, Y(0) - 13, px * .84, 26, 3, on_ ? K.w : '#2c414c'); } } return { X, Y, lo, hi }; };
