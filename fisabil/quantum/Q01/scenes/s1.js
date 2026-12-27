// s1.js: section 1, amplitudes are arrows (lines 101-105, 9103). The "ignorance" guess is refuted; then the quantum
// rule: each path carries an amplitude = an arrow (length + direction); with no which-path record we ADD the two arrows
// first and square the length of the sum to get the probability. Two opposite arrows cancel -> one output goes dark.
import * as B from 'board'; import { K, M, A, put, line, arrow, dot, ring, alpha, lerp, cl, ss, io, TAU, PI, num, rrect } from 'board';
import { page, wr, fade, pop, term, linT, w, right, MZ, route, along, splitter, mirror, det, photon, phasor, probBar, PH, A0, A1, PATHC, DETC } from './kit.js';

// a faint copy of the apparatus (used while we argue about it)
const rig = (a, darkPort) => {
  if (a <= 0) return;
  const pipe = (p) => line(p, { c: PATHC, w: 6, a });
  pipe([MZ.S, MZ.B1]); pipe([MZ.B1, MZ.M1]); pipe([MZ.M1, MZ.B2]); pipe([MZ.B1, MZ.M2]); pipe([MZ.M2, MZ.B2]); pipe([MZ.B2, MZ.D0]); pipe([MZ.B2, MZ.D1]);
  splitter(MZ.B1[0], MZ.B1[1], '/', { a }); mirror(MZ.M1[0], MZ.M1[1], '/', { a }); mirror(MZ.M2[0], MZ.M2[1], '\\', { a }); splitter(MZ.B2[0], MZ.B2[1], '\\', { a });
  det(MZ.D0[0], MZ.D0[1], [0, 1], { a, lit: darkPort === 'D1' ? 1 : 0 }); det(MZ.D1[0], MZ.D1[1], [-1, 0], { a: darkPort === 'D0' ? a * .3 : a });
};

// two unit arrows a0 (cyan) and a1 (pink) added tip-to-tail; sum arrow in gold; returns the normalised |sum|^2 = cos^2(phi/2)
const addArrows = (ox, oy, L, phi, o = {}) => {
  const a = o.a ?? 1; if (a <= 0) return 0;
  const t1x = ox + L, t1y = oy, t2x = ox + L + L * Math.cos(phi), t2y = oy - L * Math.sin(phi);
  alpha(a, () => {
    ring(ox, oy, L, { c: '#2b3e47', w: 2, a: .6 });
    phasor(ox, oy, 0, L, { c: A0, w: 7 });                               // amplitude of path 0
    if (o.showA1 ?? 1) phasor(t1x, t1y, phi, L, { c: A1, w: 7 });        // amplitude of path 1, from the tip of a0
    if (o.sum ?? 1) arrow(ox, oy, t2x, t2y, { c: K.y, w: 9, h: 22 });    // their sum
    put(A`سعة الطريق ٠`, ox + L / 2, oy + 52, 38, { al: 'c', c: A0 });
    if ((o.showA1 ?? 1) && phi > .3 && phi < 2.6) put(A`سعة الطريق ١`, t1x + L / 2 * Math.cos(phi) + 24, t1y - L / 2 * Math.sin(phi), 38, { al: 'l', c: A1 });
    if ((o.sum ?? 1) && phi > .3 && phi < 2.8) put(A`المجموع`, (ox + t2x) / 2 - 20, (oy + t2y) / 2 - 36, 38, { al: 'r', c: K.y });
  });
  return Math.cos(phi / 2) ** 2;
};

// ---- 101-102: the objection (just ignorance of which path) and its refutation ----
const obj = () => {
  const a = fade('101', 'w2', .55); page(1, A`نريد: لماذا ليس جهلًا`); rig(a);
  const u = io(linT(w('101', 7), w('101', 12))); if (u < 1 && a > .5) { const p = along([MZ.S, MZ.B1, MZ.M1, MZ.B2], u); photon(p[0], p[1], { a: .8 }); }
  wr(A`قد يُقال: مجرّد جهل`, 1850, 300, 84, '101', 'w1', { c: K.s });
  wr(A`بالطريق المسلوك`, 1850, 420, 84, '101', 'w9', { c: K.s });
  const h = fade('102', 'w8'); if (h > 0) alpha(h, () => { put(A`لو كان جهلًا`, 1850, 620, 72, { al: 'r', c: K.w }); put(M`\Rightarrow\;\tfrac12\;/\;\tfrac12`, 1850, 760, 100, { al: 'r', c: K.r }); put(A`من المخرجين`, 1850, 880, 60, { al: 'r', c: K.s }); });
};

// ---- 103, 9103: an amplitude is an arrow (length + direction) ----
const arrowDef = () => {
  page(1, A`نريد: لماذا ليس جهلًا`);
  const ox = 760, oy = 620, L = io(linT(w('103', 11), w('103', 15))) * 300;
  const a = fade('103', 'w9', .2); alpha(a, () => { ring(ox, oy, 300, { c: '#2b3e47', w: 2, a: .6 }); phasor(ox, oy, PI / 6, L, { c: A0, w: 9, h: 22 }); });
  wr(A`لكلّ طريقٍ سهم`, 1760, 300, 88, '103', 'w8', { c: K.w });
  if (a > .6) { put(A`طول`, ox + 150, oy - 130, 54, { al: 'c', c: K.y }); put(A`اتّجاه`, ox + 300, oy - 10, 54, { al: 'c', c: K.o }); }
  term(A`السعة`, M`\mathrm{Amplitude}`, 1760, 520, 92, '103', 'w13', { f2: 0, id2: '9103', c: A0 });
};

// ---- 104: add the two arrows first, then square the length of the sum = probability ----
const addRule = () => {
  page(1, A`نريد: لماذا ليس جهلًا`);
  const P = addArrows(600, 620, 170, PI / 3, { a: fade('104', 'w8', .3) });                                        // two arrows at a visible angle
  const h = fade('104', 'w14'); if (h > 0) probBar(1360, 800, 150, 360, P, { a: h, c: K.y, cap: A`الاحتمال` });
  wr(A`نجمع السهمين أوّلًا`, 1850, 250, 80, '104', 'w7', { c: K.w });
  wr(A`ثمّ نُربّع طول المجموع`, 1850, 390, 80, '104', 'w11', { c: K.y });
};

// ---- 105: two opposite arrows cancel -> one output dark; this is what separates the quantum ----
const cancel = () => {
  page(1, A`نريد: لماذا ليس جهلًا`);
  const phi = io(linT(w('105', 1), w('105', 4))) * PI;                     // swing to opposite
  const P = addArrows(640, 600, 180, phi, { a: 1 });
  probBar(1360, 760, 150, 360, P, { a: 1, c: P < .02 ? K.r : K.y, cap: A`الاحتمال` });
  wr(A`سهمان متعاكسان`, 1850, 230, 80, '105', 'w1', { c: A1 });
  wr(A`يتلاشيان`, 1850, 360, 88, '105', 'w3', { c: K.r });
  const h = fade('105', 'w11'); if (h > 0) alpha(h, () => { put(A`هذا التلاشي`, 1850, 560, 68, { al: 'r', c: K.y }); put(A`يفصل الكمّ عن التقليديّ`, 1850, 680, 68, { al: 'r', c: K.w }); });
};

export const s1 = [{ n: 'obj', from: '101', f: obj }, { n: 'arrowDef', from: '103', f: arrowDef }, { n: 'addRule', from: '104', f: addRule }, { n: 'cancel', from: '105', f: cancel }];
