// s0.js: lines 001-008: a thin crystal in a cold refrigerator, a plateau without a field, Haldane's toy on the table, the magnet lives and the plateau is lost, two questions, the five steps
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, cl, lerp, line, arrow, dot, ring, poly, alpha, TAU, PI, num, group, rrect, clip } from 'board';
import { SIM, page, wr, pop, fade, road, cross, linT, w, since, src, view, card, glow, electron, tower, slab, coneF, leakage, fridge, ladder, dial, twoHalves, spinDot, body, wires, lane, run, FLOOR, ROOF, J_, POS, NEG, UPB, DNB, UPA } from './kit.js';
const COIL = '#d8894a', FLD = K.p;
// a magnet coil round a gap, seen from the side; f = strength of its field
export const magnet = (x, y, s, f, o = {}) => group(x, y, s, () => { for (const k of [-1, 1]) for (let i = 0; i < 4; i++) { const yy = k * (92 + i * 44); rrect(-150, yy - 18, 300, 36, 17, '#7a4a22'); rrect(-150, yy - 18, 300, 24, 12, COIL); } if (f > 0) for (let i = -2; i <= 2; i++) arrow(i * 54, 262, i * 54, -262, { c: FLD, w: 9, h: 30, a: f * (.7 + .2 * Math.sin(B.T * 2 + i)) }); if (o.film !== 0) { rrect(-190, -9, 380, 18, 5, '#5cc8ea'); } });
// ---- 001: Beijing ----
const beijing = () => {
  const t = B.T, a = fade('001', .01, .6); page(9, null); alpha(a, () => fridge(420, 210, 1.36)); wr(A`بكين {m|2013}`, 1850, 230, 110, '001', 'w1', { c: K.y });
  const h = fade('001', 'w10', .6); if (h > 0) alpha(h, () => { const g = B.g, G = g.createRadialGradient(1000, 560, 20, 1040, 600, 210); G.addColorStop(0, '#a8744a'); G.addColorStop(1, '#4e2f1a'); g.fillStyle = G; g.beginPath(); g.arc(1040, 600, 200, 0, TAU); g.fill(); for (let i = 1; i < 5; i++) ring(1040, 600, 200 - i * 34, { c: 'rgba(30,16,8,.35)', w: 4 }); put(A`شعرة`, 1040, 866, 64, { al: 'c', c: '#e0b48c' }); });
  const p = q('001', 'w13', .7); if (p > 0) { line([[770, 430], [770, 770]], { c: '#5cc8ea', w: 3, p }); put(A`الغشاء`, 770, 866, 64, { al: 'c', c: '#5cc8ea', a: p }); put(A`مكبّرًا`, 770, 936, 48, { al: 'c', c: K.s, a: p }); }
  wr(A`غشاء رقيق من بلّورة`, 1850, 360, 76, '001', 'w5', {}); wr(M`\mathrm{thin\ film}`, 1845, 450, 62, '001', 'w5', { al: 'r', c: K.c }); wr(A`أرقّ من الشعرة {m|10^4} مرّة`, 1850, 580, 76, '001', 'w10', { c: '#5cc8ea' }); wr(A`أبرد من الفضاء {m|90} مرّة`, 1850, 720, 76, '001', 'w18', {}); wr(M`\frac{2.7}{90}=0.03\;\mathrm{K}`, 1845, 890, 92, '001', 'w21', { al: 'r', c: K.c });
};
// ---- 002-003: no field, and Klitzing's number ----
const zero = () => {
  const t = B.T, two = on('003', -.02), off = 1 - ss(w('002', 1), w('002', 4), t), v = ss(w('002', 8), w('002', 14) + .3, t); page(9, null);
  if (!two) { magnet(430, 560, 1.12, off); wr(A`المجال: صفر`, 430, 1010, 80, '002', 'w4', { al: 'c', c: FLD }); dial(1240, 470, 560, A`مقاومة هول`, String(Math.round(25800 * v / 100) * 100), { c: K.y, z: 150, h: 230, a: fade('002', 'w8', .4), unit: M`\Omega`, uz: 96 }); wr(M`\Y{\frac{h}{e^2}}=25\,800\;\Omega`, 1240, 830, 128, '002', 'w15', { al: 'c' }); wr(A`مقاومة كليتسنغ`, 1240, 1010, 66, '002', 'w17', { al: 'c', c: K.s }); return; }
  // the first of the two on the right
  const a = fade('003', 'w4', .5), b = fade('003', 'w16', .5); wr(M`\Y{\frac{h}{e^2}}`, 960, 590, 150, '003', 'w1', { al: 'c' }); alpha(a, () => { magnet(1420, 560, .98, 1); put(A`المحاضرة {m|11}`, 1420, 240, 72, { al: 'c' }); }); wr(M`18\;\mathrm{T}`, 1420, 960, 130, '003', 'w13', { al: 'c', c: FLD }); if (b > 0) alpha(b, () => { magnet(500, 560, .98, 0); put(A`بكين`, 500, 240, 72, { al: 'c' }); }); const z = pop('003', 'w17', .5); if (z > 0) num('0', 500, 975, 190 * Math.min(1.06, z), { al: 'c', c: K.y });
};
// ---- 004: Haldane's toy, and the name ----
const toy = () => {
  const t = B.T, a = fade('004', .02, .5), b = fade('004', 'w13', .6), u = ss(w('004', 18) - .5, w('004', 18), t); page(9, null); if (a > 0 && u < 1) alpha(1 - u, () => { card('hald', 1380, 420, 860, a, { rot: 0, sweep: q('004', 'w5', 1) }); src(M`\mathrm{Haldane,\ Phys.\ Rev.\ Lett.\ 61,\ 2015\ (1988)}`, 1380, 650, a, 40); }); if (u < 1) alpha(1 - u, () => { wr(A`لعبة على ورقة`, 1380, 830, 92, '004', 'w10', { al: 'c' }); });
  if (b > 0) alpha(b, () => { rrect(80, 820, 760, 36, 8, '#7a5b38'); rrect(140, 856, 30, 170, 4, '#5e452a'); rrect(750, 856, 30, 170, 4, '#5e452a'); body(230, 610, 460, 190, { c: UPB }); wires(230, 610, 460, 190, { names: 0, L: 44 }); run(lane(230, 610, 460, 190, 26), 7, -t * .11, 17, { back: 1 }); line([[160, 520], [340, 520], [340, 420], [540, 420]], { c: K.y, w: 13, p: q('004', 'w14', 1) }); });
  if (u > 0) { wr(A`تأثير هول الكمّيّ الشاذّ`, 1850, 300, 128, '004', 'w19', { c: K.y }); wr(M`\text{The quantum anomalous Hall effect}`, 1845, 470, 78, '9004', 0, { al: 'r', c: K.c }); }
};
// ---- 005-006: the magnet lives, the plateau is lost ----
const lost = () => {
  const t = B.T, two = on('006', -.02), L = ladder(330, 190, 980, -2, 2); page(9, null); L.draw(); [[.01, M`0.01`], [.1, M`0.1`], [1, M`1`], [10, M`10`], [100, M`100`]].forEach(([v, m]) => put(m, 270, L.y(v) + 18, 56, { al: 'r', c: K.s })); put(M`\mathrm{K}`, 330, 140, 60, { al: 'c', c: K.s });
  const p = ss(w('005', 8), w('005', 11) + .4, t), g = ss(w('005', 19), w('005', 25) + .3, t); if (p > 0) { const y = L.y(lerp(.01, 15, p ** 4)); rrect(306, y, 48, L.y(.01) - y + 16, 20, J_, { a: .8 }); } if (g > 0) { const y = L.y(.03); rrect(306, y, 48, L.y(.01) - y + 16, 20, K.y); line([[356, y], [640, y]], { c: K.y, w: 6, p: g }); put(M`0.03`, 660, y + 24, 80, { al: 'l', c: K.y, a: g }); put(A`الهضبة كاملة`, 1240, y + 24, 72, { al: 'r', c: K.y, a: g }); }
  if (p > 0) { const y = L.y(15); line([[356, y], [640, y]], { c: J_, w: 6, p }); put(M`15`, 660, y + 24, 80, { al: 'l', c: J_, a: p }); put(A`المغنطة باقية`, 1240, y + 24, 72, { al: 'r', c: J_, a: p }); }
  const r = q('005', 'w28', .8); if (r > 0) { arrow(560, L.y(15) + 26, 560, L.y(.03) - 20, { c: K.w, w: 9, h: 34, p: r }); } if (!two) { wr(A`مغنطة باقية`, 1850, 300, 84, '005', 'w8', { c: J_ }); wr(A`وهضبة تضيع`, 1850, 440, 84, '005', 'w16', { c: K.y }); const z = pop('005', 'w29', .5); if (z > 0) put(M`\times\,500`, 1850, 700, 170 * Math.min(1.05, z), { al: 'r' }); wr(A`أبرد`, 1850, 850, 84, '005', 'w28', { c: '#5cc8ea' }); return; }
  wr(A`لماذا تضيع الهضبة؟`, 1850, 300, 92, '006', 'w1', {}); const T = since('006', 'w7'); if (on('006', 'w7')) { const x = Math.min(1660, 1360 + 150 * T); leakage(x, 1000, 1.5, { dir: 1, sack: M`\Y{\frac{h}{e^2}}` }); } wr(A`والمغنطة باقية!`, 1850, 470, 92, '006', 'w7', { c: LEAKC });
}, LEAKC = K.o;
// ---- 007: two questions ----
const ask = () => {
  const t = B.T, a = fade('007', 'w4', .5), b = fade('007', 'w9', .5); page(9, null); wr(A`سؤالا اليوم`, 1850, 210, 104, '007', 'w1', { c: K.y });
  if (a > 0) alpha(a, () => { magnet(270, 440, .55, 0, { film: 1 }); cross(270, 440, 190, q('007', 'w7', .7)); num('1', 1830, 460, 100, { al: 'c', c: K.s }); }); wr(A`كيف صنعوا هضبة بلا مجال؟`, 1740, 460, 100, '007', 'w4', {}); if (b > 0) alpha(b, () => { leakage(270, 940, 1.1, { go: .5, sack: M`\Y{\frac{h}{e^2}}` }); num('2', 1830, 850, 100, { al: 'c', c: K.s }); }); wr(A`ولماذا تضيع حين تسخن؟`, 1740, 850, 100, '007', 'w9', { c: K.o });
};
// ---- 008: the road ----
const way = () => { page(9, null); const t = B.T; road('008', A`الطريق خمس خطوات`, ['w4', 'w12', 'w16', 'w22', 'w25'], [
  () => coneF(0, 4, 74, 66, 1), () => { put(M`\tfrac{1}{2}+\tfrac{1}{2}`, 0, 26, 88, { al: 'c', c: '#8a5a00' }); }, () => leakage(0, 78, .56, { go: .6 }), () => { group(0, 0, .5, () => twoHalves(-200, -110, 400, 220, { dots: 0 })); }, () => { body(-84, -34, 168, 68, { c: UPB, r: 6 }); wires(-84, -34, 168, 68, { names: 0, L: 26 }); }], [A`مخروط وحيد`, A`نصف ونصف`, A`التسرّب`, A`الانقلاب`, A`المختبرات`]); };
export const s0 = [{ n: 'beijing', from: '001', f: beijing }, { n: 'zero', from: '002', f: zero }, { n: 'toy', from: '004', f: toy }, { n: 'lost', from: '005', f: lost }, { n: 'ask', from: '007', f: ask }, { n: 'way', from: '008', f: way }];
