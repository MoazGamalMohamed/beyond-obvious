// s3.js: lines 301-309: binary grading rewards guessing; a stated threshold t with penalty t/(1-t) makes "answer only if c > t" the best rule; the machine of section 2 under both gradings
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, term, card, tick, cross, target, plot, SIM, trace, key, TRU, MOD, PRX, IDK, QU, BAD, GREY } from './kit.js';
const P = 2, G = SIM.grade;
// a table of points: rows [name, value, colour, id, cue]
const table = (R, x, y, z = 64) => R.forEach(([m, v, c, id, f], i) => { const yy = y + i * z * 1.6; wr(m, x, yy, z, id, f, { c }); wr(v, x - 420, yy, z, id, f, { al: 'r', c }); });
const exam = () => { page(P, null); wr(A`لماذا لا يقول: لا أعرف؟`, 960, 200, 80, '301', 'w6', { al: 'c', c: QU });
  table([[A`صحيح`, M`1`, TRU, '302', 'w4'], [A`خطأ`, M`0`, BAD, '302', 'w7'], [A`لا أعرف`, M`0`, IDK, '302', 'w9']], 1820, 360);
  const [a] = wr(A`ثقتك:`, 1820, 720, 64, '302', 'w14'); wr(M`c`, a - 20, 720, 64, '302', 'w15', { al: 'r', c: MOD });
  const [b] = wr(A`التخمين يعطي`, 1820, 830, 64, '302', 'w16'); wr(M`c`, b - 20, 830, 64, '302', 'w18', { al: 'r', c: MOD }); const [d] = wr(A`والسكوت`, 1820, 940, 64, '302', 'w19'); wr(M`0`, d - 20, 940, 64, '302', 'w21', { al: 'r', c: IDK });
  wr(M`c>0`, 600, 420, 110, '303', 'w1', { al: 'c', c: QU }); wr(A`فخمّن دائمًا`, 600, 560, 80, '303', 'w6', { al: 'c', c: BAD });
  wr(A`وأكثر المقاييس اليوم تصحّح هكذا`, 600, 720, 54, '303', 'w10', { al: 'c' }); card(A`طالب يخمّن`, 600, 880, 70, pop('303', 'w21'), { c: BAD }); };
const fix = () => { page(P, null); card(A`أجب إن كانت ثقتك فوق {m|t}`, 960, 230, 70, pop('304', 'w7'), { c: QU });
  table([[A`صحيح`, M`1`, TRU, '304', 'w7'], [A`خطأ`, M`-\frac{t}{1-t}`, BAD, '304', 'w13'], [A`لا أعرف`, M`0`, IDK, '304', 'w20']], 1820, 420, 60);
  wr(A`التخمين يعطي:`, 1000, 420, 60, '305', 'w2'); wr(M`c-(1-c)\frac{t}{1-t}=\frac{c-t}{1-t}`, 560, 540, 70, '305', 'w2', { al: 'c' }); wr(M`>0\iff c>t`, 560, 680, 80, '305', 'w15', { al: 'c', c: QU });
  const k = pop('306', 'w4'); if (k > 0) alpha(cl(k), () => { rrect(160, 760, 1680, 130, 20, '#122730', { s: QU, w: 5 }); }); wr(A`القاعدة الفضلى: إذا {m|c>t} فأجب، وإلّا فقل: لا أعرف`, 960, 845, 62, '306', 'w4', { al: 'c', c: QU });
  wr(A`عند {m|t=\tfrac34}: ثمن الخطإ {m|\frac{3/4}{1/4}=3} نقاط`, 960, 1000, 60, '306', 'w14', { al: 'c' }); };
const tryit = () => { page(P, null); const k = fade('307', 'w5');
  const F = plot(170, 250, 980, 640, [0, 1, .6, 1.02], { gx: [[0, M`0`], [.5, M`0.5`], [.75, M`0.75`], [1, M`1`]], gy: [[.6, M`0.6`], [.8, M`0.8`], [1, M`1`]], x: A`العتبة التي نختارها {m|t'}`, y: A`متوسّط النقاط`, z: 42, lz: 48, p: k });
  if (k > 0) { const pt = (Y, u) => G.t.map((t, i) => [t, Y[i]]); trace(F, pt(G.binary), q('307', 'w11', 1, v => v), { c: MOD }); trace(F, pt(G.pen), q('308', 'w1', 1.2, v => v), { c: QU }); trace(F, pt(G.ans), q('308', 'w10', 1, v => v), { c: GREY, w: 5, dash: [16, 12] });
    const a = pop('307', 'w13'), b = pop('308', 'w3'); if (a > 0) ring(F.X(0), F.Y(G.binary[0]), 22 * a, { c: MOD, w: 6 }); if (b > 0) ring(F.X(G.best_p), F.Y(G.at_best.pen), 22 * b, { c: QU, w: 6 });
    key(A`التصحيح القديم`, F.x + 560, F.y + 215, MOD, pop('307', 'w11')); key(A`التصحيح بعتبة {m|t=0.75}`, F.x + 560, F.y + 300, QU, pop('308', 'w1')); key(A`نسبة ما تجيب عنه`, F.x + 560, F.y + 385, GREY, pop('308', 'w10'), true); }
  wr(A`القديم: أفضل عتبة {m|0}`, 1820, 290, 56, '307', 'w13', { c: MOD }); wr(A`الجديد: أفضل عتبة {m|0.96}`, 1820, 390, 56, '308', 'w3', { c: QU });
  wr(A`تسكت في {m|8} من {m|100}`, 1820, 500, 56, '308', 'w10'); wr(A`والأخطاء من {m|7.6} إلى {m|1.3} في المئة`, 1820, 600, 56, '308', 'w17', { c: TRU });
  wr(A`ولماذا ليست {m|0.75}؟`, 1820, 730, 60, '309', 'w1', { c: QU }); wr(A`فيمن لم ترَه: تقول {m|0.75}، وتصيب في {m|0.10}`, 1820, 830, 52, '309', 'w12', { c: BAD });
  wr(A`السكوت يعمل بقدر ما تصدق الثقة`, 1820, 960, 56, '309', 'w23'); };
export const s3 = [{ n: 'exam', from: '301', f: exam }, { n: 'fix', from: '304', f: fix }, { n: 'try', from: '307', f: tryit }];
