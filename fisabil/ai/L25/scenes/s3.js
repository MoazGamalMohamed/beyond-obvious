// s3.js: lines 301-311: one knob (parameters); dividing the scores by tau; the same as p^(1/tau); the Boltzmann distribution (score = minus energy, tau = temperature); absolute zero and high temperature;
// the two limits and their proof; ta 0.81 at tau 0.3, 0.33 at tau 2; the entropy grows with tau, dH/dtau = Var(s)/tau^3 = C/T (heat capacity); checked to eight digits;
// the writing against tau (real words w, repetition rho); the surprise on unseen text is smallest at tau = 1; the most likely letter does not change; less bold, not smarter
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, term, card, tick, cross, bubble, strip, plot, hline, curve, key, bars, knob, under, SIM, QU, REAL, GRE, HOT, GREY, PAPER, INK } from './kit.js';
const P = 2;
const W = SIM.ways, R = SIM.real, FT = SIM.puzzle.first; const LG = Math.log10;
const TW = ['tau 0.3', 'tau 0.5', 'tau 0.7', 'tau 0.85', 'tau 1', 'tau 1.3', 'tau 1.6', 'tau 2', 'tau 3'];
const knobP = () => { page(P, null); wr(A`بارامتر واحد، بين الجشع والفوضى`, 960, 210, 80, '301', 'w4', { al: 'c', c: QU });
  const u = .5 + .42 * Math.sin((B.T - at('301', 'w4')) * 1.1); knob(960, 560, 170, cl(u), pop('301', 'w4'));
  wr(A`الجشع`, 620, 760, 58, '301', 'w7', { al: 'c', c: K.c }); wr(A`الفوضى`, 1300, 760, 58, '301', 'w8', { al: 'c', c: HOT });
  term(A`البارامتر`, M`\text{parameter}`, 1820, 950, 84, '351', 'w1', { id2: '9351', f2: .02 }); };
const tau = () => { page(P, null); wr(A`نقسم الدرجات على {m|\tau} قبل العظمى الليّنة`, 1820, 200, 62, '302', 'w1');
  wr(M`p_\tau(i)=\frac{e^{s_i/\tau}}{\sum_j e^{s_j/\tau}}`, 1100, 400, 96, '302', 'w4', { al: 'c', c: K.c });
  wr(A`{m|\tau} صغير: تكبر الفروق`, 1820, 590, 54, '302', 'w10', { c: K.c }); wr(A`{m|\tau} كبير: تصغر`, 1820, 680, 54, '302', 'w15', { c: HOT });
  wr(M`=\frac{p_i^{1/\tau}}{\sum_j p_j^{1/\tau}}`, 760, 720, 90, '354', 'w4', { al: 'c', c: K.c });
  wr(A`لا يضيف شيئًا إلى النموذج: يشدّ احتمالاته أو يرخيها`, 960, 930, 60, '354', 'w16', { al: 'c', c: QU }); };
// energy levels with particles: at absolute zero all at the bottom, at high temperature spread evenly
const levels = (x, y, k, hot) => { if (k <= 0) return; alpha(cl(k), () => { for (let l = 0; l < 4; l++) line([[x - 200, y - l * 90], [x + 200, y - l * 90]], { c: K.s, w: 5 }); const N = [0, 1, 2, 3, 0, 1, 2, 3]; for (let i = 0; i < 8; i++) { const l = hot ? N[i] : 0, j = hot ? Math.floor(i / 4) : i; dot(x - 160 + (hot ? j * 120 + (l % 2) * 60 : j * 46), y - l * 90 - 22, 18, hot ? K.o : K.c); } }); };
const boltz = () => { page(P, null); wr(A`والفيزيائيّ يعرف هذه المعادلة`, 1820, 200, 62, '303', 'w1');
  wr(M`P(i)=\frac{e^{-E_i/k_BT}}{Z}`, 1250, 340, 84, '303', 'w5', { al: 'c', c: K.c }); wr(M`s_i=-E_i,\qquad \tau=k_BT`, 560, 340, 64, '303', 'w8', { al: 'c', c: K.y });
  term(A`توزيع بولتزمان`, M`\text{the Boltzmann distribution}`, 1820, 490, 64, '303', 'w6', { id2: '9303', f2: .02 }); term(A`درجة الحرارة`, M`\text{temperature}`, 1820, 590, 64, '303', 'w12', { id2: '9303', f2: 'w4' });
  levels(1400, 950, pop('304', 'w1'), false); wr(A`الصفر المطلق: أخفض طاقة، الجشع`, 1400, 1040, 50, '304', 'w1', { al: 'c', c: K.c });
  levels(520, 950, pop('304', 'w12'), true); wr(A`حرارة عالية: تتساوى الحالات، الفوضى`, 520, 1040, 50, '304', 'w12', { al: 'c', c: HOT }); };
const limits = () => { page(P, null); wr(A`البرهان سطران`, 1820, 200, 64, '305', 'w1', { c: QU });
  wr(M`p_\tau(i)=\frac{e^{(s_i-s_{\max})/\tau}}{\sum_j e^{(s_j-s_{\max})/\tau}}`, 1000, 330, 80, '305', 'w3', { al: 'c', c: K.c }); wr(A`{m|s_i-s_{\max}<0} لكلّ حرف آخر`, 1820, 480, 52, '305', 'w10', { c: K.s });
  wr(M`\tau\to0:\ p_\tau(i^*)\to1`, 1400, 590, 60, '305', 'w19', { al: 'c', c: K.c }); wr(M`\tau\to\infty:\ p_\tau(i)\to\tfrac{1}{V}`, 560, 590, 60, '305', 'w30', { al: 'c', c: HOT });
  const T3 = [['0.3', K.c], ['1.0', K.w], ['2.0', HOT]]; T3.forEach(([t, c], j) => { const k = q('352', j ? 'w12' : 'w3', 1); if (k <= 0) return; const x = 1500 - j * 480; bars([[A`ت`, FT[t][0][1]], [A`مسافة`, FT[t][1][1]]], x, 960, 130, 50, 240, 1, k, i => i ? GREY : c, { num: 1, z: 44 }); put(M`\tau=` , x - 320, 700, 46, { al: 'l', c, a: cl(k) }); B.num(String(+t), x - 225, 700, 46, { al: 'l', c }); }); };
const heat = () => { page(P, null); wr(A`وبينهما، تزيد الإنتروبيا دائمًا مع {m|\tau}`, 1820, 200, 62, '306', 'w1');
  wr(M`\frac{dH}{d\tau}=\frac{\mathrm{Var}_\tau(s)}{\tau^3\ln 2}\ \ge 0`, 1000, 360, 88, '306', 'w7', { al: 'c', c: K.c }); wr(A`تباين الدرجات {m|\text{(variance)}} لا يكون سالبًا`, 1820, 520, 52, '306', 'w13', { c: K.s });
  wr(A`عند الفيزيائيّ:`, 1820, 640, 58, '307', 'w1'); wr(M`\frac{dS}{dT}=\frac{C}{T}`, 1000, 660, 84, '307', 'w6', { al: 'c', c: HOT });
  term(A`السعة الحراريّة`, M`\text{heat capacity}`, 1820, 800, 66, '307', 'w11', { id2: '9307', f2: .02 }); wr(A`{m|C=\mathrm{Var}(E)/k_BT^2>0}`, 760, 800, 52, '307', 'w16', { al: 'c', c: K.s });
  wr(A`على نموذجنا، عند {m|\tau=0.5}: بالحساب {m|2.2102364}، وبالصيغة {m|2.2102364}`, 1820, 960, 50, '353', 'w1', { c: K.g }); };
// the writing against tau: real words w and repetition rho
const result = () => { page(P, null); wr(A`النتيجة في نموذجنا`, 1820, 200, 64, '308', 'w1', { c: QU });
  const F = plot(200, 300, 1000, 500, [LG(.3), LG(3), 0, 1], { gx: [[LG(.3), M`0.3`], [LG(.5), M`0.5`], [0, M`1`], [LG(2), M`2`], [LG(3), M`3`]], gy: [[0, M`0`], [.5, M`0.5`], [1, M`1`]], x: A`درجة الحرارة {m|\tau}`, p: pop('308', 'w1') });
  const u = q('308', 'w4', 3.5); hline(F, R.words, REAL, fade('308', 'w4')); hline(F, R.repeat, GRE, fade('308', 'w4'));
  curve(F, TW.map(k => [LG(+k.slice(4)), W[k].words]), u, REAL); curve(F, TW.map(k => [LG(+k.slice(4)), W[k].repeat]), u, GRE);
  key(A`{m|w}: كلمات حقيقيّة`, 1860, 420, REAL, pop('308', 'w4')); key(A`{m|\rho}: تكرار`, 1860, 520, GRE, pop('308', 'w15')); key(A`المتقطّع: النصّ الحقيقيّ`, 1860, 620, K.s, pop('308', 'w4'));
  wr(A`{m|\tau=0.5}: {m|w=0.97}، لكن {m|\rho=0.15}`, 1820, 1020, 50, '308', 'w4', { c: K.w }); wr(A`{m|\tau=1}: {m|\rho\approx0}، {m|w=0.87}`, 1180, 1020, 50, '308', 'w21'); wr(A`{m|\tau=2}: {m|w=0.34}`, 560, 1020, 50, '308', 'w29'); };
const which = () => { page(P, null); wr(A`أيّ {m|\tau} أقرب إلى الكلام الحقيقيّ؟`, 1820, 200, 62, '309', 'w1', { c: QU });
  const T = SIM.taus, cr = t => SIM.cross[String(t)] ?? SIM.cross[t.toFixed(1)], F = plot(200, 330, 740, 400, [LG(.3), LG(3), 1.5, 3.6], { gx: [[LG(.3), M`0.3`], [LG(.5), M`0.5`], [0, M`1`], [LG(2), M`2`], [LG(3), M`3`]], gy: [[2, M`2`], [3, M`3`]], x: A`{m|\tau}`, y: A`{m|\mathcal{L}(\tau)}: بتّ لكلّ حرف`, p: pop('309', 'w7') });
  curve(F, T.map(t => [LG(t), cr(t)]), q('309', 'w7', 2.5), K.c, { r: 11 }); const kk = pop('309', 'w13'); if (kk > 0) { ring(F.X(0), F.Y(cr(1)), 30, { c: K.y, w: 6, p: cl(kk) }); put(M`1.93`, F.X(0), F.Y(cr(1)) + 80, 54, { al: 'c', c: K.y, a: cl(kk) }); }
  wr(A`نقيس مفاجأة الحرف الذي جاء، على نصّ لم يره`, 1820, 300, 46, '309', 'w7', { c: K.s }); wr(A`أقلّها عند {m|\tau=1}`, 1820, 400, 54, '309', 'w13', { c: K.y });
  wr(A`الحرف الأرجح لا يتغيّر مع {m|\tau}:`, 1820, 950, 54, '310', 'w1'); wr(M`\arg\max_i p_\tau(i)=\arg\max_i s_i`, 640, 950, 58, '310', 'w7', { al: 'c', c: K.c }); wr(A`يصيب في {m|0.62} عند كلّ {m|\tau}`, 1820, 1040, 48, '310', 'w12', { c: K.s });
  wr(A`لا نجعله أذكى: نجعله أقلّ جرأة`, 1820, 560, 52, '311', 'w1', { c: QU }); wr(A`لماذا {m|\tau=1}؟ المحاضرة {m|28}`, 1820, 660, 48, '311', 'w10', { c: K.s }); };
export const s3 = [{ n: 'knob', from: '301', f: knobP }, { n: 'tau', from: '302', f: tau }, { n: 'boltz', from: '303', f: boltz }, { n: 'limits', from: '305', f: limits }, { n: 'heat', from: '306', f: heat }, { n: 'result', from: '308', f: result }, { n: 'which', from: '309', f: which }];
