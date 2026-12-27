// s0.js: section 0, the puzzle (lines 001-007, 9006). One photon at a beam splitter goes one way (50/50); but with two
// splitters it leaves the same port every time, as if it took both arms; block one arm and 50/50 returns. Name the device, then ask the question.
import * as B from 'board'; import { K, M, A, put, line, arrow, dot, ring, alpha, lerp, cl, ss, io, TAU, PI, num, rrect, group } from 'board';
import { page, wr, fade, pop, term, idea, linT, w, src, MZ, route, along, splitter, mirror, det, photon, PH, PATHC, DETC } from './kit.js';

// a little source of single photons on the left
const source = (a) => { const [x, y] = MZ.S; if (a <= 0) return; alpha(a, () => { rrect(x - 78, y - 34, 70, 68, 8, '#20323b', { s: '#61808e', w: 4 }); dot(x - 43, y, 12, PH, { glow: 2.2 }); }); };
const pipe = (pts, a) => { if (a > 0) line(pts, { c: PATHC, w: 6, a }); };

// ---- 001-002: one splitter, the photon goes one way (50/50) ----
const one = () => {
  const aAll = fade('001', 'w11', .8); page(0, A`نريد: فهمَ اللغز`);
  const Dt = MZ.M1, Dr = MZ.M2;          // with one splitter the two arm-ends are detectors
  source(aAll); pipe([MZ.S, MZ.B1], aAll); pipe([MZ.B1, Dt], aAll); pipe([MZ.B1, Dr], aAll); splitter(MZ.B1[0], MZ.B1[1], '/', { a: aAll });
  const toBS = io(linT(w('001', 11), w('001', 15))), goT = io(linT(w('002', 7), w('002', 13)));
  det(Dt[0], Dt[1], [-1, 0], { a: aAll, lit: goT >= .99 ? 1 : 0 }); det(Dr[0], Dr[1], [0, -1], { a: aAll });
  if (toBS < 1) photon(...along([MZ.S, MZ.B1], toBS)); else if (goT > 0) photon(...along([MZ.B1, Dt], goT));
  wr(A`فوتون واحد`, 1850, 300, 96, '001', 'w12', { c: PH }); wr(A`لا ينقسم`, 1850, 440, 96, '002', 'w3', { c: K.w });
  const h = fade('002', 'w14'); if (h > 0) alpha(h, () => { put(A`نصفه هنا`, 1850, 620, 68, { al: 'r', c: K.s }); put(A`ونصفه هناك`, 1850, 720, 68, { al: 'r', c: K.s }); put(M`\tfrac{1}{2}\;/\;\tfrac{1}{2}`, 1850, 880, 120, { al: 'r', c: K.y }); });
};

// ---- 003-005: two splitters -> one fixed port; block an arm -> 50/50 ----
const loop = (a, block) => {
  pipe([MZ.S, MZ.B1], a); pipe([MZ.B1, MZ.M1], a); pipe([MZ.M1, MZ.B2], a); pipe([MZ.B1, MZ.M2], block ? a * .25 : a); pipe([MZ.M2, MZ.B2], block ? a * .25 : a); pipe([MZ.B2, MZ.D0], a); pipe([MZ.B2, MZ.D1], a);
  source(a); splitter(MZ.B1[0], MZ.B1[1], '/', { a }); mirror(MZ.M1[0], MZ.M1[1], '/', { a }); mirror(MZ.M2[0], MZ.M2[1], '\\', { a }); splitter(MZ.B2[0], MZ.B2[1], '\\', { a });
  if (block) { const m = along([MZ.B1, MZ.M2], .5); alpha(a, () => { line([[m[0] - 26, m[1] - 26], [m[0] + 26, m[1] + 26]], { c: K.r, w: 9 }); line([[m[0] + 26, m[1] - 26], [m[0] - 26, m[1] + 26]], { c: K.r, w: 9 }); }); }
};
const two = () => {
  const two2 = fade('004', 'w4'); page(0, A`نريد: فهمَ اللغز`); loop(fade('003', 'w3', .8), 0);
  const u = io(linT(w('003', 5), w('003', 9))); if (u < 1) { const p = along([MZ.S, MZ.B1, MZ.M1, MZ.B2, MZ.D0], u); photon(p[0], p[1]); } // travels and leaves the top port
  det(MZ.D0[0], MZ.D0[1], [0, 1], { a: fade('003', 'w3', .8), lit: u >= .99 ? 1 : 0 }); det(MZ.D1[0], MZ.D1[1], [-1, 0], { a: fade('003', 'w3', .8) });
  wr(A`مُقسِّمان متتاليان`, 1850, 300, 84, '003', 'w5', { c: K.w }); wr(A`المخرج نفسه في كلّ مرّة`, 1850, 470, 80, '003', 'w13', { c: DETC });
  if (two2 > 0) wr(A`كأنّه سلك الطريقين معًا`, 960, 930, 84, '004', 'w4', { al: 'c', c: K.y });
};
const block = () => {
  page(0, A`نريد: فهمَ اللغز`); loop(1, 1);
  const u = io(linT(w('005', 2), w('005', 7))), lit = u >= .99 ? (Math.floor(B.T * 1.6) % 2 ? 'D0' : 'D1') : 0;
  if (u < 1) { const p = along([MZ.S, MZ.B1, MZ.M1, MZ.B2, MZ.D0], u); photon(p[0], p[1]); }
  det(MZ.D0[0], MZ.D0[1], [0, 1], { a: 1, lit: lit === 'D0' ? 1 : 0 }); det(MZ.D1[0], MZ.D1[1], [-1, 0], { a: 1, lit: lit === 'D1' ? 1 : 0 });
  wr(A`نسدّ أحد الطريقين`, 1850, 300, 84, '005', 'w2', { c: K.r }); wr(A`عاد النصف والنصف`, 1850, 470, 84, '005', 'w9', { c: K.y });
};

// ---- 006, 9006: the name of the device ----
const name = () => {
  page(0, A`نريد: فهمَ اللغز`); loop(1, 0);
  det(MZ.D0[0], MZ.D0[1], [0, 1], { a: 1 }); det(MZ.D1[0], MZ.D1[1], [-1, 0], { a: 1 });
  term(A`مقياس التداخل`, M`\mathrm{Mach\text{-}Zehnder}`, 1850, 360, 80, '006', 'w4', { f2: 0, id2: '9006' });
};

// ---- 007: the question ----
const puzzle = () => {
  page(0, null); const a = fade('007', 'w2', .8); alpha(a, () => { loop(.5, 0); }); det(MZ.D0[0], MZ.D0[1], [0, 1], { a: a * .5 }); det(MZ.D1[0], MZ.D1[1], [-1, 0], { a: a * .5 });
  wr(A`لغز اليوم`, 1850, 250, 110, '007', 'w1', { c: K.y });
  wr(A`جسمٌ واحد لا ينقسم`, 1850, 470, 76, '007', 'w6', {}); wr(A`يسلك طريقين في آن`, 1850, 610, 76, '007', 'w11', { c: PH }); wr(A`ثمّ نجده كاملًا في مكان واحد؟`, 1850, 760, 76, '007', 'w16', { c: K.w });
};

export const s0 = [{ n: 'one', from: '001', f: one }, { n: 'two', from: '003', f: two }, { n: 'block', from: '005', f: block }, { n: 'name', from: '006', f: name }, { n: 'puzzle', from: '007', f: puzzle }];
