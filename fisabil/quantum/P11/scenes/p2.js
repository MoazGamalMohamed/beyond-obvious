// p2.js: lines 201-208: problem 2: how many steps for an error of 1e-4, with the simple and with the symmetric order
import * as B from 'board'; import { K, M, A, put, on, at, ss, cl, lerp, line, arrow, dot, ring, rrect, alpha } from 'board';
import { fade, w, linT, pb, hold, gist, tx, fx, lab, axes, gbox, SIM, L0, PHI, TGT, BAD, GREY } from './kit.js';
const P = 2, XT = [[10, M`10`], [100, M`100`], [1e3, M`10^{3}`], [1e4, M`10^{4}`]], YT = [[1, M`1`], [1e-2, M`10^{-2}`], [1e-4, M`10^{-4}`], [1e-6, M`10^{-6}`]], S = SIM.steps.curve;
// error against the number of steps: points = the program, line = the rule 1/m or 1/m^2 from the point at 64
const plot = (o = {}) => { const Q = axes({ X: [3, 4e4], Y: [8e-7, 2], lx: 1, ly: 1, xs: XT, ys: YT, top: A`خطأ الحالة`, bot: A`عدد الخطوات {m|m}` }), sk = o.sk ?? 1, yk = o.yk ?? 1;
  alpha(o.goal ?? 1, () => { line([[230, Q.y(1e-4)], [910, Q.y(1e-4)]], { c: TGT, w: 6, dash: [18, 14] }); });
  const rule = (f, a, b, c, k) => { if (k <= 0) return; const e = Math.log10(a) + (Math.log10(b) - Math.log10(a)) * k; line([[Q.x(a), Q.y(f(a))], [Q.x(10 ** e), Q.y(f(10 ** e))]], { c, w: 6, a: .8 }); };
  rule(m => .0324 * 64 / m, 64, 20480, PHI, o.sr ?? 0); rule(m => 3.7e-4 * (64 / m) ** 2, 64, 123, L0, o.yr ?? 0);
  alpha(sk, () => S.simple.filter(r => r[0] <= (o.max ?? 64)).forEach(r => dot(Q.x(r[0]), Q.y(r[1]), r[0] === 64 ? 17 : 11, PHI))); alpha(yk, () => S.symmetric.filter(r => r[0] <= (o.max ?? 64) && r[1] > 1e-6).forEach(r => dot(Q.x(r[0]), Q.y(r[1]), r[0] === 64 ? 17 : 11, L0)));
  if (o.sr >= 1) ring(Q.x(20480), Q.y(1e-4), 26, { c: K.y, w: 7 }); if (o.yr >= 1) ring(Q.x(123), Q.y(1e-4), 26, { c: K.y, w: 7 });
  lab(A`البسيطة`, 690, Q.y(.05) - 70, 62, PHI, 'c', sk); lab(A`المتناظرة`, 400, Q.y(1.5e-5), 62, L0, 'c', yk); return Q; };
const know = () => { const b = on('202', -.05), id = b ? '202' : '201'; pb(P, b ? 1 : 0); plot(b ? { goal: fade(id, 'w5') } : { goal: 0, sk: fade(id, 'w12'), yk: fade(id, 'w19') });
  if (!b) { tx(A`{m|8} لفّات، {m|64} خطوة`, 340, id, 'w4', 92, K.y); tx(A`البسيطة:`, 550, id, 'w12', 100, PHI); fx(M`0.032`, 690, id, 'w14', 112); tx(A`المتناظرة:`, 860, id, 'w19', 100, L0); fx(M`0.00037`, 1000, id, 'w21', 112); }
  else { tx(A`نريد خطأ:`, 360, id, 'w1', 108); fx(M`\Gr{0.0001}`, 530, id, 'w5', 124); tx(A`كم خطوة`, 790, id, 'w9', 116, K.y, 1812); tx(A`في كلّ طريقة؟`, 960, id, 'w11', 104); hold('202', '203', 1165, 600, 92, { bg: 1 }); } };
const simple = () => { const b = on('204', -.05), id = b ? '204' : '203'; pb(P, 2); plot({ yk: .25, sr: b ? linT(w(id, 7), w(id, 14)) : 0, max: b ? 64 : 256 });
  if (!b) { tx(A`الخطأ {m|\sim} {m|1/m}`, 380, id, 'w9', 116); tx(A`ضعف الخطوات`, 680, id, 'w14', 104); tx(A`نصف الخطأ`, 870, id, 'w17', 112, PHI); }
  else { tx(A`أصغر {m|320} مرّة`, 350, id, 'w3', 104); fx(M`64\times320`, 600, id, 'w7', 120); fx(M`=\Y{20\,480}`, 830, id, 'w13', 124); } };
const sym = () => { const b = on('206', -.05), id = b ? '206' : '205'; pb(P, 2); plot({ sk: .25, yr: b ? linT(w(id, 8), w(id, 16)) : 0, max: b ? 64 : 256 });
  if (!b) { tx(A`الخطأ {m|\sim} {m|1/m^{2}}`, 380, id, 'w5', 116); tx(A`ضعف الخطوات`, 680, id, 'w11', 104); tx(A`ربع الخطأ`, 870, id, 'w14', 112, L0); }
  else { tx(A`أصغر {m|3.7} مرّة`, 350, id, 'w3', 104); fx(M`64\times\sqrt{3.7}`, 600, id, 'w8', 120); fx(M`=\Y{123}`, 830, id, 'w16', 130); } };
const XR = M`\tfrac12X`, ZZ = M`Z\!Z`, XX = M`X`;
const cost = () => { const id = '207', u = linT(w(id, 18), w(id, 19) + .3), y = 480; pb(P, 2); line([[70, y], [930, y]], { c: '#8fb0bd', w: 6 }); const bx = (x, m, c, wd = 100, a = 1) => alpha(a, () => { rrect(x - wd / 2, y - 80, wd, 160, 14, '#16303b', { s: c, w: 7 }); put(m, x, y + 24, m === XR ? 62 : 72, { al: 'c', c }); }); bx(140, XR, PHI, 116); bx(290, ZZ, L0, 130); bx(lerp(425, 498, u), XR, PHI, 116, 1 - u); bx(lerp(572, 499, u), XR, PHI, 116, 1 - u); bx(499, XX, K.y, 190, u); bx(707, ZZ, L0, 130); bx(860, XR, PHI, 116); lab(A`خطوة`, 290, 330, 76, K.s); lab(A`الخطوة التالية`, 707, 330, 70, K.s); if (on(id, 'w9')) alpha(1 - .6 * u, () => { arrow(425, 700, 425, 600, { c: K.y, w: 9, h: 32 }); arrow(572, 700, 572, 600, { c: K.y, w: 9, h: 32 }); }); lab(A`دوران واحد`, 499, 790, 88, K.y, 'c', u);
  tx(A`هل هي أكبر تكلفة؟`, 350, id, 'w2', 92); tx(A`لا، تقريبًا`, 530, id, 'w6', 112, TGT); tx(A`{m|8} بوّابات زائدة`, 800, id, 'w20', 104, K.y); tx(A`في الدارة كلّها`, 970, id, 'w23', 100); };
const sum = () => { gist(P, '208'); const id = '208'; plot({ sr: 1, yr: 1 }); tx(A`كيف يصغر الخطأ`, 480, id, 'w8', 100, K.w, 1812); tx(A`مع عدد الخطوات؟`, 640, id, 'w11', 96); tx(A`ترتيب أفضل:`, 850, id, 'w12', 104, L0); fx(M`20\,480\ \to\ \Y{123}`, 1010, id, 'w16', 104); };
export const scenes = [{ n: 'know2', from: '201', f: know }, { n: 'simple2', from: '203', f: simple }, { n: 'sym2', from: '205', f: sym }, { n: 'cost2', from: '207', f: cost }, { n: 'sum2', from: '208', f: sum }];
