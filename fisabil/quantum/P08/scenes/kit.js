// kit.js: eighth problem session (Lectures 21, 22 and 23). The head of a problem with the names of this session and the drawings that several problems share; everything else comes from the earlier sessions and from the three lectures.
import * as B from 'board'; import { K, M, A, put, line, arrow, dot, ring, rrect, alpha, num, cl, lerp, ss, PI, TAU } from 'board'; import { wr } from 'qc'; import { badge, TX } from '../../P01/scenes/kit.js'; import { TAB, htab } from '../../P02/scenes/kit.js';
export * from '../../P07/scenes/kit.js';
export { circuit, ladder, wavy, CHG, JOS, PHI, L0, L1, L2, MET } from '../../Q21/scenes/kit.js'; export { law, pts, fan, ear, ENV, PTS } from '../../Q22/scenes/kit.js'; export { gates, dial, RD, RN } from '../../Q23/scenes/kit.js'; export { plotBox } from 'plots'; export { cross, tick } from 'kit';
import { plotBox } from 'plots'; import SIM from 'sim'; import { L0, L1, L2, PHI } from '../../Q21/scenes/kit.js'; export { SIM };
export const TT = [null, A`نصمّم الكيوبت`, A`لماذا نبرّد؟`, A`متى نوقف البوّابة؟`, A`كم يعيش الكيوبت؟`, A`أعلى أم أقلّ؟`, A`أيّ المعدّلين أكبر؟`, A`خطأ سببه الزمن`, A`كاشف لا نثق به`, A`أربعة أعشار درجة`, A`ماذا نصلح أوّلًا؟`];
export const pb = (n, i = -1) => { B.board(); badge(n, 1806, 54, 34); put(TT[n], n === 4 ? 1730 : 1754, n === 9 ? 84 : 76, n === 9 ? 44 : 52, { c: K.y }); TAB.forEach((m, k) => htab(TX(k), 26, 164, m, k === i ? 1 : k < i ? 2 : 0)); line([[66, 104], [1850, 104]], { c: K.d, w: 1.5, a: .7 }); };
export const gist = (n, id) => { pb(n, 3); wr(A`خلاصة المسألة`, 1840, 250, 104, id, 0, { c: K.y }); };
// colours of this session: time (relaxation and lost phase) light blue TIM, control orange CTL, leakage violet LEK
export const TIM = '#7fc4ff', CTL = PHI, LEK = L2;
const NUM = { 0: M`0`, 10: M`10`, 20: M`20`, 30: M`30`, 40: M`40`, 50: M`50`, 80: M`80`, 100: M`100`, 150: M`150`, 25: M`25`, 1: M`1`, 2: M`2`, 3: M`3`, 4: M`4`, 5: M`5`, 6: M`6`, 300: M`300`, 1000: M`1000`, 2000: M`2000`, 450: M`450`, 900: M`900`, .5: M`0.5`, 60: M`60` };
// axes with numbers: xs, ys = lists of numbers that stand in NUM
export const axes = (x, y, W, H, X, Y, xs = [], ys = [], o = {}) => { const P = plotBox(x, y, W, H, X, Y), z = o.z ?? 58; P.frame({}); xs.forEach(v => { line([[P.x(v), y + H], [P.x(v), y + H - 16]], { c: '#9fb4bf', w: 3 }); put(NUM[v], P.x(v), y + H + z + 4, z, { al: 'c', c: K.s }); }); ys.forEach(v => { line([[x, P.y(v)], [x + 16, P.y(v)]], { c: '#9fb4bf', w: 3 }); put(NUM[v], x - 14, P.y(v) + z * .33, z, { al: 'r', c: K.s }); }); return P; };
export const lab = (m, x, y, z = 66, c = K.s, al = 'c', a = 1) => put(m, x, y, z, { al, c, a });
// one block of a rate: the whole height of the column stands for the rate
export const block = (x, y, w, h, c, m, o = {}) => alpha(o.a ?? 1, () => { rrect(x, y - h, w, h - 6, 8, B.rgba(c, .30), { s: c, w: 6 }); if (m && h > 60) put(m, x + w / 2, y - h / 2 + (o.z ?? 70) * .34, o.z ?? 70, { al: 'c', c }); });
