// s0.js: lines 010-011: the road of the lecture, eight steps
import * as B from 'board'; import { K, M, A, put, line, arrow, dot, ring, arc, rrect, poly, TAU, PI } from 'board'; import { road8 } from './kit.js';
const D = '#22303a', C0 = '#1f8fbd', CC = '#c4528a', YL = '#c98a1c', GR = '#2e8a4e', RD = '#b2402f';
const wave = (x0, x1, y, h, n, c) => line(Array.from({ length: 61 }, (_, i) => { const u = i / 60; return [x0 + (x1 - x0) * u, y + h * Math.sin(u * TAU * n) * Math.sin(u * PI)]; }), { c, w: 8 });
const I = [
  () => { for (const [x, y] of [[-34, 14], [14, -26]]) { rrect(x - 44, y - 54, 88, 108, 8, '#fff8e2', { s: D, w: 6 }); arrow(x - 18, y + 26, x + 20, y - 26, { c: YL, w: 9, h: 24 }); } line([[-86, -80], [80, 64]], { c: RD, w: 13 }); },
  () => { put(M`\tfrac23`, 0, 40, 150, { al: 'c', c: D }); },
  () => { dot(-110, 20, 30, YL); wave(-70, 70, 20, 16, 3, GR); ring(110, 20, 30, { c: YL, w: 9 }); arrow(-90, -40, 90, -40, { c: D, w: 7, h: 24 }); },
  () => { put(M`?`, 0, 40, 170, { al: 'c', c: YL }); },
  () => { rrect(-120, 0, 90, 56, 5, '#8f8a7d', { s: D, w: 5 }); poly(Array.from({ length: 25 }, (_, i) => [-75 - 42 * Math.cos(i / 24 * PI), -42 * Math.sin(i / 24 * PI)]), '#f4f6f7'); arc(-75, 0, 42, 0, PI, { c: D, w: 5 }); line([[-60, -40], [70, -78]], { c: GR, w: 8 }); rrect(66, -96, 50, 34, 5, YL, { s: D, w: 5 }); for (const e of [-1, 1]) rrect(91 + e * 48 - 18, -90, 36, 22, 3, C0); },
  () => { put(M`00`, -90, -24, 62, { al: 'c', c: D }); put(M`01`, -90, 56, 62, { al: 'c', c: D }); arrow(-40, -14, 30, -14, { c: D, w: 8, h: 26 }); dot(82, -14, 40, YL); },
  () => { for (const x of [-120, 0, 120]) dot(x, 0, 25, x ? C0 : YL); wave(-92, -28, 0, 14, 1.5, GR); wave(28, 92, 0, 14, 1.5, GR); arc(0, 40, 140, .55, PI - .55, { c: GR, w: 7 }); },
  () => { rrect(-88, -74, 176, 118, 10, '#22343d', { s: '#0a1216', w: 5 }); line([[-70, 26], [70, -56]], { c: '#86d98f', w: 6 }); for (let i = 0; i < 7; i++) dot(-66 + 22 * i, 23 - 12.9 * i, 8, '#ffd24a'); rrect(-58, 56, 116, 12, 4, '#22343d'); },
];
const way = () => { B.board(); road8(['10', '11'], A`طريق المحاضرة`, [['10', 'w5'], ['10', 'w12'], ['10', 'w15'], ['10', 'w20'], ['11', 'w3'], ['11', 'w7'], ['11', 'w12'], ['11', 'w15']], I, [A`النسخ ممتنع`, A`الحدّ الكلاسيكيّ`, A`النقل الآنيّ`, A`ما الذي انتقل؟`, A`في المختبر`, A`بتّان بكيوبت`, A`شبكة كمّيّة`, A`الاختبار`]); };
export const scenes = [{ n: 'road', from: '010', f: way }];
