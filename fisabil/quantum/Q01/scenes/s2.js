// s2.js: section 2, the qubit state in symbols (lines 201-208, 9201/9204/9207). A thing with two answers = the quantum bit
// (qubit); answers 0,1 as Dirac kets; state |psi> = alpha|0> + beta|1> with alpha,beta complex amplitudes; both nonzero =
// superposition; |alpha|^2 + |beta|^2 = 1 (a unit vector); the Born rule P(answer) = |amplitude|^2 (squared arrow length).
import * as B from 'board'; import { K, M, A, put, line, arrow, dot, ring, alpha, lerp, cl, ss, io, TAU, PI, num, rrect } from 'board';
import { page, wr, fade, pop, term, linT, w, right, probBar, PH, A0, A1, DETC } from './kit.js';

// the two basis kets, big and colour-coded
const kets = (a, y = 420) => { if (a <= 0) return; alpha(a, () => { put(M`|0\rangle`, 1700, y, 150, { al: 'r', c: A0 }); put(M`|1\rangle`, 1180, y, 150, { al: 'r', c: A1 }); }); };

// ---- 201, 9201: a thing with two answers = the quantum bit ----
const qubit = () => {
  page(2, A`نريد: كتابة الحالة`);
  wr(A`جسمٌ له جوابان`, 1850, 250, 92, '201', 'w1', { c: K.w });
  kets(fade('201', 'w8'));
  term(A`البتّ الكمّيّ`, M`\mathrm{Qubit}`, 1850, 760, 96, '201', 'w6', { f2: 0, id2: '9201', c: PH });
};

// ---- 202-203: the kets, then the state as a mix with two amplitudes ----
const state = () => {
  page(2, A`نريد: كتابة الحالة`); kets(fade('202', 'w9', .4), 330);
  const h = fade('203', 'w3'); if (h > 0) alpha(h, () => put(M`|\psi\rangle=\alpha|0\rangle+\beta|1\rangle`, 960, 620, 130, { al: 'c', c: K.w }));
  // name each symbol under the formula
  const g = fade('203', 'w11'); if (g > 0) alpha(g, () => {
    put(M`\psi`, 700, 820, 64, { al: 'c', c: K.w }); put(A`الحالة`, 700, 900, 50, { al: 'c', c: K.s });
    put(M`\alpha`, 980, 820, 64, { al: 'c', c: A0 }); put(M`\beta`, 1100, 820, 64, { al: 'c', c: A1 }); put(A`سعتا الاحتمال`, 1040, 900, 50, { al: 'c', c: K.s });
    put(M`0,\,1`, 1340, 820, 56, { al: 'c', c: K.w }); put(A`الجوابان`, 1340, 900, 50, { al: 'c', c: K.s });
  });
};

// ---- 204, 9204: both amplitudes nonzero = superposition ----
const sup = () => {
  page(2, A`نريد: كتابة الحالة`);
  alpha(.5, () => put(M`|\psi\rangle=\alpha|0\rangle+\beta|1\rangle`, 960, 330, 110, { al: 'c', c: K.w }));
  wr(A`كلاهما غير صفر`, 1850, 560, 88, '204', 'w1', { c: K.w });
  term(A`التراكب`, M`\mathrm{Superposition}`, 1850, 760, 100, '204', 'w3', { f2: 0, id2: '9204', c: K.y });
};

// ---- 205: normalization -> the state is a unit-length vector ----
const norm = () => {
  page(2, A`نريد: كتابة الحالة`);
  const h = fade('205', 'w7'); if (h > 0) alpha(h, () => put(M`|\alpha|^2+|\beta|^2=1`, 960, 420, 150, { al: 'c', c: K.y }));
  wr(A`الفوتون في مكانٍ ما`, 1850, 250, 76, '205', 'w1', { c: K.s });
  const g = fade('205', 'w14'); if (g > 0) alpha(g, () => { const ox = 760, oy = 760; ring(ox, oy, 180, { c: '#2b3e47', w: 2, a: .7 }); arrow(ox, oy, ox + 180 * Math.cos(PI / 5), oy - 180 * Math.sin(PI / 5), { c: K.w, w: 8, h: 20 }); put(A`متّجه طوله واحد`, ox + 520, oy - 40, 64, { al: 'r', c: K.w }); });
};

// ---- 206-207, 9207: the Born rule -- probability = squared amplitude ----
const born = () => {
  page(2, A`نريد: كتابة الحالة`);
  const h = fade('206', 'w1', .25);
  alpha(h, () => { put(M`P(0)=|\alpha|^2`, 1760, 300, 92, { al: 'r', c: A0 }); });
  const g = fade('206', 'w9'); if (g > 0) alpha(g, () => put(M`P(1)=|\beta|^2`, 1760, 440, 92, { al: 'r', c: A1 }));
  // two probability bars, |alpha|^2 and |beta|^2 (a representative split 0.7 / 0.3)
  const b = fade('207', 'w1'); if (b > 0) { probBar(560, 820, 150, 380, .7, { a: b, c: A0, cap: M`|\alpha|^2` }); probBar(820, 820, 150, 380, .3, { a: b, c: A1, cap: M`|\beta|^2` }); }
  term(A`قاعدة بورن`, M`\mathrm{Born\ rule}`, 1760, 640, 88, '207', 'w1', { f2: 0, id2: '9207', c: K.y });
};

// ---- 208: amplitude is complex and can cancel; probability only after squaring ----
const reflect = () => {
  page(2, null);
  alpha(.5, () => put(M`P(k)=|\langle k|\psi\rangle|^2`, 960, 300, 120, { al: 'c', c: K.w }));
  wr(A`السعة عددٌ مُركّب`, 1850, 540, 84, '208', 'w3', { c: A0 });
  wr(A`يُلغي غيره أحيانًا`, 1850, 660, 84, '208', 'w6', { c: K.r });
  wr(A`والاحتمال بعد التربيع`, 1850, 820, 84, '208', 'w11', { c: K.y });
};

export const s2 = [{ n: 'qubit', from: '201', f: qubit }, { n: 'state', from: '202', f: state }, { n: 'sup', from: '204', f: sup }, { n: 'norm', from: '205', f: norm }, { n: 'born', from: '206', f: born }, { n: 'reflect', from: '208', f: reflect }];
