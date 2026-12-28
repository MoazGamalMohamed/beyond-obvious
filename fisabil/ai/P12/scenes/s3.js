// s3.js: lines 301-307: nucleus sampling on p = (0.6, 0.2, 0.1, 0.05, 0.05): keep the fewest letters whose sum reaches p; 0.5 -> (1); 0.75 -> (0.75, 0.25); 0.9 -> (2/3, 2/9, 1/9); flat (1/4 x 4) at 0.75 keeps 3 (check.py)
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, fade, pop, page, head, sumUp, box, AN, HOT, LO } from './kit.js';
const P = 2, PR = [.6, .2, .1, .05, .05], LAB = [M`0.6`, M`0.2`, M`0.1`, M`0.05`, M`0.05`];
// five bars from right to left; n = how many are kept (blue), the others grey; y = their base, H = height of 0.6
const five = (x, y, H, n, k, lab = true) => PR.forEach((v, i) => { const u = cl(k * 5 - i); if (u <= 0) return; const X = x - i * 200, h = H * v / .6 * u; rrect(X - 70, y - h, 140, h, 10, i < n ? LO : '#4a5a63'); if (lab) put(LAB[i], X, y - h - 24, 54, { al: 'c', c: i < n ? LO : K.s, a: u }); });
const task = () => { page(P, null); head(3, A`أخذ عيّنات النواة`, '301'); five(1500, 760, 380, 5, q('301', 'w9', 1.4));
  wr(A`ما الحروف التي تبقى عند`, 1500, 920, 66, '302', 'w1', { c: AN }); wr(M`p=0.5,\ 0.75,\ 0.9\ ?`, 620, 920, 72, '302', 'w8', { al: 'c', c: AN }); wr(A`وما احتمالاتها بعد القسمة؟`, 1500, 1030, 66, '302', 'w16', { c: AN }); };
const go = () => { page(P, null); wr(A`نجمع من الأكبر حتى نبلغ الحدّ`, 1820, 220, 70, '303', 'w2', { c: K.s });
  const rows = [['303', 'w13', M`p=0.5`, 1, M`(1)`], ['304', 'w1', M`p=0.75`, 2, M`0.8\ \rightarrow\ (0.75,\ 0.25)`], ['305', 'w1', M`p=0.9`, 3, M`0.9\ \rightarrow\ (\tfrac23,\ \tfrac29,\ \tfrac19)`]];
  rows.forEach(([id, f, m, n, r], j) => { const y = 470 + j * 250, k = pop(id, f, .8); if (k <= 0) return; wr(m, 1800, y, 64, id, f, { al: 'r', c: AN }); PR.forEach((v, i) => { const X = 1450 - i * 120, h = 160 * v / .6 * cl(k * 5 - i); if (h > 0) rrect(X - 45, y + 20 - h, 90, h, 8, i < n ? LO : '#4a5a63'); });
    wr(r, 560, y, 64, id, j === 0 ? 'w16' : j === 1 ? 'w9' : 'w9', { al: 'c', c: LO }); }); };
const flat = () => { page(P, null); wr(A`ولو كان التوزيع مسطّحًا؟`, 1820, 230, 76, '306', 'w1', { c: AN });
  [0, 1, 2, 3].forEach(i => { const k = pop('306', 'w5', .5 + i * .15); if (k <= 0) return; const X = 1400 - i * 200, h = 300 * cl(k), kept = on('306', 'w10') && i < 3; rrect(X - 70, 760 - h, 140, h, 10, kept ? LO : '#4a5a63'); put(M`0.25`, X, 760 - h - 24, 54, { al: 'c', c: kept ? LO : K.s }); });
  wr(M`p=0.75`, 1700, 640, 70, '306', 'w12', { al: 'c', c: AN }); wr(A`ثلاثة حروف، لا اثنان`, 960, 920, 80, '306', 'w15', { al: 'c', c: LO }); };
const sum3 = () => { page(P, null); five(1500, 640, 300, 2, 1, false); sumUp(A`النواة تقصّ بمجموع ثابت، لا بعدد ثابت`, A`قليل حيث النموذج واثق، وكثير حيث يتردّد`, '307', 'w3', 'w10'); };
export const s3 = [{ n: 'task3', from: '301', f: task }, { n: 'go3', from: '303', f: go }, { n: 'flat3', from: '306', f: flat }, { n: 'sum3', from: '307', f: sum3 }];
