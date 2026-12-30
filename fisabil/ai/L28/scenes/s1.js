// s1.js: lines 101-112: calibration; the surprise is a proper scoring rule (proof for two answers); overconfidence increases the expected surprise; the reliability diagram and the expected calibration error of the Lecture 24 model at three temperatures
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, term, tick, cross, target, plot, SIM, trace, key, TRU, MOD, PRX, IDK, QU, BAD } from './kit.js';
const P = 0, C = SIM.calib;
const honest = () => { page(P, null); wr(A`هل احتمالات النموذج صحيحة؟`, 960, 200, 80, '101', 'w4', { al: 'c', c: QU });
  const k = q('102', 'w17', 1.4, v => v), h = q('102', 'w21', .8, v => v);
  for (let i = 0; i < 1000; i++) { if (i >= 1000 * k) break; const right = ((Math.sin(i * 12.9898 + 4.1) * 43758.5453) % 1 + 1) % 1 < .7, x = 1790 - (i % 40) * 22, y = 300 + Math.floor(i / 40) * 22; dot(x, y, 8, h > 0 ? (right ? TRU : BAD) : K.s, { a: h > 0 && !right ? lerp(1, .75, h) : 1 }); }
  const [a] = wr(A`أعطى:`, 860, 360, 66, '102', 'w12'); wr(M`0.7`, a - 20, 360, 66, '102', 'w13', { al: 'r', c: MOD });
  wr(A`في {m|1000} موضع`, 860, 470, 66, '102', 'w17'); const [b] = wr(A`أصاب في`, 860, 580, 66, '102', 'w21', { c: TRU }); wr(M`700`, b - 20, 580, 66, '102', 'w23', { al: 'r', c: TRU });
  wr(A`عند كلّ احتمال: نسبة الصواب تساوي الاحتمال`, 1820, 900, 64, '103', 'w5');
  term(A`المعايرة`, M`\text{calibration}`, 1820, 1010, 64, '103', 'w15', { id2: '9103', f2: .02 }); };
const proof = () => { page(P, null); wr(A`نبرهن:`, 1820, 200, 68, '104', 'w6', { c: QU });
  const L = (m, e, y, id, f, g, o = {}) => { const [x0] = wr(m, 1820, y, 60, id, f); wr(e, x0 - 24, y, o.z ?? 66, id, g ?? f, { al: 'r', c: o.c ?? K.w }); };
  L(A`الاحتمال الحقيقيّ للجواب الأوّل`, M`p`, 290, '104', 'w12', 'w16', { c: TRU }); L(A`والاحتمال الذي يعطيه النموذج`, M`q`, 375, '104', 'w18', 'w22', { c: MOD });
  L(A`المفاجأة:`, M`-\ln q(y)`, 470, '105', 'w6', 'w17'); L(A`قيمتها المتوقّعة:`, M`S(q)=-p\ln q-(1-p)\ln(1-q)`, 575, '105', 'w18', 'w20', { z: 72 });
  L(A`نشتقّ ونساوي بالصفر:`, M`\frac{dS}{dq}=-\frac{p}{q}+\frac{1-p}{1-q}=0`, 705, '106', 'w1', 'w5', { z: 72 });
  wr(M`\frac{p}{q}=\frac{1-p}{1-q}`, 1500, 875, 72, '106', 'w8', { al: 'c' }); wr(M`\Longrightarrow\quad q=p`, 900, 875, 84, '106', 'w19', { al: 'c', c: QU }); target(560, 845, 34, q('107', 'w3', .6));
  term(A`قاعدة تقييم صادقة`, M`\text{proper scoring rule}`, 1820, 1030, 64, '107', 'w20', { id2: '9107', f2: .02 }); };
const S = (p, x) => -p * Math.log(x) - (1 - p) * Math.log(1 - x);
const scale = () => { page(P, null); wr(A`الثقة الزائدة تزيد الخسارة`, 1820, 200, 80, '108', 'w19', { c: QU }); const k = fade('108', -.02);
  const F = plot(240, 290, 980, 620, [.3, 1, .5, 1.5], { gx: [[.5, M`0.5`], [.7, M`0.7`], [.9, M`0.9`]], gy: [[.6, M`0.6`], [1, M`1.0`], [1.4, M`1.4`]], x: M`q`, y: M`S(q)`, z: 46, p: k });
  if (k <= 0) return; trace(F, Array.from({ length: 141 }, (_, i) => { const x = .3 + .69 * i / 140; return [x, S(.7, x)]; }), q('108', 'w1', 1.2, v => v), { c: K.w, w: 7 }); key(M`p=0.7`, F.x + 420, F.y + 70, K.w, k);
  const a = pop('108', 'w6'), b = pop('108', 'w18'); if (b > 0) { dot(F.X(.7), F.Y(S(.7, .7)), 16 * b, TRU); } if (a > 0) { dot(F.X(.9), F.Y(S(.7, .9)), 16 * a, BAD); }
  const d = q('108', 'w15', .8); if (d > 0) { line([[F.X(.9) + 40, F.Y(S(.7, .7))], [F.X(.9) + 40, F.Y(S(.7, .7)) + (F.Y(S(.7, .9)) - F.Y(S(.7, .7))) * d]], { c: BAD, w: 6 }); line([[F.X(.7), F.Y(S(.7, .7))], [F.X(.9) + 52, F.Y(S(.7, .7))]], { c: K.s, w: 3, dash: [10, 10] }); }
  wr(A`من أعطى {m|0.7}، والاحتمال الحقيقيّ {m|0.7}`, 1820, 470, 47, '108', 'w17', { c: TRU }); wr(A`من أعطى {m|0.9}، والاحتمال الحقيقيّ {m|0.7}`, 1820, 580, 47, '108', 'w4', { c: BAD }); wr(A`مفاجأته المتوقّعة أكبر`, 1820, 690, 60, '108', 'w12', { c: BAD }); };
const pts = (F, k, c, f) => { if (k <= 0) return; C[k].pts.forEach(([x, y, s], i) => { const u = cl(f * C[k].pts.length - i); if (u > 0) dot(F.X(x), F.Y(y), (8 + 40 * Math.sqrt(s)) * u, c, { a: .9 }); }); };
const reliab = () => { page(P, null); const k = fade('109', 'w19');
  const F = plot(180, 250, 700, 700, [0, 1, 0, 1], { gx: [[0, M`0`], [.5, M`0.5`], [1, M`1`]], gy: [[0, M`0`], [.5, M`0.5`], [1, M`1`]], x: A`الثقة {m|c}`, y: A`نسبة الصواب`, z: 44, lz: 50, p: k });
  if (k > 0) line([[F.X(0), F.Y(0)], [F.X(1), F.Y(1)]], { c: K.s, w: 4, dash: [14, 12], p: q('110', 'w10', .8, v => v) });
  pts(F, '1.0', MOD, q('110', 'w4', 1.2, v => v)); pts(F, '0.5', PRX, q('111', 'w10', 1, v => v)); pts(F, '2.0', IDK, q('111', 'w20', 1, v => v));
  wr(A`نموذج المحاضرة {m|24}`, 1820, 250, 64, '109', 'w4'); wr(A`{m|51\,200} موضع من نصّ لم يره، مقسومة بحسب الثقة`, 1820, 340, 50, '109', 'w9', { c: K.s });
  term(A`خطأ المعايرة المتوقّع`, M`\text{ECE}`, 1820, 470, 56, '110', 'w22', { id2: '9110', f2: .02 });
  [['1.0', M`\tau=1`, A`النموذج كما تدرّب`, MOD, '110', 'w22'], ['0.5', M`\tau=0.5`, A`الثقة أكبر من الصواب`, PRX, '111', 'w14'], ['2.0', M`\tau=2`, A`الثقة أصغر من الصواب`, IDK, '111', 'w24']].forEach(([t, m, a, c, id, f], i) => { const y = 590 + i * 120, u = pop(id, f); if (u <= 0) return; dot(1790, y - 18, 18 * u, c); put(m, 1750, y, 56, { al: 'r', c, p: u }); put(a, 1500, y, 44, { p: u }); num(C[t].ece.toFixed(2), 980, y, 56, { al: 'l', c, p: u }); });
  wr(A`درجة الحرارة {m|\tau} من المحاضرة {m|25}`, 1820, 960, 48, '111', 'w3', { c: K.s }); };
const so = () => { page(P, null); const k = pop('112', 'w5'); if (k > 0) tick(1700, 330, 90 * k, 1); wr(A`النموذج المدرّب على النصّ معاير`, 1600, 360, 84, '112', 'w1', { c: TRU });
  wr(A`احتمالاته صحيحة`, 1600, 560, 84, '112', 'w6'); wr(A`فمن أين تأتي الهلوسة؟`, 960, 820, 120, '112', 'w8', { al: 'c', c: QU }); };
export const s1 = [{ n: 'honest', from: '101', f: honest }, { n: 'proof', from: '104', f: proof }, { n: 'scale', from: '108', f: scale }, { n: 'reliab', from: '109', f: reliab }, { n: 'so', from: '112', f: so }];
