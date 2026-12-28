// kit.js: seventh problem session (Lectures 19 and 20). The head of a problem with the names of this session and the drawings that several problems share; everything else comes from the earlier sessions and from Lectures 19 and 20.
import * as B from 'board'; import { K, M, A, put, line, arrow, dot, ring, arc, rrect, alpha, group, num, cl, lerp, ss, PI, TAU } from 'board'; import { wr } from 'qc'; import { badge, TX } from '../../P01/scenes/kit.js'; import { TAB, htab } from '../../P02/scenes/kit.js';
export * from '../../P06/scenes/kit.js'; export { key2, drawers, amps, plane2, ang, bbx, sinP, plotBox, vec, TGT, OTH, MEAN, BOX, VEC, ANG, BAD, GREY, QMK } from '../../Q19/scenes/kit.js'; export { man, places, pb as bars, MZ, mzP, maze2, LINE, frameAt, RW, RGT, LFT } from '../../Q20/scenes/kit.js';
import { TGT, OTH, GREY, plane2, ang } from '../../Q19/scenes/kit.js';
export const TT = [null, A`نفتح ثمّ نخمّن`, A`ستّة عشر درجًا`, A`مفاتيح كثيرة`, A`لا نعرف كم مفتاحًا`, A`شركة تعد بالكثير`, A`نعدّ ستّة عشر مفتاحًا`, A`استطلاع رأي`, A`الخطوة الرابعة`, A`ضائع في المتاهة`, A`ننجح دائمًا`];
export const pb = (n, i = -1) => { B.board(); badge(n, 1806, 54, 34); put(TT[n], 1754, n === 10 || n === 1 ? 84 : 76, n === 10 ? 44 : n === 1 ? 48 : 52, { c: K.y }); TAB.forEach((m, k) => htab(TX(k), 26, 164, m, k === i ? 1 : k < i ? 2 : 0)); line([[66, 104], [1850, 104]], { c: K.d, w: 1.5, a: .7 }); };
export const gist = (n, id) => { pb(n, 3); wr(A`خلاصة المسألة`, 1840, 250, 104, id, 0, { c: K.y }); };
export const DEG = PI / 180, KEYC = '#ffc64a', WOOD = '#8a5530', DRW = '#4a5f6b';
// a mark on a drawer that is only guessed
export const qmark = (x, y, z, a = 1) => a > 0 && put(Q_, x, y + z * .34, z, { al: 'c', c: K.y, a }); const Q_ = M`?`;
// the dial of the counting: a circle with T marks; the marks that are hot; o.a = angle of the state in turns
export const dialT = (x, y, r, T, o = {}) => { dot(x, y, r, 'rgba(18,39,48,.85)'); ring(x, y, r, { c: '#5d7783', w: 5 }); for (let i = 0; i < T; i++) { const u = i / T * TAU, h = o.hot ? o.hot(i) : 0, k = o.k ? o.k(i) : 1, l = h > 0 ? .16 : T > 40 ? .06 : .09; if (k > 0) line([[x + r * (1 - l) * Math.cos(u), y - r * (1 - l) * Math.sin(u)], [x + r * Math.cos(u), y - r * Math.sin(u)]], { c: h > 0 ? TGT : '#8ea3ae', w: h > 0 ? 10 : T > 40 ? 3 : 5, a: k }); } };
// a bar with a name under it and a value above it
export const col = (x, y0, w, h, c, o = {}) => alpha(o.a ?? 1, () => { rrect(x - w / 2, y0 - h, w, h, Math.min(8, h / 2), c); if (o.v) put(o.v, x, y0 - h - 22, o.z ?? 74, { al: 'c', c: o.vc || c }); if (o.n) put(o.n, x, y0 + (o.dn ?? 74), o.nz ?? 58, { al: 'c', c: o.nc || GREY }); });
// the turning vector: start angle th, after k steps (2k+1)*th
export const turn = (x, y, R, th, k, o = {}) => plane2(x, y, R, [...Array(Math.floor(k + 1e-6) + 1).keys()].map(i => [(2 * i + 1) * th, K.y, i === Math.floor(k + 1e-6) && k % 1 < 1e-6 ? 1 : .32]).concat(k % 1 > 1e-6 ? [[(2 * k + 1) * th, K.y, 1]] : []), o);
