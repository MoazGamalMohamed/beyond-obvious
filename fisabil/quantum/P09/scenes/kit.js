// kit.js: ninth problem session (Lectures 24 and 25). The head of a problem with the names of this session, and the drawings that several problems share; everything else comes from the earlier sessions and from the two lectures.
import * as B from 'board'; import { K, M, A, put, line, arrow, dot, ring, rrect, alpha, num, cl, lerp, ss, PI, TAU } from 'board'; import { wr } from 'qc'; import { badge, TX } from '../../P01/scenes/kit.js'; import { TAB, htab, big } from '../../P02/scenes/kit.js'; import { plotBox } from 'plots';
export * from '../../P08/scenes/kit.js';
export { qd, row, hq, nine, HLP, a_, b_, PL, MI } from '../../Q24/scenes/kit.js'; export { sg, grp, nineg, only, lets, ST, nums, stabs, LX, LY, LZ, LI, LC, LG } from '../../Q25/scenes/kit.js'; import { qd, HLP } from '../../Q24/scenes/kit.js'; import { LG, LC, LI, grp } from '../../Q25/scenes/kit.js'; import { L0, L1, PHI, TGT, BAD, GREY } from '../../P08/scenes/kit.js';
export const TT = [null, A`خمسة بدل ثلاثة`, A`هل نسخنا الحالة؟`, A`نقرأ أربعة مساعدين`, A`أربعون درجة`, A`متى نعيد التصحيح؟`, A`المتلازمة بالعدّ`, A`خطآن معًا`, A`شفرة الخمسة`, A`أيونات ضائعة`, A`ماذا نختار؟`];
export const pb = (n, i = -1) => { B.board(); badge(n, 1806, 54, 34); put(TT[n], 1754, n === 5 ? 88 : 76, n === 5 ? 42 : 52, { c: K.y }); TAB.forEach((m, k) => htab(TX(k), 26, 164, m, k === i ? 1 : k < i ? 2 : 0)); line([[66, 104], [1850, 104]], { c: K.d, w: 1.5, a: .7 }); };
export const gist = (n, id) => { pb(n, 3); wr(A`خلاصة المسألة`, 1840, 250, 104, id, 0, { c: K.y }); };
// one line of text at the right; one formula at the right
export const tx = (m, y, id, f, z = 104, c = K.w, x = 1840) => wr(m, x, y, z, id, f, { c }); export const fx = (m, y, id, f, z = 112) => big(m, 1840, y, z, id, f);
// colours of the three codes
export const C3 = PHI, C5 = TGT, C7 = '#7fc4ff', C9 = K.y;
// logarithmic axes with powers of ten
const TEN = { 1: M`1`, .1: M`0.1`, .01: M`0.01`, .001: M`10^{-3}`, 1e-4: M`10^{-4}`, 1e-5: M`10^{-5}`, 1e-6: M`10^{-6}` };
export const ll = (x, y, W, H, X, Y, xs, ys, z = 56) => { const lg = Math.log10, P = plotBox(x, y, W, H, X.map(lg), Y.map(lg)), Q = { x: v => P.x(lg(v)), y: v => P.y(lg(v)) }; P.frame({}); xs.forEach(v => { line([[Q.x(v), y + H], [Q.x(v), y + H - 16]], { c: '#9fb4bf', w: 3 }); put(TEN[v], Q.x(v), y + H + z + 4, z, { al: 'c', c: K.s }); }); ys.forEach(v => { line([[x, Q.y(v)], [x + 16, Q.y(v)]], { c: '#9fb4bf', w: 3 }); put(TEN[v], x - 14, Q.y(v) + z * .33, z, { al: 'r', c: K.s }); }); return Q; };
export const polyl = (Q, D, o) => D.length > 1 && line(D.map(([a, b]) => [Q.x(a), Q.y(b)]), o);
// letters with I, and a digit list
export const l5 = (x, y, d, s, z, o = {}) => alpha(o.a ?? 1, () => [...s].forEach((c, i) => put(c === 'I' ? LI : LG[c], x + d * i, y + z * .34, z, { al: 'c', c: c === 'I' ? '#61777f' : LC[c] })));
export const digs = (x, y, d, s, z, o = {}) => alpha(o.a ?? 1, () => [...s].forEach((c, i) => num(+c, x + d * i, y + z * .34, z, { al: 'c', c: o.c ?? (c === '1' ? TGT : '#7b919b') })));
// nine qubits in three groups with letters of errors: E = { number of the qubit: 'X' | 'Y' | 'Z' | '?' }
const Q_ = M`?`;
export const gr9 = (x, y, r, dx, dy, S, E = {}, o = {}) => alpha(o.a ?? 1, () => { for (let j = 0; j < 3; j++) grp(x, y + dy * j, r, dx, S && S[j], { hit: [1, 2, 3].map(i => E[3 * j + i] ? (o.k ?? 1) : 0), hot: o.hot && o.hot[j] }); Object.entries(E).forEach(([q, c]) => { const i = (q - 1) % 3, j = Math.floor((q - 1) / 3); put(c === '?' ? Q_ : LG[c], x + dx * i, y + dy * j + r * .42, r * 1.2, { al: 'c', c: c === '?' ? BAD : LC[c], a: o.k ?? 1 }); }); });
export const bar = (x, y0, w, h, c, o = {}) => alpha(o.a ?? 1, () => rrect(x - w / 2, y0 - h, w, h, Math.min(8, h / 2), B.rgba(c, .4), { s: c, w: 6 }));
