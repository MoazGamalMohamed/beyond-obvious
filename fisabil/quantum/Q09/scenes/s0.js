// s0.js: lines 010-011: the road of the lecture, eight steps
import * as B from 'board'; import { K, M, A, put, line, arrow, dot, ring, arc, rrect, TAU, PI } from 'board'; import { road8, ear, keyI, lock } from './kit.js';
const D = '#22303a', C0 = '#1f8fbd', CC = '#c4528a', YL = '#c98a1c', GR = '#2e8a4e', RD = '#b2402f';
const two = (x, y, l, a, c) => { for (const e of [-1, 1]) arrow(x, y, x + e * l * Math.cos(a), y - e * l * Math.sin(a), { c, w: 9, h: 24 }); };
const I = [
  () => { lock(0, 0, .95); },
  () => { [[-110, 0, C0], [-36, PI / 2, CC], [40, PI / 4, C0], [115, PI * .75, CC]].forEach(([x, a, c]) => two(x, -4, 44, a, c)); },
  () => { ear(0, -8, 58, { look: [-1, .3] }); },
  () => { line([[-110, 70], [-110, -90]], { c: D, w: 6 }); line([[-110, 70], [120, 70]], { c: D, w: 6 }); line(Array.from({ length: 41 }, (_, i) => { const q = .5 * i / 40; return [-110 + 420 * q, 70 - 280 * Math.sqrt(q * (1 - q))]; }), { c: YL, w: 11 }); },
  () => { put(M`0110`, 0, -20, 74, { al: 'c', c: D }); put(M`0100`, 0, 62, 74, { al: 'c', c: D }); ring(18, 12, 74, { c: RD, w: 9 }); },
  () => { keyI(0, -10, 1.2, { c: YL }); },
  () => { rrect(-110, -44, 130, 88, 12, '#33434b', { s: D, w: 6 }); dot(-8, 0, 17, '#ff9a3c'); for (const x of [58, 104]) dot(x, 0, 19, YL); },
  () => { rrect(-88, -74, 176, 118, 10, '#22343d', { s: '#0a1216', w: 5 }); line(Array.from({ length: 31 }, (_, i) => [-66 + 4.4 * i, 26 - 80 * Math.sqrt(i / 30)]), { c: '#ffd24a', w: 7 }); for (const [x, y] of [[-30, 18], [10, 4], [44, -8], [24, 26]]) dot(x, y, 7, '#c7a2ff'); rrect(-58, 56, 116, 12, 4, '#22343d'); },
];
const way = () => { B.board(); road8(['10', '11'], A`طريق المحاضرة`, [['10', 'w7'], ['10', 'w14'], ['10', 'w18'], ['10', 'w21'], ['11', 'w3'], ['11', 'w4'], ['11', 'w7'], ['11', 'w10']], I, [A`لوحة المرّة الواحدة`, A`أربع حالات`, A`المتنصّت`, A`كم يعرف؟`, A`نكشفه`, A`نصنع المفتاح`, A`الأجهزة`, A`الاختبار`]); };
export const scenes = [{ n: 'road', from: '010', f: way }];
