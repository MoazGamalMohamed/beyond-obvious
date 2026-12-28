// s6.js: lines 601-610: three answers, pi_ref = (0.5, 0.3, 0.2), rewards r = (0, 1, 2), beta = 1; J(pi) = E_pi[r] - beta KL(pi || pi_ref); the best is Boltzmann pi* = pi_ref e^(r/beta) / Z:
// products 0.5, 0.82, 1.48, Z = 2.79, pi* = (0.18, 0.29, 0.53); J* = beta ln Z = 1.03, staying 0.70, jumping 2 - ln 5 = 0.39; limits of beta; climbing J from a far start agrees
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, fade, pop, page, head, sumUp, tick, scale, SIM, AN, OLDC, NEWC, BAD, LET } from './kit.js';
const P = 5, PR = [0.5, 0.3, 0.2], PI = [0.179, 0.292, 0.529];
// bars of the three answers from right to left at x0, bottom y0; old grey, and the new green beside it when kn > 0
const answers = (x0, y0, k, kn = 0, kr = 1) => PR.forEach((p, i) => { const x = x0 - i * 260, u = cl(k * 3 - i); if (u <= 0) return; const h = 640 * p * u; rrect(x - 90, y0 - h, 80, h, 6, OLDC); B.num(p.toFixed(1), x - 50, y0 - h - 20, 40, { al: 'c', c: OLDC });
  if (kn > 0) { const h2 = 640 * PI[i] * cl(kn); rrect(x, y0 - h2, 80, h2, 6, NEWC); if (kn >= 1) B.num(PI[i].toFixed(2), x + 40, y0 - h2 - 20, 40, { al: 'c', c: NEWC }); }
  if (kr > 0) put(M`r=` , x - 30, y0 + 60, 40, { al: 'r', c: K.s, a: cl(kr) }), B.num(String(i), x - 10, y0 + 60, 44, { al: 'l', c: AN }); });
const task = () => { page(P, null); head(6, A`المكافأة والتباعد`, '601'); answers(1000, 780, q('601', 'w3', 1.2), 0, pop('601', 'w15'));
  wr(A`النموذج القديم {m|\pi_{\mathrm{ref}}}`, 1820, 360, 56, '601', 'w5', { c: OLDC }); wr(A`المكافأة {m|r}`, 1820, 450, 56, '601', 'w15', { c: AN });
  wr(M`J(\pi)=\mathbb{E}_{\pi}[r]-\beta\,\mathrm{KL}(\pi\,\|\,\pi_{\mathrm{ref}})`, 1820, 580, 56, '602', 'w1', { al: 'r' }); wr(A`{m|\beta=1}: وزن التباعد`, 1820, 670, 52, '602', 'w22', { c: K.s });
  wr(A`أفضل {m|\pi}؟ وكم {m|J}؟`, 1820, 820, 58, '602', 'w24', { c: AN }); wr(A`قارن: البقاء على القديم، والقفز إلى أفضل جواب`, 1820, 910, 50, '602', 'w30', { c: AN }); };
const solve = () => { page(P, null); answers(900, 820, 1, q('605', 'w1', 1));
  wr(M`\pi^*(y)=\frac{\pi_{\mathrm{ref}}(y)\,e^{r(y)/\beta}}{Z}`, 1820, 350, 64, '603', 'w2', { al: 'r', c: NEWC }); wr(A`توزيع بولتزمان، و{m|Z}: دالّة التجزئة`, 1820, 470, 50, '603', 'w6', { c: K.s });
  wr(M`0.5\times1,\ \ 0.3\,e,\ \ 0.2\,e^2`, 1820, 590, 56, '604', 'w1', { al: 'r' }); wr(M`=0.5,\ \ 0.82,\ \ 1.48`, 1820, 670, 56, '604', 'w12', { al: 'r' }); wr(M`Z=2.79`, 1820, 760, 60, '604', 'w20', { al: 'r', c: AN });
  wr(M`\pi^*=(0.18,\ 0.29,\ 0.53)`, 1820, 870, 60, '605', 'w1', { al: 'r', c: NEWC }); wr(A`أكثرها للأفضل، ولا يترك الآخرين`, 1820, 960, 48, '605', 'w11', { c: K.s }); };
const hb = (m, v, y, c, k) => { if (k <= 0) return; const w = 560 * v * cl(k); rrect(1060 - w, y - 40, w, 64, 8, c); put(m, 1820, y + 12, 52, { c: K.w, a: cl(k * 2) }); };
const compare = () => { page(P, null);
  hb(A`بولتزمان: {m|J(\pi^*)=\beta\ln Z=1.03}`, 1.03, 360, NEWC, pop('606', 'w1')); hb(A`البقاء: {m|J=0.70}`, 0.70, 500, OLDC, pop('606', 'w14')); hb(A`القفز: {m|J=2-\ln5=0.39}`, 0.39, 640, BAD, pop('607', 'w1'));
  wr(M`\beta\to\infty:\ \ \pi^*\to\pi_{\mathrm{ref}}`, 700, 820, 58, '608', 'w2', { al: 'c', c: OLDC }); wr(A`{m|\beta\to0}: إلى أفضل جواب`, 1500, 830, 54, '608', 'w10', { al: 'c', c: BAD });
  wr(A`الصعود على التدرّج بلا صيغة:`, 1820, 970, 46, '609', 'w3', { c: K.s }); wr(M`\pi=(0.18,\ 0.29,\ 0.53),\ \ J=1.03`, 1240, 975, 50, '609', 'w12', { al: 'r', c: NEWC });
  if (on('609', 'w12')) tick(470, 950, 66, q('609', 'w12', .5)); };
const sum6 = () => { page(P, null); answers(1100, 700, 1, 1, 0); sumUp(A`لا البقاء أفضل، ولا القفز: الأفضل توازن بينهما`, A`المكافأة تشدّ، والتباعد يمسك بالقديم، و{m|\beta} يقرّر`, '610', 'w3', 'w15'); };
export const s6 = [{ n: 'task6', from: '601', f: task }, { n: 'solve6', from: '603', f: solve }, { n: 'cmp6', from: '606', f: compare }, { n: 'sum6', from: '610', f: sum6 }];
