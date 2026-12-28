// kit.js: Lecture 9's logic chain and the drawings its pages share: the resident of the end and his hands, the level in the gap, the sign for a silent atom
import * as B from 'board'; import { setChain, wr, pop, fade } from 'kit'; import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, lin, at, q, TAU, PI, rrect, group, num } from 'board';
import { clock } from 'parts'; import { bridge, atom, glow, IN, OUT, AA, BB } from 'chain'; import CARDS from 'cards';
export * from 'kit'; export * from 'space'; export * from 'chain'; export { clock, knob, table, cell, ball, shade, blend, TM, dossier, debt } from 'parts'; export { card, photo, ratio } from 'card'; export { plotBox, sg } from 'plots';
setChain([A`حالة الحافّة`, A`لماذا صفر بالضبط؟`, A`الداخل يحدّد الحافّة`, A`السوليتون`, A`نصف إلكترون`]);
export const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n);
export const RS = K.r, DL = K.c, SEA = '#c8e1eb';                            // colours: the resident of the end and his level, delta, the filled levels
export const src = (m, x, y, p, z = 42) => put(m, x, y, z, { al: 'c', c: K.s, a: p });
export const seq = (x, y, z, L) => { for (const [m, p] of L) { put(m, x, y, z, { al: 'l', p }); x += B.wd(m, z) + z * .16; } return x; };                              // pieces of one formula, each with its own moment
// the hand of a state on one atom: up = positive, down = negative, no hand = silent
export const handOf = (x, y, r, a, c, o = {}) => { clock(x, y, r, Math.abs(a) < .004 ? .001 : Math.abs(a), a < 0 ? PI : 0, c, o); if (Math.abs(a) < .004) dot(x, y, r * .12, K.s, { a: o.a ?? 1 }); };
// a loudspeaker that says nothing: the sign for a silent atom
export const mute = (x, y, s, p = 1) => { if (p <= 0) return; group(x, y, s * Math.min(1, p), () => { rrect(-34, -13, 20, 26, 3, '#cfd9dd'); poly([[-16, -13], [8, -32], [8, 32], [-16, 13]], '#cfd9dd'); line([[20, -14], [44, 14]], { c: K.r, w: 7 }); line([[44, -14], [20, 14]], { c: K.r, w: 7 }); }); };
// two bands and the gap between them; x, y = left upper corner; lv = [[height -1..1 in the gap, strength, electrons in it], ..]
export const gapBox = (x, y, W, H, lv = [], o = {}) => {
  const a = o.a ?? 1, b = o.band ?? .27, up = o.up ?? 1; const Y = e => y + H * (.5 - e * (.5 - b)); if (a <= 0) return Y; alpha(a, () => { rrect(x, y, W, H * b, 0, 'rgba(255,210,74,.26)', { s: K.y, w: 4, a: up }); rrect(x, y + H * (1 - b), W, H * b, 0, 'rgba(200,225,235,.30)', { s: K.w, w: 4 }); if (o.mid) line([[x, Y(0)], [x + W, Y(0)]], { c: K.s, w: 3, dash: [12, 10] });
    for (const [e, s, n] of lv) if (s > 0) { line([[x + W * .5 - W * .40 * s, Y(e)], [x + W * .5 + W * .40 * s, Y(e)]], { c: o.c || RS, w: o.w ?? 13, glow: 1 }); for (let i = 0; i < (n || 0); i++) dot(x + W * (n === 1 ? .5 : .38 + .24 * i), Y(e), o.r ?? 17, '#5cc8ea', { glow: 1 }); } }); return Y;
};
// the bars of a state over a row: X = places, p = weights, H = height for the weight 1
export const bars = (X, y, p, H, wd, c, a = 1) => X.forEach((x, i) => { const h = H * p[i]; if (h > .8) rrect(x - wd / 2, y - h, wd, h, Math.min(6, h / 2), typeof c === 'function' ? c(i) : c, { a }); });
export const scissors = (x, y, s, k, rot = 0) => { if (s <= 0) return; const g = B.g; g.save(); g.translate(x, y); g.rotate(rot); g.scale(s, s); for (const u of [-1, 1]) { g.save(); g.rotate(u * (.10 + .34 * k)); poly([[-6, 0], [9, 0], [2, -190], [-3, -190]], '#dfe8ec'); line([[2, 0], [u * 22, 74]], { c: '#c9543c', w: 15 }); ring(u * 32, 108, 34, { c: '#c9543c', w: 15 }); g.restore(); } dot(0, 0, 9, '#51626b'); g.restore(); };
export const has = k => k in CARDS;
