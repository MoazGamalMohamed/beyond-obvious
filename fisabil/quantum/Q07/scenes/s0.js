// s0.js: lines 012-013: the road of the lecture, eight steps
import * as B from 'board'; import { K, M, A, put, line, arrow, dot, ring, rrect, poly, TAU, PI } from 'board'; import { road8 } from './kit.js';
const D = '#22303a', C0 = '#1f8fbd', C1 = '#c4528a', YL = '#c98a1c', GR = '#2e8a4e', RD = '#b2402f';
const mini = (x, y, s, c) => { rrect(x - 40 * s, y - 52 * s, 80 * s, 104 * s, 8, '#fff8e2', { s: c, w: 6 }); line([[x - 24 * s, y - 18 * s], [x + 24 * s, y - 18 * s]], { c: D, w: 5 }); line([[x - 24 * s, y + 16 * s], [x + 24 * s, y + 16 * s]], { c: D, w: 5 }); };
const I = [
  () => { mini(-60, -8, 1.1, YL); mini(60, -8, 1.1, C0); },
  () => { put(M`S\leq2`, 0, 26, 104, { al: 'c', c: D }); },
  () => { ring(0, -8, 74, { c: D, w: 6 }); arrow(0, -8, 0, -76, { c: YL, w: 9, h: 24 }); arrow(0, -8, 48, -56, { c: C0, w: 9, h: 24 }); },
  () => { for (const e of [-1, 1]) { rrect(e * 92 - 36, -14, 72, 70, 5, '#8f8a7d', { s: D, w: 5 }); poly([[e * 92 - 44, -14], [e * 92, -52], [e * 92 + 44, -14]], RD); } line([[-52, 20], [52, 20]], { c: D, w: 6, dash: [12, 10] }); },
  () => { mini(0, -8, 1.25, YL); line([[-66, -70], [66, 58]], { c: RD, w: 13 }); line([[66, -70], [-66, 58]], { c: RD, w: 13 }); },
  () => { rrect(-120, -22, 240, 34, 8, '#fff8e2', { s: D, w: 5 }); rrect(-116, -18, 166, 26, 6, GR); line([[52, -52], [52, 42]], { c: RD, w: 9 }); },
  () => { const P = [[-70, -50], [70, -50], [0, 50]]; line([P[0], P[1], P[2], P[0]], { c: GR, w: 8 }); P.forEach(([x, y], i) => dot(x, y, 30, [C0, C1, YL][i])); },
  () => { rrect(-88, -74, 176, 118, 10, '#22343d', { s: '#0a1216', w: 5 }); line(Array.from({ length: 50 }, (_, i) => [-74 + 148 * i / 49, -16 - 34 * Math.cos(i / 49 * TAU)]), { c: '#86d98f', w: 5 }); for (let i = 0; i < 8; i++) dot(-74 + 148 * i / 7, -16 - 34 * Math.cos(i / 7 * TAU), 7, '#ffd24a'); rrect(-58, 56, 116, 12, 4, '#22343d'); },
];
const way = () => { B.board(); road8(['12', '13'], A`طريق المحاضرة`, [['12', 'w4'], ['12', 'w7'], ['12', 'w13'], ['12', 'w19'], ['13', 'w3'], ['13', 'w9'], ['13', 'w15'], ['13', 'w22']], I, [A`البطاقة`, A`متباينة بِل`, A`زوج بِل`, A`المختبر`, A`ما الذي سقط؟`, A`حدّ التشابك`, A`ثلاثة جسيمات`, A`الاختبار`]); };
export const scenes = [{ n: 'road', from: '012', f: way }];
