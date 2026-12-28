// s0.js: lines 001-003: three models and their isoFLOP curve; a model that knows 0.7 and says 0.9; the list of the problems; the rule of the game
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, fade, pop, page, box, scale, fn, pts, valleyPlot, par, VX, VY, INK, AN, MOD, READ, TRUE, BAD, LET } from './kit.js';
const start = () => { page(-1, null);
  const k1 = pop('001', 'w1', .6); if (k1 > 0) alpha(cl(k1), () => { const X = x => 200 + (x - 5.8) * 560, Y = y => 760 - (y - 2.16) * 1500; line([[X(5.85), Y(par(5.85))], ...[...Array(41)].map((_, i) => { const x = 5.85 + i * 1.3 / 40; return [X(x), Y(par(x))]; })], { c: K.s, w: 5 });
    VX.forEach((x, i) => { const u = cl(q('001', 'w1', .5) * 3 - i); if (u > 0) dot(X(x), Y(VY[i]), 20 * u, LET); }); });
  wr(A`أيّ حجم أقلّ خسارة؟`, 560, 900, 92, '001', 'w5', { al: 'c', c: AN });
  const k2 = pop('001', 'w10', .6); if (k2 > 0) alpha(cl(k2), () => { [[1250, .7, TRUE, A`ما يعرفه`], [1550, .9, BAD, A`ما يقوله`]].forEach(([x, p, c, m], i) => { const u = i ? cl(pop('001', 'w22')) : 1; if (u <= 0) return; const h = 480 * p * u; rrect(x - 70, 760 - h, 140, h, 8, c); B.num(p.toFixed(1), x, 760 - h - 24, 56, { al: 'c', c }); put(m, x, 840, 54, { al: 'c', c: K.s }); }); });
  wr(A`هل يربح؟`, 1400, 960, 92, '001', 'w19', { al: 'c', c: AN }); };
const L = [A`منحنى الحساب الثابت`, A`التقسيم الأمثل للميزانيّة`, A`القدرات الطارئة`, A`قاعدة تقييم صادقة`, A`الكتلة المفقودة`, A`المكافأة والتباعد`];
const list = () => { page(-1, null); L.forEach((m, i) => { const y = 240 + i * 150, k = cl(pop('002', 'w4') * 6 - i * .9); if (k <= 0) return; alpha(k, () => { dot(1640, y, 52, i < 3 ? MOD : TRUE); num(i + 1, 1640, y + 26, 76, { al: 'c', c: INK }); put(m, 1540, y + 28, 88, {}); }); });
  wr(A`قوانين التدريج`, 520, 400, 96, '002', 'w8', { al: 'c', c: MOD }); wr(A`المعايرة والمكافأة`, 520, 790, 96, '002', 'w12', { al: 'c', c: TRUE }); };
const game = () => { page(-1, null); [[A`أوقفوا الفيديو`, 'w4', K.y], [A`حاولوا وحدكم`, 'w6', K.o], [A`ثمّ نحلّ معًا`, 'w8', K.g]].forEach(([m, w, c], i) => { const y = 300 + i * 270; box(m, 960, y, 900, 200, 110, pop('003', w), c); if (i) arrow(960, y - 160, 960, y - 110, { c: K.s, w: 9, h: 28, p: q('003', w, .4) }); }); };
export const s0 = [{ n: 'start', from: '001', f: start }, { n: 'list', from: '002', f: list }, { n: 'game', from: '003', f: game }];
