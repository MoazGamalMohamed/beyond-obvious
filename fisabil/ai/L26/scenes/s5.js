// s5.js: lines 501-509: how many lessons: n = 30 gives 78.5% on the exam but 4 of 24 on invented words; its lesson loss falls to ~4e-5 (overfitting, Lecture 24); why: the exam nouns are real and their duals are in the text; data contamination; n = 300 and n = 808; LIMA (1000 examples); our small model shows the other face
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, term, card, tick, cross, plot, trace, key, SIM, QU, ANS, OLD, FULL, MIX, LORA, BAD } from './kit.js';
const P = 4, W = SIM.ways, st = SIM.steps, nC = W.full.curve.length, xs = i => (i + .5) * st / nC;
const lg = R => R.map((v, i) => [xs(i), Math.log10(Math.max(v, 1e-6))]);
const few = () => { page(P, null); wr(A`كم درسًا يكفي؟`, 960, 200, 80, '501', 'w6', { al: 'c', c: QU });
  wr(A`{m|n=30} درسًا فقط:`, 1820, 330, 60, '502', 'w1'); wr(A`الامتحان {m|78.5\%}، يبدو جيّدًا`, 1820, 430, 58, '502', 'w6', { c: ANS }); wr(A`لكنّ المخترعة فضحته: {m|4} من {m|24}`, 1820, 530, 58, '503', 'w1', { c: BAD });
  const k = fade('504', 'w1'), F = plot(160, 290, 660, 480, [0, st, -5, .7], { gx: [[0, M`0`], [400, M`400`], [800, M`800`]], gy: [[-4, M`10^{-4}`], [-2, M`10^{-2}`], [0, M`1`]], x: A`خطوة التدريب`, y: A`{m|\mathcal{L}} على حروف الجواب`, z: 40, lz: 44, p: k });
  if (k > 0) { trace(F, lg(W['few 30'].curve), q('504', 'w1', 1.6, v => v), { c: BAD, w: 6 }); trace(F, lg(W.full.curve), q('504', 'w1', 1.6, v => v), { c: FULL, w: 6 }); key(A`{m|n=30}`, F.x + F.W - 20, F.y + 60, BAD, k); key(A`{m|n=808}`, F.x + F.W - 20, F.y + 120, FULL, k); }
  wr(A`خسارة دروسه قرابة الصفر: حفظها، ولم يأخذ القاعدة`, 1820, 690, 52, '504', 'w1'); wr(A`فرط التخصيص، من المحاضرة {m|24}`, 1820, 790, 56, '504', 'w13', { c: QU }); };
const why = () => { page(P, null); wr(A`لماذا هذا الفرق؟`, 960, 200, 76, '505', 'w1', { al: 'c', c: QU });
  card(A`أسماء الامتحان حقيقيّة، ومثنّاها في الموسوعة`, 1300, 350, 54, pop('505', 'w4'), { c: OLD }); wr(A`فتعلّم شكل السؤال، وأخذ الجواب من ذاكرته`, 1820, 480, 54, '505', 'w12', { c: OLD });
  card(A`أمّا المخترعة: فلا شيء يتذكّره`, 1300, 600, 54, pop('505', 'w19'), { c: ANS });
  wr(A`فامتحان الكلمات المعروفة قد يقيس الذاكرة، لا القاعدة`, 960, 760, 60, '506', 'w1', { al: 'c' }); wr(A`والنماذج الكبيرة ربّما قرأت أسئلة الامتحان نفسها`, 1820, 870, 52, '506', 'w14', { c: K.s });
  term(A`تلوّث البيانات`, M`\text{data contamination}`, 1820, 990, 74, '506', 'w20', { id2: '9506', f2: .02 }); };
const more = () => { page(P, null); wr(A`وبدروس أكثر`, 1820, 210, 64, '507', 'w1', { c: QU });
  const F = plot(240, 300, 900, 420, [0, 3, 0, 1.05], { gy: [[0, M`0`], [.5, M`0.5`], [1, M`1`]], y: A`نسبة الإصابة`, z: 40, lz: 44, p: fade('507', 'w1') });
  [['few 30', M`n=30`, 'w1'], ['few 300', M`n=300`, 'w1'], ['full', M`n=808`, 'w10']].forEach(([w, m, f], i) => { const k = pop('507', f, .7), x = .5 + i; if (k <= 0) return; const t = W[w].test, a = W[w].made / 24;
    rrect(F.X(x - .3), F.Y(t * cl(k)), F.X(x) - F.X(x - .3) - 6, F.Y(0) - F.Y(t * cl(k)), 4, K.c); rrect(F.X(x) + 6, F.Y(a * cl(k)), F.X(x + .3) - F.X(x) - 6, F.Y(0) - F.Y(a * cl(k)), 4, K.o); put(m, F.X(x), F.y + F.H + 50, 42, { al: 'c', c: K.s }); });
  key(A`الامتحان: {m|200} اسم في كلّ درس`, 1820, 580, K.c, fade('507', 'w1')); key(A`المخترعة: {m|24} سؤالًا`, 1820, 660, K.o, fade('507', 'w1'));
  wr(A`{m|n=300}: {m|96\%}، و{m|18} من {m|24}`, 1820, 360, 52, '507', 'w1'); wr(A`{m|n=808}: {m|99\%}، و{m|22} من {m|24}`, 1820, 450, 52, '507', 'w10');
  wr(A`النماذج الضخمة: {m|1000} مثال متقن تكفي`, 1820, 830, 54, '508', 'w1', { c: K.s }); wr(A`المعرفة من التدريب المسبق، والضبط يعلّم الشكل`, 1820, 920, 54, '508', 'w15', { c: K.s });
  wr(A`ونموذجنا الصغير يرينا الوجه الآخر: القاعدة لا تظهر إلّا بدروس كثيرة، وامتحان لا يُحفظ`, 960, 1030, 48, '509', 'w1', { al: 'c', c: QU }); };
export const s5 = [{ n: 'few', from: '501', f: few }, { n: 'why', from: '505', f: why }, { n: 'more', from: '507', f: more }];
