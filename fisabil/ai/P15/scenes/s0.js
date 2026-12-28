// s0.js: lines 001-003: a picture repeated eight times, a big model on a phone; the list of the problems; the rule of the game
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, page, box, pg, phone, AN, BIG, NOISE, COPY, RIGHT, ONE } from './kit.js';
const start = () => { page(-1, null); for (let i = 7; i >= 0; i--) { const k = pop('001', 'w2', .4 + i * .08); if (k > 0) pg(1640 - i * 16, 420 - i * 16, 200, 260, k, { c: COPY, s: 5 }); }
  wr(A`تكرّرت {m|8} مرّات في التدريب`, 1560, 680, 60, '001', 'w3', { al: 'c', c: K.s }); wr(A`هل ينسخها النموذج؟`, 1480, 830, 84, '001', 'w7', { al: 'c', c: AN });
  phone(480, 400, 420, pop('001', 'w10')); wr(A`{m|3\times10^{9}} وزن`, 480, 680, 60, '001', 'w12', { al: 'c', c: K.s }); wr(A`كم قطعة في الثانية؟`, 480, 830, 84, '001', 'w15', { al: 'c', c: AN }); };
const L = [A`دالّة الدرجة`, A`قوّة الطلب`, A`متى ينسخ النموذج؟`, A`بتّات الوزن على هاتف`, A`كم خبيرًا يعمل؟`, A`طول المسوّدة`];
const list = () => { page(-1, null); L.forEach((m, i) => { const y = 240 + i * 150, k = cl(pop('002', 'w4') * 6 - i * .9); if (k <= 0) return; alpha(k, () => { dot(1640, y, 52, i < 3 ? NOISE : ONE); num(i + 1, 1640, y + 26, 76, { al: 'c', c: '#22303a' }); put(m, 1540, y + 28, 88, {}); }); });
  wr(A`نموذج يرسم`, 480, 400, 96, '002', 'w8', { al: 'c', c: NOISE }); wr(A`تكلفة أقلّ`, 480, 850, 96, '002', 'w14', { al: 'c', c: ONE }); };
const game = () => { page(-1, null); [[A`أوقفوا الفيديو`, 'w4', K.y], [A`حاولوا وحدكم`, 'w6', K.o], [A`ثمّ نحلّ معًا`, 'w8', K.g]].forEach(([m, w, c], i) => { const y = 300 + i * 270; box(m, 960, y, 900, 200, 110, pop('003', w), c); if (i) arrow(960, y - 160, 960, y - 110, { c: K.s, w: 9, h: 28, p: q('003', w, .4) }); }); };
export const s0 = [{ n: 'start', from: '001', f: start }, { n: 'list', from: '002', f: list }, { n: 'game', from: '003', f: game }];
