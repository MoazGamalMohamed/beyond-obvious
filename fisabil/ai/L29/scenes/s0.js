// s0.js: lines 001-008: the puzzle: the same model on the same questions, 17.7 % and then 78.7 % after one sentence (Kojima et al. 2022); the name «تسلسل الأفكار»; the three questions of the lecture
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, term, tick, cross, model, PAPER, INK, WRI, DIR, QU, BAD } from './kit.js';
const P = 9;
const order = Array.from({ length: 100 }, (_, i) => i).sort((a, b) => (((Math.sin(a * 78.233) * 43758.5453) % 1) + 1) % 1 - (((Math.sin(b * 78.233) * 43758.5453) % 1) + 1) % 1), rank = []; order.forEach((v, i) => { rank[v] = i; });
const ask = () => { page(P, null); const k = fade('001', 'w14'), n = Math.round(lerp(0, 18, q('001', 'w18', 1, v => v)) + 61 * q('003', 'w6', 1.6, v => v)), two = on('002', 'w1');
  if (k > 0) for (let i = 0; i < 100; i++) { const x = 690 - (i % 10) * 58, y = 300 + Math.floor(i / 10) * 58, g = rank[i] < n; dot(x, y, 21 * cl(k * 3 - i / 50), g ? WRI : '#2c434f'); }
  wr(A`{m|100} مسألة حساب بالكلام`, 430, 210, 54, '001', 'w14', { al: 'c', c: K.s });
  if (on('001', 'w18')) { put(A`أصاب في`, 740, 960, 62, { c: WRI, p: q('001', 'w18', .6) }); num(String(n), 420, 962, 92, { al: 'c', c: WRI, p: q('001', 'w18', .5) }); }
  wr(M`17.7\,\%\ \to\ 78.7\,\%`, 430, 1042, 52, '003', 'w8', { al: 'c', c: K.s });
  const s = pop('001', 'w12', .6); if (s > 0) group(1310, 560, Math.min(s, 1.02), () => { rrect(-510, -360, 1020, 700, 18, PAPER, { s: '#b9a878', w: 5 }); });
  if (s >= 1) { const I = { c: INK }; wr(A`مثال: عند سلمى {m|27} تمرة. أعطت منها {m|9}،`, 1780, 280, 54, '001', 'w14', I); wr(A`ثمّ اشترت ضعف ما بقي. كم صار عندها؟`, 1780, 365, 54, '001', 'w16', I);
    const a = two ? 1 - q('002', 'w1', .4) : 1; if (a > 0) { wr(A`الجواب: {m|45}`, 1780, 500, 62, '001', 'w19', { ...I, a }); alpha(a, () => cross(1370, 482, 62, q('001', 'w22', .4))); }
    wr(A`لنفكّر خطوة خطوة.`, 1780, 490, 70, '002', 'w14', { c: '#a35b00' }); wr(M`27-9=18`, 1700, 600, 58, '003', 'w1', { ...I, al: 'r' }); wr(M`2\times18=36`, 1700, 685, 58, '003', 'w2', { ...I, al: 'r' }); wr(M`18+36=54`, 1700, 770, 58, '003', 'w3', { ...I, al: 'r' }); wr(A`الجواب: {m|54}`, 1780, 865, 62, '003', 'w5', I); tick(1360, 846, 62, q('003', 'w6', .4), '#2f8f4a'); }
  wr(M`\text{Let's think step by step.}`, 1310, 975, 58, '9002', .02, { al: 'c', c: QU }); wr(M`\text{T. Kojima et al., NeurIPS (2022)}`, 1310, 1045, 40, '001', 'w9', { al: 'c', c: K.s }); };
const cot = () => { page(P, null); term(A`تسلسل الأفكار`, M`\text{chain of thought}`, 1820, 260, 108, '004', 'w8', { id2: '9004', f2: .02 });
  [[A`لم يتغيّر فيه وزن واحد`, 'w1'], [A`لا معلومة جديدة من الخارج`, 'w6'], [A`وهذه الخطوات كتبها هو`, 'w10']].forEach(([m, f], i) => { const y = 450 + i * 125, k = pop('005', f); if (k > 0) tick(1780, y - 20, 50 * k, 1); wr(m, 1710, y, 66, '005', f); });
  model(480, 900, 300, 62, 4, () => pop('004', 'w1', .6)); const u = q('005', 'w14', 1.4, v => v); if (u > 0) { line([[480, 470], [480, 400], [840, 400], [840, 868], [730, 868]], { c: QU, w: 9, p: u }); if (u >= 1) arrow(770, 868, 700, 868, { c: QU, w: 9, h: 26 }); }
  wr(A`فكيف ينفعه أن يقرأ ما كتبه؟`, 1820, 960, 74, '005', 'w14', { c: QU }); };
const qs = () => { page(P, null); wr(A`ثلاثة أسئلة`, 960, 210, 84, '006', 'w1', { al: 'c', c: QU });
  [['006', 'w4', [A`ماذا تعطيه`, A`الكتابة؟`], 1590], ['007', 'w1', [A`وإذا أخطأ`, A`في خطوة؟`], 960], ['008', 'w1', [A`وهل يتعلّم خطوات صحيحة،`, A`ونحن لا نفحص`, A`إلّا جوابه الأخير؟`], 330]].forEach(([id, f, L, x]) => { const k = pop(id, f, .5); if (k <= 0) return; alpha(cl(k), () => { rrect(x - 290, 370, 580, 400, 26, '#122730', { s: QU, w: 6 }); L.forEach((m, i) => put(m, x, 609 - (L.length - 1) * 59 + i * 118, 70, { al: 'c', c: QU })); }); }); };
export const s0 = [{ n: 'ask', from: '001', f: ask }, { n: 'cot', from: '004', f: cot }, { n: 'qs', from: '006', f: qs }];
