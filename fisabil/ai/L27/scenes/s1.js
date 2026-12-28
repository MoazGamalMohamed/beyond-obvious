// s1.js: lines 101-107: the price of training. Forward: one multiplication and one addition per weight per letter (2 FLOP); backward: two slopes per multiplication (4 FLOP); C = 6ND;
// counted by torch's own counter in four models (forward exactly 2 per matrix weight, backward exactly twice); the attention term; our largest training 3x10^15 (about 4 hours), Llama 3 3.8x10^25
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, term, card, tick, under, SIM, QU, OPS, SIZE, DATA, BC, LG } from './kit.js';
const P = 0;
const ops = () => { page(P, null); wr(A`تكلفة التدريب {m|\text{(training cost)}}`, 960, 190, 80, '101', 'w4', { al: 'c', c: QU });
  wr(A`إلى الأمام: ضربة وجمعة لكلّ وزن في كلّ حرف`, 1820, 340, 54, '102', 'w1'); wr(M`y\ \leftarrow\ y+w\,x`, 520, 340, 84, '102', 'w6', { al: 'c', c: SIZE }); wr(A`عمليّتان`, 1820, 430, 54, '102', 'w15', { c: OPS });
  term(A`عمليّة بالفاصلة العائمة`, M`\text{floating-point operation, FLOP}`, 1820, 530, 52, '102', 'w16', { id2: '9102', f2: .02 });
  wr(A`الانتشار العكسيّ: ميلان لكلّ ضربة`, 1820, 670, 54, '103', 'w1'); wr(M`\text{backpropagation}`, 1820, 728, 42, '103', 'w2', { al: 'r', c: SIZE }); wr(M`\frac{\partial\mathcal{L}}{\partial w}=\delta\,x,\qquad \frac{\partial\mathcal{L}}{\partial x}=\delta\,w`, 560, 690, 70, '103', 'w7', { al: 'c', c: SIZE });
  wr(M`\delta=\partial\mathcal{L}/\partial y`, 560, 800, 44, '103', 'w7', { al: 'c', c: K.s }); wr(A`ضعف الأمام: أربع عمليّات`, 1820, 812, 54, '103', 'w17', { c: OPS });
  wr(M`C\approx 6\,N\,D`, 960, 930, 116, '104', 'w9', { al: 'c', c: OPS });
  wr(A`{m|C}: الحساب، {m|N}: عدد الأوزان، {m|D}: عدد الحروف المقروءة`, 960, 1040, 46, '104', 'w13', { al: 'c', c: K.s }); };
const CT = SIM.count, R = SIM.big; const NM = [M`1.1\times10^{5}`, M`8.1\times10^{5}`, M`4.8\times10^{6}`, M`2.5\times10^{7}`];   // the four counted shapes, N as in results/law.json
const EX = [M`10^{14}`, M`10^{16}`, M`10^{18}`, M`10^{20}`, M`10^{22}`, M`10^{24}`, M`10^{26}`];
const count = () => { page(P, null); wr(A`عددناها بعدّاد المكتبة التي ندرّب بها`, 1820, 200, 62, '105', 'w1');
  const X = [1700, 1250, 800, 380]; [[A`الأوزان`, M`N`], [A`إلى الأمام لكلّ وزن`, M`\frac{F_{\rm fwd}-4n_\ell Td}{N_{\rm mat}}`], [A`الرجوع على الأمام`, M`\frac{F_{\rm back}}{F_{\rm fwd}}`]].forEach(([a, m], j) => { wr(a, X[j], 320, 40, '105', 'w7', { al: 'c', c: K.s }); wr(m, X[j], 400, 44, '105', 'w7', { al: 'c', c: K.s }); });
  CT.forEach((r, i) => { const y = 500 + i * 80, k = pop('105', 'w9', .4 + i * .2); if (k <= 0) return; alpha(cl(k), () => { put(NM[i], X[0], y, 44, { al: 'c', c: SIZE });
    B.num(((r.forward - 4 * r.L * 128 * r.d) / r.N_matrix).toFixed(2), X[1], y, 44, { al: 'c', c: OPS }); B.num(r.back_over_fwd.toFixed(2), X[2], y, 44, { al: 'c', c: OPS }); }); });
  wr(A`بالضبط`, X[3], 620, 54, '105', 'w15', { al: 'c', c: K.g }); const kt = pop('105', 'w18'); if (kt > 0) tick(X[3], 700, 60, kt);
  wr(A`ويضاف شيء صغير حين ينظر كلّ حرف إلى ما قبله:`, 1820, 870, 50, '106', 'w1', { c: K.s }); wr(M`C=(6N+6\,n_\ell\,T\,d)\,D`, 560, 870, 56, '106', 'w5', { al: 'c', c: OPS });
  wr(A`{m|n_\ell}: الطبقات، {m|T}: طول السياق، {m|d}: طول السهم`, 960, 960, 40, '106', 'w8', { al: 'c', c: K.s }); };
const scale = () => { page(P, null); wr(A`من تدريباتنا إلى العمالقة`, 960, 200, 76, '106', 'w11', { al: 'c', c: QU });
  const x0 = 220, x1 = 1700, Xc = v => x0 + (v - 14) / (26 - 14) * (x1 - x0), y = 560, k = pop('106', 'w11', 1); if (k > 0) { line([[x0, y], [lerp(x0, x1, k), y]], { c: K.s, w: 6 }); for (let e = 14; e <= 26; e += 2) if (Xc(e) <= lerp(x0, x1, k)) { line([[Xc(e), y - 16], [Xc(e), y + 16]], { c: K.s, w: 4 }); put(EX[(e - 14) / 2], Xc(e), y + 70, 40, { al: 'c', c: K.s }); } }
  const ku = pop('106', 'w13'); if (ku > 0) { line([[Xc(14), y - 50], [Xc(LG(3e15)), y - 50]], { c: OPS, w: 16, p: ku }); dot(Xc(LG(3e15)), y - 50, 16, OPS); }
  wr(A`أكبر تدريباتنا: نحو أربع ساعات على حاسوب عاديّ`, 380, 440, 44, '106', 'w19', { al: 'l', c: OPS }); wr(M`3\times10^{15}`, 380, 380, 52, '106', 'w13', { al: 'l', c: OPS });
  const kl = pop('107', 'w11', 1.2); if (kl > 0) { line([[Xc(LG(3e15)), y - 50], [lerp(Xc(LG(3e15)), Xc(LG(R.llama3_C)), kl), y - 50]], { c: K.p, w: 16 }); if (kl >= 1) dot(Xc(LG(R.llama3_C)), y - 50, 16, K.p); }
  wr(A`لاما {m|3} من ميتا ({m|2024})`, 1820, 330, 52, '107', 'w2', { c: K.p }); wr(M`3.8\times10^{25}`, 1820, 420, 60, '107', 'w11', { al: 'r', c: K.p });
  wr(A`أكثر من {m|10^{10}} ضعف`, 960, 800, 76, '107', 'w19', { al: 'c', c: QU }); wr(A`{m|4\times10^{11}} وزن، و{m|1.6\times10^{13}} قطعة`, 960, 910, 48, '107', 'w19', { al: 'c', c: K.s }); };
export const s1 = [{ n: 'ops', from: '101', f: ops }, { n: 'count', from: '105', f: count }, { n: 'scale', from: '106', cue: 'w11', f: scale }];
