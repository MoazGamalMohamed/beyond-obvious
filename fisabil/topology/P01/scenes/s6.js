// s6.js: lines 601-614, problem 6: how many superfluid atoms a helium film holds at its jump, and the exponent one quarter
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, back, rrect, clip, n1 } from 'board';
import { pg, wr, pop, fade, term, tick, cross, hang, strikeG, think, answer, row, curl, plotBox, linT, w } from './kit.js';
const HE = '#5cc8ea', WALL = '#6f7f87';
// atoms of the film on the wall below; share = part of the film's atoms that is superfluid
const film = (X, Y, n, r, share, o = {}) => { for (let j = 0; j < 2; j++) for (let i = 0; i < n + 1; i++) dot(X + (i + (j % 2) * .5 - .25) * 2 * r, Y + r * 1.72 * (1 + j), r, WALL); const t = B.T; for (let i = 0; i < n; i++) { const s = ((i * 7) % 11) / 11 < share, x = X + i * 2 * r + (s && o.move ? 0 : 0); dot(x, Y, r * .94, s ? HE : '#33505d', { glow: s ? 1.5 : 0 }); } if (o.arrow) arrow(X + 2 * r, Y - r * 2.2, X + n * r * 1.7, Y - r * 2.2, { c: K.g, w: 9, h: 34, p: o.arrow }); };
// ---- 601: the question ----
const ask = () => {
  pg(1, 6, A`نريد: عدد ذرّات الجزء الفائق عند القفزة`); alpha(fade('601', 'w3'), () => film(140, 660, 12, 32, .6, { arrow: q('601', 'w3', 1.2) })); wr(A`غشاء هيليوم رقيق`, 500, 900, 90, '601', 'w3', { al: 'c', c: HE });
  const b = plotBox(1080, 330, 720, 500, [0, 1.6], [0, 1.2]), f = fade('601', 'w5'); alpha(f, () => { b.frame({ xt: [], yt: [] }); put(M`T`, 1800, 905, 78, { al: 'r' }); put(M`\Gr{\rho_s}`, 1105, 400, 84, {}); }); const p = q('601', 'w5', 1.4); line([...Array.from({ length: 41 }, (_, i) => { const T = i / 40 * 1.2; return [b.x(T), b.y(1 - .38 * (T / 1.2) ** 3)]; })], { c: K.g, w: 8, p }); if (p >= 1) { line([[b.x(1.2), b.y(.62)], [b.x(1.2), b.y(0)]], { c: K.r, w: 6, dash: [12, 10] }); line([[b.x(1.2), b.y(0)], [b.x(1.6), b.y(0)]], { c: K.g, w: 8 }); } wr(M`1.2\ \mathrm{K}`, b.x(1.2), 910, 72, '601', 'w8', { al: 'c', c: K.r }); const k = pop('601', 'w14', .5); if (k > 0) { ring(b.x(1.2), b.y(.62), 28 * k, { c: K.y, w: 6 }); put(M`\Y{?}`, b.x(1.2) + 66, b.y(.62) + 34, 120 * k, {}); }
  wr(A`كم ذرّة من الجزء الفائق في المتر المربّع؟`, 960, 1035, 92, '601', 'w14', { al: 'c', c: K.y });
};
// ---- 602-605: two ways to write the stiffness ----
const known = () => {
  const s5 = on('605', -.02); pg(s5 ? 1 : 0, 6, A`نريد: صلابة الغشاء بصيغتين`); const o = { x: 110, z: 88, tz: 76 }; row(312, M`\Y{J_s}=\tfrac{2}{\pi}\,k_BT_c`, A`القفزة الكونيّة`, '602', 'w1', { ...o, f2: 'w11', c: K.y }); row(452, M`\text{\Sl{$E$}}=\tfrac12\,\Gr{\rho_s}\,\Or{v}^2`, A`طاقة الحركة في المتر المربّع`, '603', 'w9', { ...o, tz: 70 }); row(622, M`\Or{v}=\frac{\hbar}{m}\,\nabla\Cy{\theta}`, A`السرعة تدرّج الطور`, '604', 'w1', { ...o, c: K.o }); wr(M`\text{\Sl{$E$}}=\tfrac12\,\Gr{\rho_s}\,\frac{\hbar^2}{m^2}\,(\nabla\Cy{\theta})^2`, 110, 800, 88, '604', 'w12', { d: 1.4 }); wr(M`\Y{J_s}=\Gr{\rho_s}\,\frac{\hbar^2}{m^2}`, 1110, 822, 100, '604', 'w15', {});
  if (!s5) { wr(A`الصلابة: ما يقف أمام {m|\tfrac12(\nabla\Cy{\theta})^2}`, 1850, 1005, 74, '604', 'w16', { c: K.y }); return; } wr(M`\Gr{\rho_s}=\,?`, 1850, 990, 104, '605', 'w2', { al: 'r' }); wr(M`\frac{\Gr{\rho_s}}{m}=\,?`, 1430, 990, 78, '605', 'w7', { al: 'r' }); think('605', 170, 965);
};
// ---- 606-607: solved, and the units ----
const solve = () => {
  const s7 = on('607', -.02); pg(s7 ? 3 : 2, 6, A`نريد: الكثافة {m|\Gr{\rho_s}} وحدها`); row(335, M`\Gr{\rho_s}\,\frac{\hbar^2}{m^2}=\frac{2}{\pi}\,k_BT_c`, A`نساوي بين الصلابتين`, '606', 'w1', { x: 110, z: 100, tz: 78 }); answer(M`\Gr{\rho_s}=\frac{2}{\pi}\,\frac{m^2}{\hbar^2}\,k_BT_c`, 110, 582, 116, '606', 'w4', { c: K.w, u: .92 }); wr(A`الحرارة، وكتلة الذرّة، وثابتان`, 1850, 582, 78, '606', 'w11', { c: K.g }); if (!s7) return;
  wr(M`\frac{\mathrm{kg}^2\cdot\mathrm{J}}{(\mathrm{J\,s})^2}=\frac{\mathrm{kg}^2}{\mathrm{J\,s^2}}=\frac{\mathrm{kg}}{\mathrm{m^2}}`, 110, 868, 104, '607', 'w4', { d: 3 }); wr(M`\mathrm{J}=\mathrm{kg\,m^2/s^2}`, 1850, 830, 74, '607', 'w8', { al: 'r', c: K.s }); wr(A`كتلة في المتر المربّع`, 1850, 965, 80, '607', 'w13', { c: K.y }); tick(1200, 930, 90, q('607', 'w18', .5));
};
// ---- 608-611: the numbers ----
const numbers = () => {
  const s10 = on('610', -.02); pg(s10 ? 3 : 2, 6, s10 ? A`نشكّ: هل هذا كثير؟` : A`نريد: الأرقام`); const o = { z: 88, tz: 72 }; wr(M`m=6.6\times10^{-27}\ \mathrm{kg},\quad T_c=1.2\ \mathrm{K}`, 110, 310, 72, '608', 'w1', { c: K.s, d: 1.2 }); wr(M`\Gr{\rho_s}=4.2\times10^{-8}\ \mathrm{kg/m^2}`, 110, 450, 100, '608', 'w3', { d: 1.6 }); answer(M`\frac{\rho_s}{m}=6.3\times10^{18}\ \mathrm{m^{-2}}`, 110, 640, 104, '609', 'w1', { u: .95, d: 1.8 }); wr(A`ذرّة في كلّ متر مربّع`, 1850, 640, 80, '609', 'w11', { c: K.y }); if (!s10) return;
  const f = fade('610', 'w4'); alpha(f, () => film(150, 850, 11, 34, on('610', 'w14') ? .62 : 1.01)); wr(M`\sim10^{19}\ \mathrm{m^{-2}}`, 1850, 850, 88, '610', 'w9', { al: 'r' }); if (!on('611', -.02)) { wr(A`في طبقة كاملة`, 1405, 850, 70, '610', 'w4', { c: K.s }); wr(A`أقلّ من طبقة ذرّات واحدة!`, 1850, 1010, 92, '610', 'w14', { c: HE }); } else { wr(A`ومع ذلك قاسه ميزان كورنيل`, 1850, 1010, 92, '611', 'w1', { c: K.y }); }
};
// ---- 612-614: the gift ----
const ET = M`\eta(T_c)=\frac{k_BT_c}{2\pi}\cdot\frac{\pi}{2\,k_BT_c}`;
const gift = () => {
  pg(3, 6, A`وبقيت نتيجة: أسّ الارتباط عند القفزة`); row(320, M`C(r)\sim\Bigl(\frac{a}{r}\Bigr)^{\eta},\quad\eta=\frac{k_BT}{2\pi\,\Y{J_s}}`, A`مع الموجات`, '612', 'w7', { x: 110, z: 84, tz: 76 }); wr(M`\Y{J_s}=\frac{2}{\pi}\,k_BT_c`, 1850, 550, 84, '612', 'w4', { al: 'r' }); put(ET, 110, 550, 104, { p: q('613', -.05, 1.6) }); const p = q('613', 'w5', .5); if (p > 0) { const b = B.span(ET, 110, 550, 104, 6, 9), c = B.span(ET, 110, 550, 104, -4, -1); for (const e of [b, c]) line([[e[0] - 6, e[3] + 4], [e[2] + 6, e[1] - 4]], { c: K.r, w: 7, p }); }
  answer(M`\eta(T_c)=\frac14`, 110, 828, 132, '613', 'w9', { u: .8 }); wr(A`في كلّ غشاء من هذا النوع`, 1850, 760, 84, '614', 'w3', { c: K.c }); wr(A`العدد الكونيّ: لا يبقى فيه اسم المادّة`, 1850, 950, 84, '614', 'w11', { c: K.y });
};
export const s6 = [{ n: 'ask6', from: '601', f: ask }, { n: 'known6', from: '602', f: known }, { n: 'solve6', from: '606', f: solve }, { n: 'num6', from: '608', f: numbers }, { n: 'gift', from: '612', f: gift }];
