// s0.js: lines 001-006: two layers turned against each other, a plateau at two thirds without a field, what the field used to do, the name, the five steps
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, cl, lerp, line, arrow, dot, ring, poly, alpha, TAU, PI, num, group, rrect, clip } from 'board';
import { card } from 'card'; import { SIM, view, page, wr, pop, fade, road, cross, tick, linT, w, src, mid, el, plot, RIMS, hol, sheets, texture, cells, third, bars, plateau, HO, UPL, LOWL, FX, TC, SC } from './kit.js';
const P0 = () => page(9, null);
// ---- 001: two layers, one turned ----
const layers = () => {
  P0(); const a = fade('001', 'w13', .6), g = 6 * PI / 180 * ss(0, 1, linT(w('001', 24), w('001', 29))), up = 1 - ss(0, 1, linT(w('001', 20), w('001', 24))); if (up > .01) { sheets(560 - 60 * 0, 640, 330, 34, 0, { a, p: 0 }); alpha(a * fade('001', 'w13', .8), () => { const G = B.g; G.save(); G.beginPath(); G.rect(0, 0, 1920, 1080); G.clip(); sheets(560 + 90 * up, 640 - 170 * up, 330, 34, 0, { p: 1, a: .92 }); G.restore(); }); } else sheets(560, 640, 330, 34, g, { a });
  num('2023', 1850, 250, 120, { al: 'r', a: fade('001', 'w4', .5) }); card('parT', 1430, 440, 780, fade('001', 'w7', .6), {}); src(M`\mathrm{University\ of\ Washington}`, 1430, 640, fade('001', 'w10', .6), 46); wr(A`طبقتان من`, 1850, 790, 76, '001', 'w13', {}); wr(M`\mathrm{MoTe_{2}}`, 1510, 790, 88, '001', 'w17', { al: 'r', c: K.c }); wr(M`<4^{\circ}`, 1850, 960, 130, '001', 'w25', { al: 'r', c: K.y });
};
// ---- 002: the plateau ----
const hall = () => {
  P0(); const a = fade('002', -.03, .4), u = linT(w('002', 3), w('002', 7)); plateau(190, 270, 820, 610, u, { a }); put(M`\rho_{xy}\;[h/e^{2}]`, 190, 240, 62, { al: 'l', c: K.s, a }); put(M`\nu=\tfrac{2}{3}`, 640, 985, 66, { al: 'c', c: K.y, a: fade('002', 'w5', .5) }); put(A`رسم مبسّط`, 1010, 960, 48, { al: 'r', c: K.s, a });
  wr(M`\rho_{xy}=\dfrac{3}{2}\,\dfrac{h}{e^{2}}`, 1850, 330, 96, '002', 'w7', { al: 'r' }); wr(M`\sigma_{xy}=\Y{\dfrac{2}{3}}\,\dfrac{e^{2}}{h}`, 1850, 570, 96, '002', 'w16', { al: 'r' }); wr(M`B=0`, 1850, 830, 190, '002', 'w22', { al: 'r', c: K.r }); wr(A`لا مجال مغناطيسيًّا!`, 1850, 980, 80, '002', 'w23', {});
};
// ---- 003: the three jobs of the field ----
const jobs = () => {
  P0(); const Y = [420, 620, 820], c = ['w16', 'w24', 'w27']; wr(A`عمل المجال في سائل الثلث`, 1850, 200, 80, '003', 'w16', { c: K.y }); wr(M`B\gtrsim 10\ \mathrm{T}`, 140, 200, 92, '003', 'w10', { al: 'l', c: K.p });
  const T = [A`طاقة واحدة للمقاعد`, A`عدد المقاعد`, A`اتّجاه واحد على الحافّة`]; Y.forEach((y, i) => { num(String(i + 1), 1850, y, 84, { al: 'r', c: K.s, a: fade('003', c[i], .4) }); wr(T[i], 1740, y, 78, '003', c[i], {}); });
  alpha(fade('003', 'w16', .5), () => { for (let i = 0; i < 7; i++) line([[180 + i * 90, 395], [245 + i * 90, 395]], { c: K.c, w: 10 }); }); alpha(fade('003', 'w24', .5), () => { for (let i = 0; i < 7; i++) { ring(212 + i * 90, 592, 34, { c: K.p, w: 6 }); dot(212 + i * 90, 592, 9, K.p); } }); alpha(fade('003', 'w27', .5), () => { rrect(180, 735, 600, 130, 20, '#17384a', { s: K.g, w: 7 }); const P = 2 * (600 + 130); for (let i = 0; i < 6; i++) { let s = ((B.T * 130 + i * P / 6) % P); const p = s < 600 ? [180 + s, 735] : s < 730 ? [780, 735 + s - 600] : s < 1330 ? [780 - s + 730, 865] : [180, 865 - s + 1330]; el(p[0], p[1], 15); } });
  wr(A`مقعد = حالة {m|\mathrm{(quantum\ state)}}`, 880, 480, 50, '003', 'w20', { c: K.s }); wr(A`فمن يقوم بهذا هنا؟`, 960, 1010, 96, '003', 'w33', { al: 'c', c: K.y });
};
// ---- 004: a full band and a band with one third empty ----
const full = () => {
  P0(); const two = on('004', 'w19'), Q = (X, f, id, c) => { alpha(fade('004', c, .5), () => { rrect(X - 330, 400, 660, 250, 20, '#17384a', { s: RIMS, w: 5 }); for (let i = 0; i < 9; i++) for (let j = 0; j < 3; j++) { const x = X - 280 + i * 70, y = 455 + j * 70; ring(x, y, 24, { c: '#5d8ea1', w: 5 }); if (f((i + 2 * j) % 3)) hol(x, y, 23); } }); };
  Q(1440, () => true, 0, 'w7'); Q(480, k => k < 2, 0, 'w20'); wr(A`المحاضرة 18`, 1440, 300, 72, '004', 'w7', { al: 'c', c: K.s }); wr(A`النطاق ممتلئ`, 1440, 760, 78, '004', 'w15', { al: 'c' }); wr(M`1`, 1440, 930, 150, '004', 'w12', { al: 'c', c: K.y }); wr(A`هنا`, 480, 300, 72, '004', 'w20', { al: 'c', c: K.s }); wr(A`ثلث المقاعد فارغ`, 480, 760, 78, '004', 'w21', { al: 'c' }); wr(M`\tfrac{2}{3}`, 480, 930, 150, '004', 'w22', { al: 'c', c: K.y }); wr(A`للتنافر دور`, 960, 1010, 84, '004', 'w24', { al: 'c', c: K.r });
};
// ---- 005: the name, word by word ----
const name = () => { P0(); wr(A`تأثير هول`, 1850, 330, 130, '005', 'w9', { c: K.c }); wr(A`الكمّيّ`, 1850, 500, 110, '005', 'w11', {}); wr(A`الشاذّ: بلا مجال`, 1850, 670, 110, '005', 'w12', { c: K.r }); wr(A`الكسريّ: للتنافر دور`, 1850, 840, 110, '005', 'w13', { c: K.y }); wr(M`\mathrm{fractional\ quantum\ anomalous\ Hall\ effect}`, 960, 1000, 74, '9005', 0, { al: 'c', c: K.c }); plateau(150, 280, 640, 500, 1, { a: fade('005', -.03, .4) }); };
// ---- 006: the five steps ----
const path = () => { page(9, null); road('006', A`الطريق خمس خطوات`, ['w5', 'w12', 'w19', 'w29', 'w36'], [
  () => { texture(view(0, 0, 175, 0, .95, 0), { n: 5, L: .1 }); }, () => { line(Array.from({ length: 40 }, (_, i) => [-85 + 170 * i / 39, 40 - 8 * Math.cos(i * .4)]), { c: '#1f6f9c', w: 10 }); line(Array.from({ length: 40 }, (_, i) => [-85 + 170 * i / 39, -30 - 24 * Math.cos(i * .16)]), { c: '#8a6a4c', w: 8 }); }, () => { cells(0, 0, 46, 4, 3, { f: (i, j) => (i + j) % 2, c: '#1f6f9c' }); }, () => { line([[-80, 60], [-80, -70]], { c: '#22303a', w: 6 }); line([[-80, 60], [85, 60]], { c: '#22303a', w: 6 }); line([[-80, 20], [80, -60]], { c: '#c4470f', w: 10 }); }, () => { mid(M`?`, 0, -4, 150, { c: '#b2402f' }); }],
  [A`بديل المجال`, A`نطاق مثاليّ`, A`الحشد`, A`المختبر`, A`ما لم يُفهم بعد`]); };
export const s0 = [{ n: 'layers', from: '001', f: layers }, { n: 'hall', from: '002', f: hall }, { n: 'jobs', from: '003', f: jobs }, { n: 'full', from: '004', f: full }, { n: 'name', from: '005', f: name }, { n: 'path', from: '006', f: path }];
