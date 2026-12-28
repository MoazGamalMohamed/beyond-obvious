// s0.js: lines 010-011: the road of the lecture, eight steps
import * as B from 'board'; import { K, M, A, put, line, arrow, dot, ring, rrect, num, TAU, PI } from 'board'; import { road8, wells, andG, cnot, tof, circ, turn } from './kit.js';
const D = '#22303a', C0 = '#1f8fbd', CC = '#c4528a', YL = '#c98a1c', GR = '#2e8a4e', RD = '#b2402f', VI = '#7a4fb8';
const wire = (ys, a = -120, b = 120) => ys.forEach(y => line([[a, y], [b, y]], { c: '#5d7783', w: 6 }));
const I = [
  () => { line(Array.from({ length: 41 }, (_, i) => { const u = -1.45 + 2.9 * i / 40, w = Math.abs(u), h = w < 1 ? (1 - u * u) ** 2 : 1.7 * (w - 1) ** 2 * (1 + 2 * (w - 1)); return [u * 72, 50 - 95 * h]; }), { c: C0, w: 11 }); dot(-72, 24, 24, YL); },
  () => { arrow(-105, -40, 105, -40, { c: GR, w: 13, h: 36 }); arrow(105, 34, -105, 34, { c: GR, w: 13, h: 36 }); },
  () => { wire([-96, -42, 16]); tof(0, -96, -42, 16, { c: YL, R: 26, w: 9 }); },
  () => { num(3, -78, 24, 92, { al: 'c', c: D }); put(M`+`, 0, 22, 84, { al: 'c', c: D }); num(5, 78, 24, 92, { al: 'c', c: D }); },
  () => { for (const [x, y, v] of [[-76, -30, 1], [0, 24, 0], [76, -30, 1]]) { rrect(x - 32, y - 32, 64, 64, 10, '#f7d9d2', { s: RD, w: 6 }); num(v, x, y + 20, 56, { al: 'c', c: RD }); } },
  () => { ring(0, -10, 82, { c: D, w: 7 }); arrow(0, -10, 0, -84, { c: C0, w: 11, h: 28 }); arrow(0, -10, 74, -10, { c: VI, w: 11, h: 28 }); },
  () => { rrect(-100, -70, 200, 130, 12, '#33434b', { s: D, w: 6 }); for (const [x, y] of [[-46, 22], [46, 22], [0, -34]]) dot(x, y, 19, '#8fd3ee'); line([[-46, 22], [46, 22], [0, -34], [-46, 22]], { c: '#8fd3ee', w: 5 }); },
  () => { rrect(-88, -74, 176, 118, 10, '#22343d', { s: '#0a1216', w: 5 }); line(Array.from({ length: 31 }, (_, i) => [-66 + 4.4 * i, 24 - 78 / (1 + .22 * i)]), { c: '#ff8a4a', w: 7 }); line([[-66, 28], [66, 28]], { c: '#ffd24a', w: 5, dash: [10, 8] }); rrect(-58, 56, 116, 12, 4, '#22343d'); },
];
const way = () => { B.board(); road8(['10', '11'], A`طريق المحاضرة`, [['10', 'w4'], ['10', 'w9'], ['10', 'w15'], ['10', 'w19'], ['11', 'w4'], ['11', 'w11'], ['11', 'w16'], ['11', 'w19']], I, [A`حرارة المحو`, A`منطق لا يمحو`, A`بوّابة تكفي`, A`دارة الجمع`, A`البتّات المتبقّية`, A`نصف نفي`, A`في المختبر`, A`الاختبار`]); };
export const scenes = [{ n: 'road', from: '010', f: way }];
