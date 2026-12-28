// s0.js: lines 010-011: the road of the lecture, eight steps
import * as B from 'board'; import { K, M, A, put, line, arrow, dot, ring, rrect, num, poly, TAU, PI } from 'board'; import { road8, cnot } from './kit.js';
const D = '#22303a', C0 = '#1f8fbd', YL = '#c98a1c', GR = '#2e8a4e', RD = '#b2402f', VI = '#7a4fb8';
const arcs = (r, a0, a1, c, w) => line(Array.from({ length: 33 }, (_, i) => { const a = a0 + (a1 - a0) * i / 32; return [r * Math.cos(a), -10 - r * Math.sin(a)]; }), { c, w });
const I = [
  () => { arrow(-60, 60, -60, -88, { c: YL, w: 12, h: 34 }); arrow(-60, 60, 88, 60, { c: C0, w: 12, h: 34 }); },
  () => { for (const y of [-74, -26, 22, 70]) line([[-105, y], [105, y]], { c: '#5d7783', w: 5 }); cnot(-52, -74, 22, { R: 24, w: 8, c: GR }); cnot(52, 70, -26, { R: 24, w: 8, c: GR }); },
  () => { const a = [[-62, -28], [18, -28], [18, 60], [-62, 60]], s = [44, -40]; poly(a, '#f0c870'); poly([a[0], a[1], [a[1][0] + s[0], a[1][1] + s[1]], [a[0][0] + s[0], a[0][1] + s[1]]], '#f7e2a8'); poly([a[1], a[2], [a[2][0] + s[0], a[2][1] + s[1]], [a[1][0] + s[0], a[1][1] + s[1]]], '#c98a3c'); line([...a, a[0], [a[0][0] + 44, a[0][1] - 40], [62, -68], [62, 20], [18, 60]], { c: D, w: 6 }); line([[18, -28], [62, -68]], { c: D, w: 6 }); },
  () => { ring(0, -10, 84, { c: D, w: 6 }); for (let i = 0; i < 17; i++) { const a = i * 1.0961; dot(84 * Math.cos(a), -10 - 84 * Math.sin(a), 11, YL); } },
  () => { line([[-90, 60], [40, 60]], { c: C0, w: 11 }); arrow(40, 60, 40, -60, { c: GR, w: 11, h: 30 }); arrow(40, -60, -70, -60, { c: C0, w: 11, h: 30 }); arrow(-70, -60, -70, 34, { c: GR, w: 11, h: 30 }); },
  () => { put(M`T`, -58, 34, 130, { al: 'c', c: YL }); put(M`\times`, 12, 26, 70, { al: 'c', c: D }); num(10, 70, 26, 88, { al: 'c', c: D }); },
  () => { for (let i = 0; i < 7; i++) dot(-93 + 31 * i, 34, 13, i === 4 ? VI : C0); arrow(0, -88, 31, 8, { c: VI, w: 9, h: 28 }); },
  () => { rrect(-88, -74, 176, 118, 10, '#22343d', { s: '#0a1216', w: 5 }); for (let i = 0; i < 5; i++) { const h = 8 * 1.75 ** i; rrect(-66 + 27 * i, 32 - h, 20, h, 3, '#ffd24a'); } rrect(-58, 56, 116, 12, 4, '#22343d'); },
];
const way = () => { B.board(); road8(['10', '11'], A`طريق المحاضرة`, [['10', 'w4'], ['10', 'w11'], ['10', 'w17'], ['10', 'w22'], ['11', 'w3'], ['11', 'w9'], ['11', 'w13'], ['11', 'w17']], I, [A`محوران يكفيان`, A`كيوبتات كثيرة`, A`المكعّب`, A`دوران لا يعود`, A`المبدّل`, A`أقلّ عدد`, A`الحالة السحريّة`, A`الاختبار`]); };
export const scenes = [{ n: 'road', from: '010', f: way }];
