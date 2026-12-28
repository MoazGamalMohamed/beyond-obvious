// s8.js: lines 801-806, what the seven solutions have in common (three habits), and what comes next
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, rrect } from 'board';
import { pg, wr, fade, done, habits, notebook, INK } from './kit.js';
const H = [['802', A`أين تقع الحالة؟`, () => { const X = [-150, -75, 0, 75, 150]; for (let i = 0; i < 4; i++) line([[X[i], 20], [X[i + 1], 20]], { c: i % 2 ? '#7b4bc0' : '#1d8a68', w: 13 }); X.forEach((x, i) => { if (i % 2 === 0) dot(x, 20, 48, '#e3b341'); dot(x, 20, 28, INK); dot(x, 20, 23, i % 2 ? '#e77fae' : '#ffffff'); }); }, [[A`نوع واحد من الذرّات: لا جسر بينهما`, 0, 'w10', K.y], [A`فلا ينشقّ المستوى`, 1, 'w20', K.c]]],
  ['803', A`نعدّ الدوران`, () => { ring(0, 0, 100, { c: '#b9a988', w: 9 }); arc(0, 0, 100, PI / 6, 5 * PI / 6, { c: '#c4470f', w: 16 }); for (const s of [-1, 1]) arrow(0, 0, s * 82, -47, { c: '#1f7fa3', w: 13, h: 36 }); }, [[A`ثلث دورة: ثلث الشحنة`, 0, 'w10', K.y], [A`دورة كاملة: إلكترون واحد`, 1, 'w15', K.c]]],
  ['804', A`جواب من طريقين`, () => { arrow(-170, -80, -45, -14, { c: '#1d6b45', w: 14, h: 40 }); arrow(-170, 80, -45, 14, { c: '#7b4bc0', w: 14, h: 40 }); dot(40, 0, 74, '#e3b341'); put(M`\frac12`, 40, 26, 92, { al: 'c', c: INK }); }, [[A`نصف الشحنة: بالعدّ`, 0, 'w7', K.y], [A`نصف الشحنة: من نصف دورة المضخّة`, 1, 'w11', K.c]]]];
const end = () => done(A`سبع مسائل، وثلاث عادات`, '801'), hab = () => habits(A`ثلاث عادات نأخذها معنا`, H);
const note = () => notebook(A`نريد: أن تحاولوا وحدكم`, '805', 7, [[A`سبع مسائل أخرى`, 'w4', K.y], [A`وحلولها معها`, 'w7', K.g], [A`في دفتر المحاضرتين`, 'w1', K.s]]);
const next = () => {
  const t = B.T; pg(4, 8, A`الجلسة القادمة`); alpha(fade('806', 'w4'), () => { for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) { ring(1380 + i * 125, 330 + j * 150, 22, { c: K.d, w: 5 }); dot(1380 + i * 125, 330 + j * 150, 6, K.d); } const f = t * 1.6; ring(1568, 480, 130, { c: K.c, w: 6, a: .6 }); dot(1568 + 130 * Math.cos(f), 480 - 130 * Math.sin(f), 30, K.o); put(A`مجال مغناطيسيّ`, 1568, 830, 84, { al: 'c', c: K.c }); });
  alpha(fade('806', 'w6'), () => { [0, 1, 2, 3].forEach(i => line([[800, 640 - i * 105], [1160, 640 - i * 105]], { c: K.y, w: 9 })); put(A`مستويات لانداو`, 980, 830, 84, { al: 'c', c: K.y }); });
  alpha(fade('806', 'w8'), () => { arrow(140, 660, 640, 660, { c: K.s, w: 6, h: 26 }); arrow(140, 660, 140, 270, { c: K.s, w: 6, h: 26 }); const P = [[140, 640]]; [0, 1, 2].forEach(i => P.push([200 + i * 140, 580 - i * 100], [310 + i * 140 - 20, 580 - i * 100])); line(P, { c: K.g, w: 10 }); put(A`هضبة هول`, 390, 830, 84, { al: 'c', c: K.g }); });
  wr(A`حاولوا، وأخطئوا، ثمّ حاولوا مرّة أخرى`, 960, 1000, 104, '806', 'w10', { al: 'c', c: K.w });
};
export const s8 = [{ n: 'done', from: '801', f: end }, { n: 'habits', from: '802', f: hab }, { n: 'notebook', from: '805', f: note }, { n: 'next', from: '806', f: next }];
