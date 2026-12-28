// s3.js: lines 301-314: the price of the lesson: on unseen pages 2 -> 10.5 bits per letter, worse than blind guessing (5.25); catastrophic forgetting; the valley of the old loss and the harmonic approximation; the Hessian; Hooke's law and the balance Delta* = -H^-1 g; soft and stiff directions (the two-weight check, ratio 25); the spring pulls only if the old text is seen; replay and its result; InstructGPT did the same
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, term, card, tick, cross, plot, valley, trace, key, SIM, QU, ANS, OLD, FULL, MIX, BAD } from './kit.js';
const P = 2, S = SIM.spring, W = SIM.ways;
// a horizontal bar of length v (bits) from the right edge x0, scale s px per bit
const price = () => { page(P, null); wr(A`ماذا ضاع بالدرس؟`, 960, 200, 80, '301', 'w4', { al: 'c', c: QU });
  wr(A`المفاجأة {m|\mathcal{L}} على صفحات من الموسوعة لم يرها، بالبتّ لكلّ حرف`, 1820, 310, 52, '302', 'w4', { c: K.s });
  [[A`قبل الدرس`, SIM.base_bits, OLD, M`2.00`, 'w10', '302'], [A`بعد الدرس`, W.full.bits, FULL, M`10.53`, 'w15', '302'], [A`التخمين الأعمى`, SIM.blind, K.o, M`\log_2 38=5.25`, 'w1', '303']].forEach(([m, v, c, n, f, id], i) => { const k = pop(id, f, .8), y = 440 + i * 120; if (k <= 0) return; alpha(cl(k * 2), () => put(m, 1820, y + 18, 54, { c: K.w })); const w = 90 * v * cl(k); rrect(1360 - w, y - 30, w, 60, 8, c); alpha(cl(k * 2 - 1), () => put(n, 1336 - w, y + 20, 50, { al: 'r', c })); });
  wr(A`صار أسوأ من الأعمى!`, 960, 840, 76, '303', 'w11', { al: 'c', c: BAD });
  wr(A`صار واثقًا من غير الحروف التي تأتي، والمفاجأة تعاقب الثقة الخاطئة بلا حدّ: {m|-\log_2 q\to\infty} حين {m|q\to0}`, 960, 980, 46, '304', 'w2', { al: 'c', c: K.s }); };
const forget = () => { page(P, null); term(A`النسيان الكارثيّ`, M`\text{catastrophic forgetting}`, 1820, 220, 70, '305', 'w3', { id2: '9305', f2: .02 }); wr(A`وُصف في الشبكات العصبيّة سنة {m|1989}`, 1820, 320, 50, '305', 'w5', { c: K.s });
  const k = fade('306', 'w4'), X0 = 440, Y0 = 900, a = .003; if (k > 0) { line(Array.from({ length: 81 }, (_, i) => { const x = X0 - 300 + i * 7.5; return [x, Y0 - a * (x - X0) ** 2]; }), { c: OLD, w: 7, p: k }); dot(X0, Y0 - 34, 30 * cl(k), K.c); }
  wr(M`\theta_0`, X0, Y0 + 70, 56, '306', 'w4', { al: 'c', c: K.c }); const u = pop('306', 'w15'); if (u > 0) { const x1 = X0 + 180 * cl(u); dot(x1, Y0 - a * (x1 - X0) ** 2 - 34, 30, FULL); arrow(X0, Y0 + 110, x1, Y0 + 110, { c: K.w, w: 5, h: 18 }); put(M`\Delta`, (X0 + x1) / 2, Y0 + 165, 50, { al: 'c', c: K.w, a: cl(u) }); }
  wr(A`الأوزان القديمة {m|\theta_0} في قعر وادٍ لخسارة الموسوعة`, 1820, 470, 54, '306', 'w4'); wr(A`وقرب القعر تصعد الخسارة مثل مربّع الإزاحة`, 1820, 570, 54, '306', 'w11'); wr(A`كطاقة نابض مشدود`, 1820, 660, 54, '306', 'w18', { c: K.s });
  term(A`التقريب التوافقيّ`, M`\text{the harmonic approximation}`, 1820, 820, 64, '306', 'w23', { id2: '9306', f2: .02 }); };
const hess = () => { page(P, null); wr(M`\mathcal{L}_{\rm old}(\theta_0+\Delta)\;\approx\;\mathcal{L}_{\rm old}(\theta_0)\;+\;\tfrac12\,\Delta^{\!\top}H\,\Delta`, 960, 330, 88, '307', 'w9', { al: 'c' });
  [[A`{m|\Delta=\theta-\theta_0}: الإزاحة`, 'w1', K.w], [A`{m|H}: انحناء الوادي، مصفوفة المشتقّات الثانية`, 'w4', K.w], [A`{m|\tfrac12\Delta^{\!\top}H\Delta}: ما تزيده الخسارة القديمة`, 'w9', OLD]].forEach(([m, f, c], i) => wr(m, 1820, 500 + i * 100, 56, '307', f, { c }));
  wr(M`H_{ij}=\frac{\partial^2\mathcal{L}_{\rm old}}{\partial\theta_i\,\partial\theta_j}`, 600, 640, 70, '307', 'w4', { al: 'c', c: K.s });
  term(A`الهسّيّة`, M`\text{the Hessian}`, 1820, 880, 80, '307', 'w22', { id2: '9307', f2: .02 }); wr(A`و{m|H} في النابض هي ثابته`, 1820, 990, 48, '307', 'w22', { c: K.s }); };
// a spring drawn as a zigzag from x0 to x1 at height y
const spring = (x0, x1, y, c = OLD) => { const n = 14, P = [[x0, y]]; for (let i = 1; i < n; i++) P.push([lerp(x0, x1, i / n), y + (i % 2 ? -28 : 28)]); P.push([x1, y]); line(P, { c, w: 6 }); };
const hooke = () => { page(P, null); const k = fade('308', 'w1'), u = q('308', 'w3', 1.2), X = 470 + 260 * u, Y = 520;
  if (k > 0) alpha(k, () => { line([[160, 380], [160, 660]], { c: K.s, w: 10 }); spring(160, X - 40, Y); dot(X, Y, 40, K.c); for (let i = 0; i < 6; i++) line([[470, 400 + i * 45], [470, 420 + i * 45]], { c: K.d, w: 4 }); });
  wr(M`\theta_0`, 470, 720, 50, '308', 'w1', { al: 'c', c: K.s }); const a = pop('308', 'w8'); if (a > 0) arrow(X + 45, Y - 80, X + 45 + 200 * cl(a), Y - 80, { c: K.o, w: 7, h: 24 }); wr(M`-\mathbf g`, X + 145, Y - 110, 56, '308', 'w8', { al: 'c', c: K.o });
  const b = pop('308', 'w20'); if (b > 0) arrow(X - 45, Y + 90, X - 45 - 200 * cl(b), Y + 90, { c: OLD, w: 7, h: 24 }); wr(M`-H\Delta`, X - 145, Y + 165, 56, '308', 'w20', { al: 'c', c: OLD });
  wr(A`الدرس يشدّ الأوزان بقوّة لا تتغيّر: {m|-\mathbf g}`, 1820, 240, 52, '308', 'w1', { c: K.o }); wr(A`{m|\mathbf g}: ميل الخسارة الجديدة`, 1820, 330, 48, '308', 'w11', { c: K.s });
  wr(A`والوادي يشدّها إلى القعر: {m|-H\Delta}`, 1820, 450, 52, '308', 'w15', { c: OLD }); term(A`قانون هوك`, M`\text{Hooke's law}`, 1820, 570, 64, '308', 'w26', { id2: '9308', f2: .02 });
  wr(A`تقف الأوزان حيث تتوازن القوّتان:`, 1820, 790, 54, '309', 'w1'); wr(M`\mathbf g+H\Delta=0`, 1820, 900, 66, '309', 'w7', { al: 'r' }); const c = pop('309', 'w14'); wr(M`\Rightarrow\quad\Delta^*=-H^{-1}\mathbf g`, 1240, 900, 78, '309', 'w14', { al: 'r', c: QU }); };
// the two-weight check of sim/spring.py: contours of the old loss, the soft and stiff directions, the balance point
const F2 = (k, r = [-.6, 2.6, -.5, 1.9], g = [0, 1, 2]) => plot(130, 250, 680, 510, r, { gx: g.map(v => [v, [M`0`, M`1`, M`2`][v]]), gy: [[0, M`0`], [1, M`1`]], x: M`\Delta_1`, y: M`\Delta_2`, z: 40, lz: 46, p: k });
const ang = S.angle_deg * Math.PI / 180, us = [Math.cos(ang), Math.sin(ang)], ut = [-Math.sin(ang), Math.cos(ang)];
const soft = () => { page(P, null); const k = fade('310', 'w1'), F = F2(k, [-.5, 1.5, -.4, 1.1], [0, 1]); if (k > 0) { B.clip(F.x, F.y, F.W, F.H, () => valley(F.X(0), F.Y(0), F.X(.2) - F.X(0), ang, k)); dot(F.X(0), F.Y(0), 10, K.c);
    const a = pop('310', 'w2'), b = pop('310', 'w12'); if (a > 0) arrow(F.X(0), F.Y(0), F.X(1.2 * us[0] * cl(a)), F.Y(1.2 * us[1] * cl(a)), { c: K.g, w: 6, h: 20 }); if (b > 0) arrow(F.X(0), F.Y(0), F.X(.5 * ut[0] * cl(b)), F.Y(.5 * ut[1] * cl(b)), { c: BAD, w: 6, h: 20 });
    const c = pop('310', 'w9'); if (c > 0) { const [x, y] = S.hooke.end; ring(F.X(x), F.Y(y), 18 * c, { c: QU, w: 6 }); } }
  wr(A`الليّن`, F.X(1.25 * us[0]) + 70, F.Y(1.25 * us[1]) - 10, 46, '310', 'w2', { c: K.g }); wr(A`الصلب`, F.X(.55 * ut[0]) + 20, F.Y(.55 * ut[1]) - 20, 46, '310', 'w12', { c: BAD }); wr(M`\Delta^*`, F.X(S.hooke.end[0]) + 30, F.Y(S.hooke.end[1]) + 60, 46, '310', 'w9', { al: 'l', c: QU });
  wr(A`على الاتّجاهات الذاتيّة لـ{m|H}:`, 1820, 260, 52, '310', 'w1'); wr(M`\Delta^*_i=-\,g_i/h_i`, 1820, 380, 76, '310', 'w1', { al: 'r', c: QU }); wr(A`{m|h_i}: صلابة الوادي في الاتّجاه {m|i}`, 1820, 480, 46, '310', 'w1', { c: K.s });
  wr(A`في الليّن، حيث لا تبالي الموسوعة: كثيرًا`, 1820, 600, 52, '310', 'w2', { c: K.g }); wr(A`وفي الصلب: قليلًا`, 1820, 700, 52, '310', 'w12', { c: BAD });
  wr(A`في وزنين، {m|h=1} و{m|h=25}، وقوّة متساوية:`, 1820, 830, 48, '310', 'w16', { c: K.s }); wr(A`الحركة في الليّن {m|25} ضعفها في الصلب`, 1820, 920, 52, '310', 'w16');
  wr(A`فيتعلّم الجديد من حيث لا يكلّف القديم`, 960, 1030, 58, '310', 'w16', { al: 'c', c: QU }); };
const replay = () => { page(P, null); const k = fade('311', 'w1'), F = F2(k); if (k > 0) { B.clip(F.x, F.y, F.W, F.H, () => valley(F.X(0), F.Y(0), F.X(.2) - F.X(0), ang, k)); dot(F.X(0), F.Y(0), 10, K.c);
    const [nx, ny] = SIM.spring.Dn; ring(F.X(nx), F.Y(ny), 16 * cl(k), { c: FULL, w: 5 }); trace(F, S.lesson.path, q('311', 'w15', 1.4, v => v), { c: FULL, w: 6 });
    const t = trace(F, S.replay.path, q('312', 'w11', 1.4, v => v), { c: MIX, w: 6 }); if (t && pop('312', 'w11', 1.6) >= 1) ring(F.X(S.replay.end[0]), F.Y(S.replay.end[1]), 18, { c: MIX, w: 6 }); }
  wr(M`\Delta_n`, F.X(SIM.spring.Dn[0]) - 20, F.Y(SIM.spring.Dn[1]) - 34, 44, '311', 'w1', { al: 'r', c: FULL }); wr(M`\Delta^*`, F.X(S.replay.end[0]) + 26, F.Y(S.replay.end[1]) + 56, 44, '312', 'w11', { al: 'l', c: MIX });
  key(A`الدرس وحده`, F.x + F.W - 20, F.y + F.H - 90, FULL, pop('311', 'w15')); key(A`مع الإعادة`, F.x + F.W - 20, F.y + F.H - 30, MIX, pop('312', 'w11'));
  wr(A`النابض لا يشدّ إلّا إذا رأى النموذج الموسوعة`, 1820, 260, 52, '311', 'w1'); wr(A`وفي درسنا لم يرها: تذهب الأوزان إلى قعر الدرس {m|\Delta_n}`, 1820, 360, 48, '311', 'w11', { c: FULL });
  wr(A`الحلّ الأوّل: كلّ حزمة نصفان`, 1820, 520, 56, '312', 'w1', { c: QU }); wr(A`{m|16} صفًّا دروسًا، و{m|16} صفًّا من الموسوعة`, 1820, 620, 50, '312', 'w7');
  wr(A`فيعود النابض، وتقف عند {m|\Delta^*}`, 1820, 720, 50, '312', 'w11', { c: MIX }); term(A`الإعادة`, M`\text{replay, rehearsal}`, 1820, 880, 80, '312', 'w14', { id2: '9312', f2: .02 }); };
const fix = () => { page(P, null); wr(A`النتيجة`, 960, 200, 80, '313', 'w1', { al: 'c', c: QU });
  wr(A`{m|\mathcal{L}} على الموسوعة`, 1820, 320, 52, '313', 'w2', { c: K.s });
  [[A`قبل الدرس`, SIM.base_bits, OLD, M`2.00`, 'w2'], [A`الدرس وحده`, W.full.bits, FULL, M`10.53`, 'w6'], [A`مع الإعادة`, W.mix.bits, MIX, M`2.21`, 'w4']].forEach(([m, v, c, n, f], i) => { const k = pop('313', f, .8), y = 430 + i * 110; if (k <= 0) return; alpha(cl(k * 2), () => put(m, 1820, y + 18, 52, { c: K.w })); const w = 90 * v * cl(k); rrect(1380 - w, y - 28, w, 56, 8, c); alpha(cl(k * 2 - 1), () => put(n, 1356 - w, y + 20, 48, { al: 'r', c })); });
  wr(A`الامتحان {m|94\%}، والمخترعة {m|18} من {m|24}: الدروس صارت نصف ما كانت`, 1820, 840, 52, '313', 'w9', { c: MIX });
  wr(A`وخلطت {m|\text{OpenAI}} نصّ التدريب المسبق في آخر ضبط {m|\text{InstructGPT}}، للسبب نفسه`, 1820, 970, 48, '314', 'w2', { c: K.s }); };
export const s3 = [{ n: 'price', from: '301', f: price }, { n: 'forget', from: '305', f: forget }, { n: 'hess', from: '307', f: hess }, { n: 'hooke', from: '308', f: hooke }, { n: 'soft', from: '310', f: soft }, { n: 'replay', from: '311', f: replay }, { n: 'fix', from: '313', f: fix }];
