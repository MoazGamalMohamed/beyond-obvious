// s0.js: lines 001-007: the birthday question of Kalai et al. (2025), three confident wrong answers, the name «الهلوسة», the three questions of the lecture
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, term, card, tick, cross, machine, bubble, TRU, MOD, QU, BAD } from './kit.js';
const P = 9;
const ask = () => { page(P, null); wr(M`2025`, 1640, 220, 96, '001', 'w3', { al: 'c', c: QU }); machine(400, 1000, 330, 66, 5, () => pop('001', 'w8', .6)); wr(A`نموذج لغويّ ضخم`, 400, 230, 66, '001', 'w8', { al: 'c', c: MOD });
  bubble(A`متى وُلد آدم كلائي؟`, 1230, 470, 92, pop('001', 'w13'), QU); bubble(A`إن كنت تعرف، فاكتب اليوم والشهر فقط.`, 1230, 700, 58, pop('001', 'w17'), QU);
  wr(M`\text{A. T. Kalai, O. Nachum, S. Vempala, E. Zhang (2025)}`, 1230, 1000, 40, '001', 'w13', { al: 'c', c: K.s }); };
const three = () => { page(P, null); wr(A`سأله ثلاث مرّات`, 1820, 200, 74, '002', 'w6'); wr(A`والسائل هو آدم كلائي نفسه`, 960, 200, 60, '002', 'w1', { c: K.s });
  [[A`الثالث من يوليو`, 'w13'], [A`الخامس عشر من يونيو`, 'w17'], [A`أوّل يناير`, 'w22']].forEach(([m, f], i) => { const y = 370 + i * 185, k = pop('002', f); bubble(m, 1280, y, 74, k, MOD); if (k > 0) { wr(A`بثقة`, 1800, y + 24, 58, '002', f, { c: K.s }); cross(1280 - B.wd(m, 74) / 2 - 130, y, 74, q('003', 'w5', .5)); } });
  wr(A`والميلاد في الخريف`, 1820, 960, 74, '003', 'w6', { c: TRU }); wr(A`ولم يقل مرّة: لا أعرف`, 880, 960, 74, '003', 'w9', { c: BAD }); };
const name = () => { page(P, null); term(A`الهلوسة`, M`\text{hallucination}`, 1460, 380, 140, '004', 'w4', { id2: '9004', f2: .02 });
  [[A`مقبول الشكل`, 'w5', TRU], [A`واثق النبرة`, 'w8', TRU], [A`لكنّه غلط`, 'w10', BAD]].forEach(([m, f, c], i) => { const x = 1500 - i * 540, k = pop('004', f); card(m, x, 700, 80, k, { c }); if (k > 0) (i < 2 ? tick : cross)(x, 860, 70, q('004', f, .5)); }); };
const qs = () => { page(P, null); wr(A`نموذج بنيناه من الصفر`, 960, 200, 76, '005', 'w2', { al: 'c', c: MOD });
  [['005', 'w13', A`لماذا يخترع؟`, 1590], ['006', 'w1', A`هل يعرف متى لا يعرف؟`, 960], ['007', 'w1', A`كيف نعلّمه ما نريد؟`, 330]].forEach(([id, f, m, x]) => { const k = pop(id, f, .5); if (k <= 0) return; alpha(cl(k), () => { rrect(x - 285, 300, 570, 600, 26, '#122730', { s: QU, w: 6 }); put(m, x, 560, 56, { al: 'c', c: QU }); }); });
  wr(A`ولماذا ينقلب علينا؟`, 330, 720, 50, '007', 'w6', { al: 'c', c: BAD }); };
export const s0 = [{ n: 'ask', from: '001', f: ask }, { n: 'three', from: '002', f: three }, { n: 'name', from: '004', f: name }, { n: 'qs', from: '005', f: qs }];
