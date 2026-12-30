// s1.js: lines 101-111: three trainings at C = 1e15, x = log10 N = 6, 6.5, 7, losses 2.34, 2.20, 2.26 bits per letter; the parabola L = L_min + kappa (x - x*)^2:
// second difference 0.14 + 0.06 = 2 kappa h^2, h = 1/2, kappa = 0.4; x* - 6.5 = h (0.14 - 0.06) / (2 * 0.20) = 0.1; N_opt = 10^6.6; D_opt = C / (6 N_opt) = 4.2e7; half the optimum loses kappa (log10 2)^2 = 0.036
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, fade, pop, page, head, sumUp, fn, pts, diam, hline, key, tick, valleyPlot, par, VX, VY, AN, LET, READ, MOD } from './kit.js';
const P = 0, XS = 6.6, LMIN = 2.196, XH = 6.6 - Math.log10(2);
const pointsOn = (F, k) => pts(F, VX.map((x, i) => [x, VY[i]]), k, LET, { full: true });
const task = () => { page(P, null); head(1, A`منحنى الحساب الثابت`, '101');
  const F = valleyPlot(260, 330, 860, 560); pointsOn(F, q('101', 'w20', 1.6));
  const k = pop('102', 'w6'); if (k > 0) { hline(F, 2.20, K.s, k); }
  [[6, 2.34, M`0.14`, 'w12'], [7, 2.26, M`0.06`, 'w18']].forEach(([x, y, m, w]) => { const u = pop('102', w); if (u <= 0) return; alpha(cl(u), () => line([[F.X(x), F.Y(2.20)], [F.X(x), F.Y(y)]], { c: MOD, w: 6 })); wr(m, F.X(x) + 24, F.Y((y + 2.20) / 2) + 16, 42, '102', w, { c: MOD }); });
  wr(A`ميزانيّة {m|C=10^{15}}`, 1820, 320, 60, '101', 'w3');
  wr(A`{m|x=\log_{10}N}: لوغاريتم عدد الأوزان`, 1820, 450, 52, '101', 'w14', { c: LET });
  wr(A`{m|\mathcal{L}}: خسارة الاختبار، بتّ لكلّ حرف`, 1820, 550, 52, '102', 'w3', { c: K.s });
  wr(A`أين رأس القطع المكافئ؟`, 1820, 700, 62, '103', 'w1', { c: AN }); wr(A`كم حرف تدريب لكلّ وزن عنده؟`, 1820, 800, 62, '103', 'w9', { c: AN }); wr(A`كم تزيد خسارة نصف الأمثل؟`, 1820, 900, 62, '103', 'w15', { c: AN }); };
const solve = () => { page(P, null);
  wr(M`\mathcal{L}(x)=\mathcal{L}_{\min}+\kappa\,(x-x^*)^2`, 960, 290, 84, '104', 'w2', { al: 'c' });
  wr(A`{m|\mathcal{L}_{\min}}: أقلّ خسارة، {m|x^*}: الرأس، {m|\kappa}: الانحناء`, 960, 400, 54, '104', 'w8', { al: 'c', c: K.s });
  wr(A`الفرق الثاني:`, 1700, 560, 62, '105', 'w1', { c: LET }); wr(M`0.14+0.06=0.20=2\,\kappa\,h^2`, 960, 560, 78, '105', 'w5', { al: 'c' });
  wr(A`الخطوة {m|h=\tfrac12}، إذن {m|\kappa=0.4}`, 960, 680, 66, '105', 'w18', { al: 'c', c: AN });
  wr(A`الرأس يميل نحو الطرف الأقلّ خسارة`, 960, 774, 60, '106', 'w1', { al: 'c', c: LET }); wr(M`x^*-6.5=\frac{h\,(0.14-0.06)}{2\times0.20}=0.1`, 860, 915, 76, '106', 'w7', { al: 'c' });
  wr(M`x^*=6.6`, 1640, 905, 80, '106', 'w26', { al: 'c', c: AN }); };
const result = () => { page(P, null);
  const F = valleyPlot(190, 300, 780, 600); pointsOn(F, 1); fn(F, par, 5.82, 7.18, q('107', 'w1', 1.2), LET, { w: 6 });
  const k = pop('107', 'w1'); diam(F.X(XS), F.Y(LMIN), 22, AN, k); wr(M`x^*`, F.X(XS), F.Y(LMIN) + 66, 44, '107', 'w1', { al: 'c', c: AN });
  const k2 = pop('109', 'w1'); if (k2 > 0) { hline(F, LMIN, K.s, k2); alpha(cl(k2), () => { dot(F.X(XH), F.Y(par(XH)), 16, MOD); }); }
  const k3 = pop('109', 'w6'); if (k3 > 0) alpha(cl(k3), () => line([[F.X(XH), F.Y(LMIN)], [F.X(XH), F.Y(par(XH))]], { c: MOD, w: 6 }));
  wr(M`N_{\rm opt}/2`, F.X(XH) - 26, F.Y(par(XH)) + 52, 40, '109', 'w1', { al: 'r', c: MOD }); wr(M`0.036`, F.X(XH) + 18, F.Y(LMIN) + 50, 38, '109', 'w6', { c: MOD });
  wr(M`N_{\rm opt}=10^{6.6}\approx4\times10^{6}`, 1820, 330, 60, '107', 'w3', { al: 'r', c: AN });
  wr(M`\mathcal{L}_{\min}=2.2-0.004=2.196`, 1820, 430, 56, '107', 'w14', { al: 'r' });
  wr(A`حروف التدريب {m|D_{\rm opt}\approx4.2\times10^{7}}`, 1820, 560, 50, '108', 'w1', { c: READ });
  wr(A`نحو {m|10} حروف لكلّ وزن`, 1820, 650, 52, '108', 'w16', { c: READ });
  wr(A`نصف الأمثل: {m|\Delta\mathcal{L}=\kappa\,(\log_{10}2)^2=0.036}`, 1820, 780, 52, '109', 'w1', { c: MOD });
  wr(A`الحاسوب: مطابقة، ثمّ بحث بين مليوني نقطة`, 1820, 910, 46, '110', 'w3', { c: K.s }); wr(M`x^*=6.60,\ \ \kappa=0.40`, 1820, 995, 54, '110', 'w18', { al: 'r', c: READ });
  if (on('110', 'w18')) tick(1240, 975, 80, q('110', 'w18', .5)); };
const sum1 = () => { page(P, null); const F = valleyPlot(560, 260, 800, 400, 34); pointsOn(F, 1); fn(F, par, 5.82, 7.18, 1, LET, { w: 6 }); diam(F.X(XS), F.Y(LMIN), 20, AN, 1);
  dot(F.X(XH), F.Y(par(XH)), 14, MOD); wr(M`N_{\rm opt}/2`, F.X(XH) - 20, F.Y(par(XH)) + 54, 36, '111', 'w12', { al: 'r', c: MOD });
  sumUp(A`ثلاث نقاط تكفي للرأس`, A`والقاع مسطّح: نصف الحجم يكتب كلّ حرف بنصف التكلفة`, '111', 'w3', 'w8'); };
export const s1 = [{ n: 'task1', from: '101', f: task }, { n: 'solve1', from: '104', f: solve }, { n: 'result1', from: '107', f: result }, { n: 'sum1', from: '111', f: sum1 }];
