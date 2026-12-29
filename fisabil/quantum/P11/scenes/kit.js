// kit.js: eleventh problem session (Lectures 28, 29 and 30). The head of a problem with the names of this session, digits on wires, places of electrons, the area of a circuit; everything else comes from the tenth session and from the three lectures.
import * as B from 'board'; import { K, M, A, put, line, arrow, dot, ring, rrect, alpha, num, cl, lerp, ss, PI, TAU } from 'board'; import { wr } from 'qc'; import { badge, TX } from '../../P01/scenes/kit.js'; import { TAB, htab } from '../../P02/scenes/kit.js';
export * from '../../P10/scenes/kit.js'; import { L0, L1, PHI, TGT, BAD } from '../../P10/scenes/kit.js';
export { sp, UP, DN, spins, pair, gbox, block, phase, elec } from '../../Q28/scenes/kit.js'; export { qbox, pc } from '../../Q29/scenes/kit.js'; export { tiles, lum, watch, bits } from '../../Q30/scenes/kit.js';
export const TT = [null, A`البوّابة الأخيرة`, A`كم خطوة نحتاج؟`, A`إشارة القفزة`, A`عرض الدارة وطولها`, A`كم نبعد عن القاع؟`, A`يوم ونصف لزاوية واحدة`, A`نحو ضجيج صفر`, A`كم سلسلة نقرأ؟`, A`سباق مع غروفر`, A`درجة فوق الواحد`];
export const pb = (n, i = -1) => { B.board(); badge(n, 1806, 54, 34); put(TT[n], [2, 5, 8].includes(n) ? 1738 : 1754, n === 7 ? 86 : 78, [4, 5, 6, 7].includes(n) ? 45 : 50, { c: K.y }); TAB.forEach((m, k) => htab(TX(k), 26, 164, m, k === i ? 1 : k < i ? 2 : 0)); line([[66, 104], [1850, 104]], { c: K.d, w: 1.5, a: .7 }); };
export const gist = (n, id) => { pb(n, 3); wr(A`خلاصة المسألة`, 1840, 250, 104, id, 0, { c: K.y }); };
// a digit in a small tile: 0 cyan, 1 pink
export const digit = (x, y, b, s = 74, a = 1) => { if (a > 0) alpha(a, () => { const c = b ? L1 : L0; rrect(x - s / 2, y - s / 2, s, s, s * .18, '#122630', { s: c, w: 5 }); num(b, x, y + s * .3, s * .82, { al: 'c', c }); }); };
