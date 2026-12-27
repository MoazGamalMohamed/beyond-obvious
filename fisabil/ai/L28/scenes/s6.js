// s6.js: lines 601-613: the whole board (three answers and their formulas), the thread that joins them, the road from one neuron to our own model, three questions from memory, goodbye
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, card, tick, TRU, MOD, PRX, IDK, QU, BAD, GREY, bubble } from './kit.js';
const P = 9;
const board = () => { page(P, null); wr(A`السبّورة كلّها`, 960, 190, 76, '601', 'w1', { al: 'c', c: QU });
  const C = [['602', A`لماذا يخترع؟`, 1590, [[M`m_0\approx\frac{N_1}{N}`, 'w13'], [M`\mathrm{err}\ \ge\ \frac{N_1}{N}-\varepsilon_N`, 'w19']], [A`المرّات الوحيدة`, 'w13']],
    ['603', A`هل يعرف متى لا يعرف؟`, 960, [[M`\arg\min_q S(q)=p`, 'w9'], [M`c>t`, 'w13']], [A`صادق في أرقامه، والامتحان يكافئ التخمين`, 'w13']],
    ['604', A`كيف نعلّمه ما نريد؟`, 330, [[M`\pi^*\propto\pi_{\mathrm{ref}}\,e^{r/\beta}`, 'w6'], [M`\frac{d}{db}\mathbb{E}[r]=\mathrm{Cov}(r,\hat r)`, 'w11']], [A`مكافأة وحبل`, 'w6']]];
  C.forEach(([id, t, x, E, [n, g]]) => { const k = pop(id, 'w1', .5); if (k <= 0) return; alpha(cl(k), () => rrect(x - 290, 270, 580, 520, 22, '#122730', { s: QU, w: 5 })); wr(t, x, 360, 50, id, 'w1', { al: 'c', c: QU }); E.forEach(([m, f], i) => wr(m, x, 490 + i * 130, 56, id, f, { al: 'c' })); wr(n, x, 750, 38, id, g, { al: 'c', c: K.s }); });
  wr(A`ماذا رأى؟ وبأيّ ميزان صحّحناه؟`, 960, 1005, 84, '605', 'w18', { al: 'c', c: QU }); wr(A`لا يعرف إلّا ما في نصّه وما في ميزاننا`, 960, 885, 56, '605', 'w4', { al: 'c' }); };
const road = () => { page(P, null); wr(A`نغلق سجلّ الديون`, 960, 220, 90, '606', 'w1', { al: 'c', c: QU }); const k = q('606', 'w4', 3, v => v);
  for (let i = 0; i < 28; i++) { const u = cl(k * 28 - i); if (u <= 0) break; const x = 1760 - i * 60; if (i) line([[x + 60, 600], [x, 600]], { c: K.d, w: 4 }); dot(x, 600, (i === 0 || i === 23 || i === 27 ? 18 : 10) * u, i === 27 ? QU : i === 23 ? MOD : i === 0 ? TRU : K.s); }
  wr(A`عصبون واحد`, 1760, 520, 52, '606', 'w5', { al: 'c', c: TRU }); wr(A`المحاضرة {m|1}`, 1760, 690, 44, '606', 'w8', { al: 'c', c: K.s });
  wr(A`نموذج لغويّ صنعناه`, 1760 - 23 * 60, 520, 52, '606', 'w11', { al: 'c', c: MOD }); wr(A`المحاضرة {m|24}`, 1760 - 23 * 60, 690, 44, '606', 'w11', { al: 'c', c: K.s });
  wr(A`وحدوده`, 1760 - 27 * 60, 760, 52, '606', 'w17', { al: 'c', c: QU }); wr(A`المحاضرة {m|28}`, 1760 - 27 * 60, 690, 44, '606', 'w17', { al: 'c', c: K.s }); };
const quiz = () => { page(P, null); wr(A`أغلقوا الدفتر: ثلاثة أسئلة من الذاكرة`, 960, 210, 80, '607', 'w1', { al: 'c', c: QU });
  [['608', A`لماذا تعطي المفاجأة أقلّ قيمة حين يقول النموذج الاحتمال الحقيقيّ؟`], ['609', A`لماذا يقدّر عدد المرّات الوحيدة نصيب ما لم نره؟`], ['610', A`لماذا تصعد مكافأة المقدّر دائمًا، وقد تنزل المكافأة الحقيقيّة؟`]].forEach(([id, m], i) => { const y = 400 + i * 210, k = pop(id, 'w1'); if (k <= 0) return; alpha(cl(k), () => { rrect(150, y - 80, 1620, 150, 20, '#122730', { s: K.s, w: 4 }); dot(1700, y - 5, 40, QU); }); put([M`1`, M`2`, M`3`][i], 1700, y + 14, 50, { al: 'c', c: K.bg, a: k }); wr(m, 1620, y + 20, 52, id, 'w2'); }); };
const end = () => { page(P, null); wr(A`إذا أجبتم بكلامكم أنتم، فالمحاضرة لكم`, 960, 260, 80, '611', 'w1', { al: 'c', c: QU });
  wr(A`في ملفّ المحاضرة:`, 1500, 450, 64, '612', 'w1'); [[A`البراهين كلّها`, 'w4'], [A`مسائل مع حلولها`, 'w6'], [A`البرامج الثلاثة، تشغّلونها على حاسوبكم`, 'w9']].forEach(([m, f], i) => { const k = pop('612', f); if (k > 0) tick(1460, 535 + i * 100, 50 * k, 1); wr(m, 1400, 560 + i * 100, 58, '612', f); });
  wr(A`المحاضرة القادمة: لماذا يصيب أكثر إذا كتب خطواته قبل الجواب؟`, 960, 850, 60, '613', 'w1', { al: 'c', c: K.s });
  bubble(A`لا أعرف`, 960, 960, 76, pop('614', 'w13'), QU); };
export const s6 = [{ n: 'board', from: '601', f: board }, { n: 'road', from: '606', f: road }, { n: 'quiz', from: '607', f: quiz }, { n: 'end', from: '611', f: end }];
