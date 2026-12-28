// s0.js: lines 015-016: the road of the lecture, seven steps
import * as B from 'board'; import { K, M, A, put, line, arrow, dot, ring, arc, rrect, num, TAU, PI, cl } from 'board'; import { road7, two, rack, laptop } from './kit.js';
const D = '#22303a', C0 = '#1f8fbd', C1 = '#c4528a', YL = '#c98a1c', GR = '#2e8a4e', OR = '#c86a1e';
const box4 = (f, s = 60) => { rrect(-s, -s, 2 * s, 2 * s, 8, 'rgba(255,255,255,.35)', { s: D, w: 6 }); line([[0, -s], [0, s]], { c: D, w: 4 }); line([[-s, 0], [s, 0]], { c: D, w: 4 }); [0, 1, 2, 3].forEach(i => f(((i & 1) - .5) * s, ((i >> 1) - .5) * s, i)); };
const hand = (x, y, l, a, c) => arrow(x - l * Math.cos(a) / 2, y + l * Math.sin(a) / 2, x + l * Math.cos(a) / 2, y - l * Math.sin(a) / 2, { c, w: 8, h: 18 });
const I = [
  () => box4((x, y, i) => hand(x, y, 46, .5 + 1.3 * i + B.T * .8, YL), 66),
  () => { hand(-104, -20, 58, .9 + B.T * .5, C0); put(M`\otimes`, -30, 12, 92, { al: 'c', c: D }); hand(44, -20, 58, .3 - B.T * .7, C1); put(M`=`, 108, 6, 72, { al: 'c', c: D }); },
  () => { line(Array.from({ length: 41 }, (_, i) => { const u = i / 40; return [-62 + 124 * u, -10 + 15 * Math.sin(u * 4 * TAU - B.T * 5) * Math.sin(u * PI)]; }), { c: GR, w: 9 }); dot(-74, -10, 38, C0); dot(74, -10, 38, C1); },
  () => { line([[-140, 30], [140, 30]], { c: D, w: 7 }); B.poly([[-26, 8], [0, -10], [26, 8], [26, 44], [0, 62], [-26, 44]], '#8fb3d6'); for (const s of [-1, 1]) { const u = (B.T * .5) % 1; dot(s * (30 + 100 * u), 30, 13, YL, { glow: 2 }); ring(s * 96, -28, 34, { c: C1, w: 8 }); } line([[0, -84], [0, -12]], { c: '#c33', w: 9 }); },
  () => { const c = Math.cos(B.T * 1.6); line(Array.from({ length: 61 }, (_, i) => [-120 + 240 * i / 60, -10 - 54 * Math.cos(i / 60 * 2 * TAU + B.T * 1.6)]), { c: GR, w: 10 }); dot(0, -10 - 54 * c, 14, D); },
  () => { rrect(-96, -76, 96, 92, 10, '#22343d', { s: D, w: 4 }); arc(-48, -14, 34, .25, PI - .25, { c: '#5cc8ea', w: 6 }); arrow(-48, -12, -22, -48, { c: '#5cc8ea', w: 6, h: 15 }); const k = .35 + .65 * Math.abs(Math.sin(B.T * .8)); ring(78, -14, 58, { c: D, w: 5 }); arrow(78, -14, 78 + 40 * k, -14 - 40 * k, { c: YL, w: 9, h: 20 }); },
  () => { for (let i = 0; i < 3; i++) { const s = .30 + .19 * i; rack(-104 + 92 * i, 56 - 120 * s, s, { k: i + 3 }); } },
];
const way = () => { B.board(); road7(['015', '016'], A`طريق المحاضرة`, [['015', 'w4'], ['015', 'w10'], ['015', 'w13'], ['015', 'w20'], ['016', 'w3'], ['016', 'w8'], ['016', 'w13']], [I[0], I[1], I[2], () => { I[3](); }, I[5], I[6], () => { rrect(-88, -74, 176, 118, 10, '#22343d', { s: '#0a1216', w: 5 }); line(Array.from({ length: 50 }, (_, i) => [-74 + 148 * i / 49, -16 - 34 * Math.cos(i / 49 * TAU * 1.5)]), { c: '#86d98f', w: 5 }); for (let i = 0; i < 8; i++) dot(-74 + 148 * i / 7, -16 - 34 * Math.cos(i / 7 * TAU * 1.5), 7, '#ffd24a'); rrect(-30, 44, 60, 16, 3, '#33434b'); rrect(-58, 60, 116, 12, 4, '#22343d'); }], [A`أربع سعات`, A`متى نضربها؟`, A`لا ينفصل!`, A`لغز جنيف`, A`نقيس أحدهما`, A`لغز الحاسوب`, A`الاختبار`]); };
export const scenes = [{ n: 'road', from: '015', f: way }];
