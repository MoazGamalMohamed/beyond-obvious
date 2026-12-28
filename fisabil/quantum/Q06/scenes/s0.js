// s0.js: lines 015-016: the road of the lecture, eight steps
import * as B from 'board'; import { K, M, A, put, line, arrow, dot, ring, arc, rrect, num, poly, TAU, PI } from 'board'; import { road8, cnot, coin2, spotI } from './kit.js';
const D = '#22303a', C0 = '#1f8fbd', C1 = '#c4528a', YL = '#c98a1c', GR = '#2e8a4e';
const wv = (x0, x1, y, c, n = 3) => line(Array.from({ length: 41 }, (_, i) => { const u = i / 40; return [x0 + (x1 - x0) * u, y + 13 * Math.sin(u * n * TAU - B.T * 5) * Math.sin(u * PI)]; }), { c, w: 9 });
const I = [
  () => { for (const y of [-50, 40]) line([[-130, y], [130, y]], { c: D, w: 6 }); dot(0, -50, 16, GR); line([[0, -50], [0, 40]], { c: GR, w: 9 }); ring(0, 40, 34, { c: GR, w: 9 }); line([[0, 40], [0, 74]], { c: GR, w: 9 }); line([[-34, 40], [34, 40]], { c: GR, w: 9 }); },
  () => { wv(-60, 60, 0, GR); dot(-78, 0, 40, C0); dot(78, 0, 40, C1); },
  () => { rrect(-120, -80, 240, 150, 14, '#0b151b'); for (const e of [-1, 1]) spotI(e * 48, -5, 26, 0); line([[-120, 62], [120, -72]], { c: '#8a5cff', w: 9 }); },
  () => { coin2(-72, 0, 60, B.T * 1.6); put(M`\neq`, 14, 26, 84, { al: 'c', c: D }); wv(62, 134, 0, GR, 2); },
  () => { rrect(-74, -84, 148, 148, 4, 'rgba(46,138,78,.18)', { s: GR, w: 6 }); line([[0, -84], [74, -10], [0, 64], [-74, -10], [0, -84]], { c: D, w: 6 }); for (const [x, y] of [[-74, -84], [74, -84], [-74, 64], [74, 64]]) dot(x, y, 15, YL); },
  () => { for (const e of [-1, 1]) { rrect(e * 96 - 38, -10, 76, 66, 6, '#8f8a7d', { s: D, w: 5 }); arc(e * 96, -10, 38, 0, PI, { c: D, w: 8 }); } rrect(-34, -70, 68, 46, 4, '#ffffff', { s: D, w: 5 }); line([[-34, -70], [0, -44], [34, -70]], { c: D, w: 5 }); put(M`?`, 0, 52, 84, { al: 'c', c: '#b2402f' }); },
  () => { const P = [[-70, -50], [70, -50], [0, 50]]; line([P[0], P[1], P[2], P[0]], { c: GR, w: 8 }); P.forEach(([x, y], i) => dot(x, y, 30, [C0, C1, YL][i])); },
  () => { rrect(-88, -74, 176, 118, 10, '#22343d', { s: '#0a1216', w: 5 }); line(Array.from({ length: 50 }, (_, i) => [-74 + 148 * i / 49, -16 - 34 * Math.cos(i / 49 * TAU * 2)]), { c: '#86d98f', w: 5 }); for (let i = 0; i < 8; i++) dot(-74 + 148 * i / 7, -16 - 34 * Math.cos(i / 7 * TAU * 2), 7, '#ffd24a'); rrect(-58, 56, 116, 12, 4, '#22343d'); },
];
const way = () => { B.board(); road8(['15', '16'], A`طريق المحاضرة`, [['15', 'w5'], ['15', 'w9'], ['15', 'w13'], ['15', 'w20'], ['16', 'w4'], ['16', 'w8'], ['16', 'w13'], ['16', 'w17']], I, [A`بوّابة بشرط`, A`زوج بِل`, A`في المختبر`, A`شاهد التشابك`, A`حالات بِل`, A`هل تصل رسالة؟`, A`كيوبت ثالث`, A`الاختبار`]); };
export const scenes = [{ n: 'road', from: '015', f: way }];
