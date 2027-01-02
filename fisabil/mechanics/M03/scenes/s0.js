// s0.js: lines 001-010: the double pendulum, six unknowns by Newton, two angles are enough, Lagrange's book of 1788, the puzzle of the angle, the road
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, group, num, rrect, TAU, PI } from 'board';
import { wr, pop, fade, page, road, TM, bl, cap, f1, veil, C1, C2, CF, CS, linT, w, angles, tension, ends, pen, pen2, mark, pivot, tip, BLO, BLC, wrap } from './kit.js';
import { shotTwin, W3, tail } from './twin3d.js'; import { shotBook } from './book3d.js'; import { p2 } from 'film/stage.js';
const mix = (a, b, u) => a.map((v, i) => lerp(v, b[i], u)), T0 = () => w('001', 9), HOLD = 1.28;                 // HOLD = the moment at which the picture stops for the question
const e2 = t => ends(angles(t))[1];
// ---- 001-003: the motion, then the unknowns ----
const open = () => {
  const t = B.T, s = Math.max(0, t - T0()) * .8, two = on('002', -.03), u = linT(0, at('002')); shotTwin(s, { cam: mix([3.0, 2.0, 5.2], [1.2, 2.3, 6.0], io(u)), look: [0, 2.15, 0], fov: 40 }); tail(s, e2, C2); veil(1, 760);
  cap(f1('001', 1) * (1 - f1('001', 3)), A`كرتان وقضيبان`, 1830, 980, 130); cap(f1('001', 3), A`بندول يتدلّى من بندول`, 1830, 980, 130, { c: K.y });
};
const forces = () => {
  const t = B.T, t0 = at('002') - T0(), s = t0 * .8 + (t - at('002')) * .22, S = shotTwin(s, { cam: [.9, 2.35, 6.0], look: [1.0, 2.1, 0], fov: 40 }), [r1, r2] = S.E; tail(s, e2, C2, 50); veil(1, 760); const three = on('003', -.03);
  const ar = (r, d, l, c, m, a) => { if (a <= 0) return; const P = p2(W3(...r)), Q = p2(W3(r[0] + d[0] * l, r[1] + d[1] * l)); alpha(a, () => { arrow(...P, ...Q, { c, w: 10, h: 30 }); if (m) cap(1, m, Q[0] + 16, Q[1] - 12, 62); }); }, h = f1('002', 11), v = f1('002', 13), f = f1('002', 18), u1 = [-r1[0], -r1[1]], d2 = [r1[0] - r2[0], r1[1] - r2[1]];
  if (!three) for (const r of [r1, r2]) { ar(r, [1, 0], .5, K.g, null, h); ar(r, [0, 1], .5, K.g, null, v); } const L = T => cl(Math.abs(T) * .11, .16, .9) * Math.sign(T); ar(r1, u1, L(S.T[0]), CF, null, f); ar(r2, d2, L(S.T[1]), CF, null, f);
  if (!three) { cap(f1('002', 10), A`{m|4} تسارعات`, 1830, 330, 110, { c: K.g }); cap(f1('002', 18), A`قوّتا شدّ`, 1830, 490, 110, { c: CF }); cap(f1('002', 5) * (1 - f1('002', 18)), A`طريقة نيوتن`, 1830, 980, 120, { c: K.y }); cap(f1('002', 20), A`لا نعرفهما`, 1830, 980, 120, { c: CF }); }
  else { cap(1, A`{m|4} تسارعات`, 1830, 330, 110, { c: K.g }); cap(1, A`قوّتا شدّ`, 1830, 490, 110, { c: CF }); cap(f1('003', 2), A`{m|6} مجاهيل`, 1830, 690, 150, { c: K.y }); cap(f1('003', 5), A`والشدّ يتغيّر كلّ لحظة`, 1830, 980, 110, { c: CF }); }
};
// ---- 004-005: the picture stops ----
const stop = () => {
  const t = B.T, S = shotTwin(HOLD, { cam: [.9, 2.35, 5.6], look: [1.0, 2.05, 0], fov: 40 }), an = on('005', -.03); veil(1, 760); if (!an) { cap(f1('004', 4), A`كم عددًا يكفي؟`, 1830, 980, 150, { c: K.y }); TM(1560, 560, at('004', 'e'), at('005')); const k = 1 - linT(at('004'), at('004') + .5); if (k > 0) { B.g.fillStyle = `rgba(255,255,255,${.5 * k})`; B.g.fillRect(0, 0, 1920, 1080); } }
  const an3 = (o, th, c, m, a) => { if (a <= 0) return; th = wrap(th); const V = W3(...o), n = 30, R = .34; alpha(a, () => { line([p2(V), p2([V[0], V[1] - .66, 0])], { c: K.w, w: 4, dash: [10, 9] }); line(Array.from({ length: n + 1 }, (_, i) => p2([V[0] + R * Math.sin(th * i / n), V[1] - R * Math.cos(th * i / n), 0])), { c, w: 9 }); const L = p2([V[0] + .52 * Math.sin(th / 2), V[1] - .52 * Math.cos(th / 2), 0]); cap(1, m, L[0], L[1] + 24, 84, { al: 'c' }); }); };
  const [a, b] = angles(HOLD); an3([0, 0], a, C1, M`\Gr{\theta_1}`, f1('005', 3)); an3(S.E[0], b, C2, M`\Cy{\theta_2}`, f1('005', 6)); if (an) { cap(f1('005', 1), A`عددان فقط!`, 1830, 370, 150, { c: K.y }); cap(f1('005', 11), A`فلماذا {m|6} مجاهيل؟`, 1830, 980, 130); }
};
// ---- 006-007: the book ----
const book = () => {
  const u = io(linT(at('006') - .3, at('008'))), two = on('007', -.03); shotBook({ cam: mix([-1.2, 2.5, 2.9], [.72, 2.6, 2.0], u), look: mix([0, 0, .1], [.62, .05, .32], u), fov: 36 }); veil(1, 600); const a = 1 - f1('006', 15), o = two ? 0 : 1; cap(f1('006', 2) * a * o, A`{m|1788}`, 1830, 960, 170, { c: K.y }); cap(f1('006', 8) * a * o, A`لاغرانج: الميكانيكا التحليليّة`, 1380, 950, 100); cap(f1('006', 15) * o, A`«لن تجدوا في هذا الكتاب رسمًا واحدًا»`, 1830, 960, 110, { c: K.y }); cap(f1('007', 1), A`لا رسوم للقوى`, 1830, 870, 104); cap(f1('007', 5), A`طريقة واحدة لكلّ المسائل`, 1830, 1020, 120, { c: K.y });
};
// ---- 008: the puzzle ----
const puzzle = () => {
  const t = B.T; page(-1, A`هل تعرف المعادلة الفرق؟`); wr(M`\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot{y}}=\frac{\partial L}{\partial y}`, 960, 370, 125, '008', 'w4', { al: 'c' });
  alpha(fade('008', 'w8'), () => { const X = 1500, y0 = 930, y = y0 - 190 - 130 * Math.sin(t * 1.3); line([[X - 210, y0], [X + 210, y0]], { c: '#8ea3ae', w: 9 }); bl(X, y, 36); arrow(X + 90, y0, X + 90, y, { c: K.y, w: 8, h: 28 }); put(M`y`, X + 116, (y0 + y) / 2 + 20, 96, { c: K.y }); for (let i = 0; i < 9; i++) line([[X - 160, y0 - i * 42], [X - 130 + (i % 2 ? 0 : 14), y0 - i * 42]], { c: K.s, w: 4 }); put(A`بالأمتار`, X, 1035, 84, { al: 'c', c: K.s }); });
  alpha(fade('008', 'w12'), () => { const a = .75 * Math.sin(t * 1.6), x = 480, y = 560; mark(x, y, 130, a, M`\Gr{\theta}`); pen(x, y, 320, a); put(A`زاوية`, 480, 1035, 84, { al: 'c', c: K.g }); }); const z = pop('008', 'w15'); if (z > 0) group(960, 760, z, () => put(A`؟`, 0, 90, 300, { al: 'c', c: K.y }));
};
// ---- 009-010: the road ----
const I = [() => { num(4, -62, 24, 110, { al: 'c', c: '#22303a' }); arrow(-22, -6, 30, -6, { c: '#b2402f', w: 7, h: 20 }); num(2, 74, 24, 110, { al: 'c', c: '#2c8a4b' }); }, () => { for (let i = -2; i <= 2; i++) { line([[-90, i * 24], [90, i * 24 + 14 * Math.sin(i)]], { c: '#22303a', w: 4 }); line([[i * 38, -66], [i * 38 + 16 * Math.cos(i), 66]], { c: '#22303a', w: 4 }); } dot(6, 4, 15, '#b2402f'); }, () => { const a = .7 * Math.sin(B.T * 3); line([[0, -76], tip(0, -76, 120, a)], { c: '#22303a', w: 7 }); dot(...tip(0, -76, 120, a), 20, '#c4402f'); }, () => { const a = .7 * Math.sin(B.T * 3), b = 1.1 * Math.sin(B.T * 3 + .9), p = tip(0, -78, 66, a), r = tip(...p, 66, b); line([[0, -78], p, r], { c: '#22303a', w: 7 }); dot(...p, 15, '#c4402f'); dot(...r, 15, '#2f7f9f'); }, () => { rrect(-52, -70, 104, 134, 8, null, { s: '#22303a', w: 7 }); dot(0, -6, 15, '#c4402f'); arrow(82, -46, 82, 50, { c: '#b2402f', w: 7, h: 22 }); }];
const way = () => { B.board(); road('009', A`طريقنا اليوم`, ['w4', 'w9', ['010', 'w2'], ['010', 'w7'], ['010', 'w11']], I, [A`كم عددًا؟`, A`لا يهمّها`, A`البندول`, A`المزدوج`, A`المصعد`], (x, y, u) => bl(x, y - 42 - 70 * Math.abs(Math.sin(u * 46)), 40), '010'); };
export const scenes = [{ n: 'open', from: '001', f: open }, { n: 'forces', from: '002', f: forces }, { n: 'stop', from: '004', f: stop }, { n: 'book', from: '006', f: book }, { n: 'puzzle', from: '008', f: puzzle }, { n: 'road', from: '009', f: way }];
