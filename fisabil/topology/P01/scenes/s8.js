// s8.js: lines 801-806, what the seven solutions have in common (three habits), and what comes next
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, back, rrect } from 'board';
import { pg, wr, pop, fade, tick, shepherd, goat, aw, ICON, INK, PAPER, WOOD, sheet, linT, w } from './kit.js';
import { seven } from './s0.js';
// ---- 801: all seven are done ----
const PLACE = k => k < 4 ? [1668 - k * 472, 420] : [1432 - (k - 4) * 472, 838];
const done = () => { pg(4, 8, A`سبع مسائل، وثلاث عادات`); seven(() => 1.08); for (let k = 0; k < 7; k++) { const [x, y] = PLACE(k); tick(x - 150, y - 100, 84, lin(0, .4, B.T - at('801') + .1 - k * .28)); } };
// ---- 802-804: three habits ----
const NAME = [A`مَن الراعي؟`, A`شكّوا`, A`ما اختصر`];
const HAB = [() => { shepherd(-96, 56, 2.2, { ph: B.T * 3 }); goat(112, 52, 1.5, -1, B.T * 4); },
  () => { ring(-16, -14, 84, { c: INK, w: 17 }); line([[46, 50], [116, 118]], { c: INK, w: 27 }); put(M`?`, -16, 34, 150, { al: 'c', c: '#c0392b' }); },
  () => { put(M`\frac{k_BT_c}{2\pi}\cdot\frac{\pi}{2\,k_BT_c}`, 0, 26, 80, { al: 'c', c: INK }); const p = q('804', 'w3', .5); if (p > 0) for (const [x, y] of [[-104, -34], [106, 60]]) line([[x - 66, y + 24], [x + 66, y - 24]], { c: '#c0392b', w: 8, p }); }];
const habits = () => {
  const n = on('804', -.02) ? 2 : on('803', -.02) ? 1 : 0; pg(4, 8, A`ثلاث عادات نأخذها معنا`);
  ['802', '803', '804'].forEach((id, i) => { const s = pop(id, 'w1', .5), x = 1560 - i * 600; if (s <= 0) return; alpha(i < n ? .6 : 1, () => group(x, 470, s, () => { sheet(0, 0, 520, 480, { s: i === n ? K.y : WOOD }); group(0, -40, 1, HAB[i]); put(NAME[i], 0, 196, 92, { al: 'c', c: INK }); })); });
  const o = { al: 'c' }; if (n === 0) { wr(A`قبل الحساب: ما الحدّ الأكبر؟`, 1850, 850, 88, '802', 'w2', { c: K.y }); wr(A`حين نعرفه نعرف نصف الجواب`, 1850, 990, 88, '802', 'w9', { c: K.c }); }
  else if (n === 1) { wr(A`بعد الحساب: الوحدات`, 1850, 850, 88, '803', 'w2', { c: K.y }); wr(A`والحالة السهلة`, 1010, 850, 88, '803', 'w7', { c: K.g }); wr(A`والحاسوب`, 480, 850, 88, '803', 'w10', { c: K.c }); }
  else { wr(A`اختفى اسم المادّة من الجواب؟`, 1850, 850, 88, '804', 'w6', { c: K.y }); wr(A`إذن وجدنا شيئًا كونيًّا`, 1850, 990, 88, '804', 'w12', { c: K.c }); }
};
// ---- 805-806: more problems in the notebook, and the next session ----
const next = () => {
  const s6 = on('806', -.02); pg(4, 8, s6 ? A`الجلسة القادمة` : A`نريد: أن تحاولوا وحدكم`);
  if (!s6) { const s = pop('805', 'w1', .6); if (s > 0) group(620, 640, s, () => { rrect(-470, -300, 940, 600, 26, '#7a4a2a'); rrect(-448, -282, 442, 564, 10, PAPER); rrect(6, -282, 442, 564, 10, PAPER); line([[0, -282], [0, 282]], { c: '#5a3520', w: 10 }); for (let k = 0; k < 4; k++) { const x = k % 2 ? -227 : 227, y = k < 2 ? -142 : 142, p = pop('805', 'w' + (4 + k * .5 | 0), .4); if (p > 0) { dot(x + 160, y - 82, 30, K.y); num(k + 1, x + 160, y - 63, 52, { al: 'c', c: K.k }); for (let i = 0; i < 4; i++) line([[x + 110, y - 82 + i * 42], [x - 180 + (i * 53) % 90, y - 82 + i * 42]], { c: '#8a6a4c', w: 7 }); tick(x - 130, y + 74, 54, q('805', 'w7', .5)); } } }); wr(A`أربع مسائل أخرى`, 1850, 480, 112, '805', 'w4', { c: K.y }); wr(A`وحلولها كاملة`, 1850, 640, 104, '805', 'w7', { c: K.g }); wr(A`في دفتر المحاضرتين`, 1850, 800, 92, '805', 'w1', { c: K.s }); return; }
  const t = B.T, a = fade('806', 'w4'), b = fade('806', 'w5'); alpha(a, () => { const X = 1450, Y = 490, R = 210; group(X * -.2, Y * -.2, 1.2, () => { for (let j = -4; j <= 4; j++) for (let i = -4; i <= 4; i++) { const x = i * 50, y = j * 50, r = Math.hypot(x, y); if (r > R) continue; const th = PI * (1 - cl(r / R)), f = Math.atan2(-y, x) + PI / 2, m = Math.sin(th), z = Math.cos(th); if (Math.abs(m) > .25) aw(X + x, Y + y, f, 40 * Math.abs(m), { c: z < 0 ? K.r : K.c, w: 6, h: 18 }); else { dot(X + x, Y + y, z < 0 ? 13 : 9, z < 0 ? K.r : K.c); } } }); put(A`السكيرميون`, X, 845, 92, { al: 'c', c: K.y }); });
  alpha(b, () => { const X = 500; line([[X - 200, 360], [X + 200, 360]], { c: K.o, w: 10 }); line([[X - 200, 620], [X + 200, 620]], { c: K.c, w: 10 }); const u = .5 - .5 * Math.cos(t * 1.6); dot(X, lerp(592, 332, io(u)), 24, K.w, { glow: 1.4 }); put(A`مستويان`, X, 845, 92, { al: 'c', c: K.c }); }); wr(A`حاولوا، وأخطئوا، ثمّ حاولوا مرّة أخرى`, 960, 1000, 108, '806', 'w9', { al: 'c', c: K.w });
};
export const s8 = [{ n: 'done', from: '801', f: done }, { n: 'habits', from: '802', f: habits }, { n: 'next', from: '805', f: next }];
