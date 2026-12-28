// kit.js: sixth problem session (Lectures 17 and 18). The head of a problem with the names of this session, a card with a message, a row of numbers with arrows between them. The other drawings come from the earlier sessions and from Lectures 17 and 18.
import * as B from 'board'; import { K, M, A, put, line, arrow, dot, ring, rrect, alpha, group, num, cl, lerp, ss, PI, TAU } from 'board'; import { wr } from 'qc'; import { badge, TX } from '../../P01/scenes/kit.js'; import { TAB, htab } from '../../P02/scenes/kit.js';
export * from '../../P05/scenes/kit.js'; export { loop, mode, spotOn, lock } from '../../Q17/scenes/kit.js'; export { block, reg, odo, duo, patch, gatesea } from '../../Q18/scenes/kit.js';
export const TT = [null, A`قاسم من غير عوامل`, A`أيّ أساس ينجح؟`, A`نحلّل {m|35} باليد`, A`ثلاث نتائج من الدارة`, A`أربع موجات على حلقة`, A`نجمع ستّة، فنطرح اثنين`, A`أيّ بتّ يضرّ؟`, A`كم خطأ نسمح به؟`, A`كم كيوبتًا لكيوبت واحد؟`, A`نفتح القفل`];
export const pb = (n, i = -1) => { B.board(); badge(n, 1806, 54, 34); put(TT[n], 1754, [2, 6, 8].includes(n) ? 84 : 76, [2, 6, 8].includes(n) ? 44 : 52, { c: K.y }); TAB.forEach((m, k) => htab(TX(k), 26, 164, m, k === i ? 1 : k < i ? 2 : 0)); line([[66, 104], [1850, 104]], { c: K.d, w: 1.5, a: .7 }); };
export const gist = (n, id) => { pb(n, 3); wr(A`خلاصة المسألة`, 1840, 250, 104, id, 0, { c: K.y }); };
// colours of this session: the number N white, a base or a gate orange, a remainder cyan, the order yellow, factors and results green, a common turn violet, the start 1 mint, what fails red
export const BASE = K.o, REM = K.c, STP = K.y, FAC = K.g, VIO = '#c7a2ff', ONE = '#8affc2', LOST = K.r, GREY = K.s, QM = M`?`;
// a card with a number: the locked message red, the message itself green
export const card = (x, y, s, m, c, o = {}) => alpha(o.a ?? 1, () => { rrect(x - s * 1.15, y - s * .8, s * 2.3, s * 1.6, s * .1, '#f4efdf', { s: c, w: Math.max(4, s * .07) }); if (m) put(m, x, y + s * .42, s * 1.25, { al: 'c', c }); });
// a remainder in a round field
export const spot = (x, y, r, n, c, o = {}) => alpha(o.a ?? 1, () => { if (o.hot) dot(x, y, r * 1.3, B.rgba(c, .32 * o.hot)); dot(x, y, r, '#14262f'); ring(x, y, r, { c, w: 6 }); num(n, x, y + r * .40, r * (n > 99 ? .86 : 1.08), { al: 'c', c }); });
