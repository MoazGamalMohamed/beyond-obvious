// s0.js: lines 001-003: two scores and a higher temperature; a new task and what the model forgets of the old; the list of the problems; the rule of the game
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, fade, pop, page, head, sumUp, box, spring, die, knob, tower, INK, AN, HOT, OLDC, NEWC, LO } from './kit.js';
const start = () => { page(-1, null);
  const k1 = pop('001', 'w1', .6); if (k1 > 0) { die(1500, 420, 1.6 * k1, 5, -.2); }
  wr(M`s=(2,\ 0)`, 1500, 640, 90, '001', 'w3', { al: 'c' }); knob(1500, 820, 80, on('001', 'w12') ? lerp(.2, .85, q('001', 'w12', 1)) : .2, pop('001', 'w11'));
  const k2 = pop('001', 'w15', .6); if (k2 > 0) alpha(cl(k2), () => { line([[260, 620], [260, 300]], { c: K.s, w: 8 }); spring(260, 620, 460, OLDC); dot(650, 460, 34, AN); spring(680, 1000, 460, NEWC); line([[1000, 620], [1000, 300]], { c: K.s, w: 8 }); });
  wr(A`كم ينسى؟`, 630, 760, 96, '001', 'w20', { al: 'c', c: AN }); };
const L = [A`درجة الحرارة باليد`, A`العملة`, A`أخذ عيّنات النواة`, A`قناع الخسارة`, A`التكيّف منخفض الرتبة`, A`النسيان الكارثيّ`];
const list = () => { page(-1, null); L.forEach((m, i) => { const y = 240 + i * 150, k = cl(pop('002', 'w4') * 6 - i * .9); if (k <= 0) return; alpha(k, () => { dot(1640, y, 52, i < 3 ? HOT : NEWC); num(i + 1, 1640, y + 26, 76, { al: 'c', c: INK }); put(m, 1540, y + 28, 92, {}); }); });
  wr(A`أخذ العيّنات`, 560, 400, 96, '002', 'w6', { al: 'c', c: HOT }); wr(A`ضبطه الدقيق ليجيب`, 560, 790, 84, '002', 'w14', { al: 'c', c: NEWC }); const k = pop('002', 'w8'); if (k > 0) die(560, 560, 1.1 * k, 3, .25); };
const game = () => { page(-1, null); [[A`أوقفوا الفيديو`, 'w4', K.y], [A`حاولوا وحدكم`, 'w6', K.o], [A`ثمّ نحلّ معًا`, 'w8', K.g]].forEach(([m, w, c], i) => { const y = 300 + i * 270; box(m, 960, y, 900, 200, 110, pop('003', w), c); if (i) arrow(960, y - 160, 960, y - 110, { c: K.s, w: 9, h: 28, p: q('003', w, .4) }); }); };
export const s0 = [{ n: 'start', from: '001', f: start }, { n: 'list', from: '002', f: list }, { n: 'game', from: '003', f: game }];
