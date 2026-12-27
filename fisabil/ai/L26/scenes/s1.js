// s1.js: lines 101-109: what the model knows, q(x_t | x_<t); the prompt; few-shot prompting and in-context learning; 0 right answers of 400 with k = 0, 1, 3 solved examples; what it writes instead; why (only the beginning of copying, Lecture 24); GPT-3 and the size it needs
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, term, card, tick, cross, bubble, SIM, QU, ANS, OLD, BAD, PAPER, INK } from './kit.js';
const P = 0;
const paper = (x0, y0, w, h, k) => { if (k <= 0) return; alpha(cl(k), () => rrect(x0, y0, w, h, 18, PAPER, { s: '#b9a878', w: 4 })); };
const prompt = () => { page(P, null); wr(A`هل يكفي أن نسأل؟`, 960, 210, 84, '101', 'w6', { al: 'c', c: QU });
  wr(A`النموذج يعرف شيئًا واحدًا:`, 1820, 350, 60, '102', 'w1'); wr(M`q_\theta(x_t\mid x_{<t})`, 1820, 470, 84, '102', 'w5', { al: 'r', c: K.c }); wr(A`احتمال الحرف {m|x_t} بعد ما قبله`, 1180, 465, 54, '102', 'w6', { c: K.s });
  wr(A`والنصّ الذي نكتبه له قبل أن يكمل:`, 1820, 610, 60, '102', 'w11'); paper(900, 670, 920, 140, fade('102', 'w11'));
  wr(A`مثنّى زرمبوق هو`, 1780, 765, 64, '102', 'w13', { c: INK }); const u = fade('102', 'w16'); if (u > 0) { arrow(880, 740, 700, 740, { c: K.s, w: 6, h: 22, p: u }); put(M`?`, 640, 765, 70, { al: 'c', c: K.c, a: u }); }
  term(A`الأمر`, M`\text{the prompt}`, 1820, 960, 100, '102', 'w19', { id2: '9102', f2: .02 }); };
const shots = () => { page(P, null); wr(A`نضع في الأمر أمثلة محلولة، ثمّ نسأل`, 1820, 200, 62, '103', 'w1'); paper(720, 250, 1100, 330, fade('103', 'w4'));
  wr(A`مثنّى كتاب هو كتابان.`, 1770, 340, 62, '103', 'w6', { c: INK }); wr(A`مثنّى شجرة هو شجرتان.`, 1770, 430, 62, '103', 'w8', { c: INK }); wr(A`مثنّى زرمبوق هو`, 1770, 520, 62, '103', 'w10', { c: '#9a6a00' });
  wr(A`{m|k}: عدد الأمثلة المحلولة`, 660, 400, 50, '103', 'w4', { al: 'r', c: K.s });
  term(A`الأمر بأمثلة قليلة`, M`\text{few-shot prompting}`, 1820, 690, 70, '103', 'w14', { id2: '9103', f2: .02 });
  wr(A`يتعلّم من الأمر نفسه،`, 1820, 820, 58, '104', 'w1'); wr(A`ولا يتغيّر فيه وزن واحد`, 1220, 820, 58, '104', 'w5', { c: BAD });
  term(A`التعلّم السياقيّ`, M`\text{in-context learning}`, 1820, 960, 70, '104', 'w12', { id2: '9104', f2: .02 }); };
const zero = () => { page(P, null); wr(A`النتيجة في {m|400} سؤال`, 960, 210, 76, '105', 'w1', { al: 'c', c: QU });
  [[M`k=0`, 'w2', 1500], [M`k=1`, 'w4', 960], [M`k=3`, 'w6', 420]].forEach(([m, f, x]) => { const k = pop('105', f); if (k <= 0) return; alpha(cl(k), () => rrect(x - 220, 300, 440, 290, 22, '#122730', { s: K.s, w: 4 })); put(m, x, 400, 66, { al: 'c', c: K.c, a: cl(k) }); });
  [1500, 960, 420].forEach((x, i) => wr(M`0/400`, x, 530, 76, '105', 'w8', { al: 'c', c: BAD }));
  wr(A`ومع الأمثلة الثلاثة كتب:`, 1820, 730, 58, '106', 'w1'); const k = pop('106', 'w5'); bubble(A`من المسلمين`, 1000, 715, 70, k, K.c); if (k > 0) cross(700, 715, 64, q('106', 'w7', .5));
  wr(A`رأى الأمثلة في نافذته، وأكمل كما تكمل الموسوعة`, 960, 950, 60, '106', 'w7', { al: 'c', c: OLD }); };
const copy = () => { page(P, null); wr(A`المحاضرة {m|24}: وجدنا فيه بداية النسخ فقط`, 1820, 210, 58, '107', 'w3', { c: K.s });
  wr(A`والتعلّم من الأمثلة يحتاج خطوتين:`, 1820, 320, 58, '107', 'w12'); card(A`ينسخ النمط`, 1420, 440, 62, pop('107', 'w17')); const u = pop('107', 'w20'); card(A`ثمّ يطبّقه على كلمة جديدة`, 720, 440, 62, u); if (u > 0) arrow(1210, 440, 1100, 440, { c: K.s, w: 7, h: 26 });
  wr(A`{m|2020}: النموذج الضخم {m|\text{GPT-3}}`, 1820, 610, 62, '108', 'w1', { c: QU }); wr(A`تعلّم من الأمثلة التي في الأمر، وكبرت القدرة مع حجمه`, 1820, 700, 54, '108', 'w12');
  wr(A`ونموذجنا أصغر منه بأكثر من {m|3\times10^{4}} مرّة`, 1820, 800, 56, '108', 'w22', { c: BAD });
  wr(A`فالسؤال وحده لا يكفي نموذجًا صغيرًا:`, 1820, 950, 62, '109', 'w1'); wr(A`يجب أن نغيّر الأوزان`, 700, 950, 70, '109', 'w7', { c: QU }); };
export const s1 = [{ n: 'prompt', from: '101', f: prompt }, { n: 'shots', from: '103', f: shots }, { n: 'zero', from: '105', f: zero }, { n: 'copy', from: '107', f: copy }];
