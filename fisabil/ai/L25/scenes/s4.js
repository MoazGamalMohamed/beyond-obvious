// s4.js: lines 401-409: the tail (about 30 letters under 0.01, 0.034 in all, at every place); 300 letters escape it with probability 3.1e-5; top-k sampling;
// k = 3: few kinds of words, k = 10: the odd letter comes back; a fixed number does not suit every place (17 letters after «ال», under 4 inside a word, one letter in 4 places of 10);
// nucleus sampling (top-p); at p = 0.9: real words 0.96, repetition under 0.01, tau = 0.7 repeats twice as much; the plane of all the ways; Holtzman 2020 and Meister 2023
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, term, card, tick, cross, bubble, strip, plot, hline, curve, key, bars, under, SIM, QU, REAL, GRE, HOT, TAIL, NUC, GREY, PAPER, INK } from './kit.js';
const P = 3;
const W = SIM.ways, R = SIM.real, N = SIM.nucleus; const LG = Math.log10;
const PZ = SIM.puzzle, FA = PZ.first_all.p, AL = PZ.after_al.p, IN = PZ.inside.p;      // whole distributions of our model (tau = 1, sorted), at three real places
// vertical bars of a sorted distribution v, right to left, width w each; linear height H for p = top, or log height if lg = [lo exponent]; colour by col(i, p)
const vbars = (v, x, y0, w, H, top, k, col, lg = 0, n = 38) => { v.slice(0, n).forEach((p, i) => { const u = cl(k * v.length / 8 - i / 8); if (u <= 0) return; const h = lg ? Math.max(3, H * (Math.log10(Math.max(p, 1e-12)) - lg) / -lg * u) : Math.max(3, H * p / top * u); rrect(x - i * (w + Math.round(w * .3)) - w, y0 - h, w, h, 3, col(i, p)); }); };
const kept = (v, p) => { let c = 0, n = 0; while (c < p && n < v.length) { c += v[n]; n++; } return n; };
const tail = () => { page(P, null); wr(A`كيف نمنع الحرف الشاذّ؟`, 960, 200, 80, '401', 'w4', { al: 'c', c: QU });
  const k = q('402', 'w1', 1.5), x = 1760, y0 = 640, H = 330, lo = -6; vbars(FA, x, y0, 26, H, 1, k, (i, p) => p < .01 ? TAIL : K.c, lo);
  const ka = pop('402', 'w1'); if (ka > 0) alpha(cl(ka), () => { [[0, M`1`], [-2, M`10^{-2}`], [-4, M`10^{-4}`], [-6, M`10^{-6}`]].forEach(([e, m]) => { const y = y0 - H * (e - lo) / -lo; line([[x + 6, y], [x + 22, y]], { c: K.s, w: 3 }); put(m, x + 34, y + 14, 38, { al: 'l', c: K.s }); }); const y1 = y0 - H * (-2 - lo) / -lo; for (let xx = x - 38 * 34; xx < x; xx += 30) line([[xx, y1], [xx + 15, y1]], { c: K.y, w: 3 }); put(A`في بدايتنا، {m|\tau=1}`, 640, 300, 44, { c: K.s }); });
  wr(A`ذيل التوزيع: نحو {m|30} حرفًا، كلّ منها أقلّ من {m|0.01}`, 1820, 740, 54, '402', 'w2', { c: TAIL }); wr(A`ومجموعها {m|0.034} عند كلّ حرف`, 1820, 830, 54, '402', 'w14', { c: TAIL });
  wr(A`احتمال أن تمرّ {m|300} حرف بلا حرف منه:`, 1820, 950, 54, '403', 'w1'); wr(M`\prod_{n=1}^{300}(1-t_n)=3.1\times10^{-5}`, 620, 950, 60, '403', 'w11', { al: 'c', c: K.c });
  wr(A`فالشاذّ يأتي حتمًا، وحرف واحد يكسر الكلمة`, 1820, 1045, 50, '403', 'w22', { c: QU }); };
const topk = () => { page(P, null); wr(A`الحلّ الأوّل: نبقي أعلى {m|k} من الحروف`, 1820, 200, 62, '404', 'w1');
  const k = q('404', 'w3', 1.2), kk = 3; vbars(AL, 1800, 620, 20, 320, .16, k, (i) => i >= kk ? '#33434b' : K.c); const ku = pop('404', 'w3'); if (ku > 0) { line([[1800 - kk * 28 - 4, 280], [1800 - kk * 28 - 4, 640]], { c: K.y, w: 5, p: cl(ku) }); put(M`k=3`, 1800 - kk * 28 - 20, 270, 50, { al: 'r', c: K.y, a: cl(ku) }); }
  wr(M`p'_i=\frac{p_i}{\sum_{j\in\mathcal{K}_k}p_j}`, 440, 450, 76, '404', 'w8', { al: 'c', c: K.c }); wr(A`ثمّ نقسم على مجموعها من جديد`, 440, 610, 44, '404', 'w8', { al: 'c', c: K.s });
  term(A`أخذ عيّنات أعلى كاف`, M`\text{top-}k\text{ sampling}`, 1820, 760, 66, '404', 'w14', { id2: '9404', f2: .02 });
  wr(A`{m|k=3}: كلمات حقيقيّة {m|w=0.97}، لكن تنوّعها {m|\kappa=0.28} (النصّ الحقيقيّ {m|0.50})`, 1820, 900, 50, '451', 'w1'); wr(A`{m|k=10}: يعود الشاذّ، {m|w=0.92}`, 1820, 1000, 50, '451', 'w12'); };
// two places: after «ال» the distribution is flat, inside a word it is sharp
const place = () => { page(P, null); wr(A`لكنّ العدد الثابت لا يناسب كلّ مكان`, 1820, 200, 62, '405', 'w1', { c: QU });
  const n1 = kept(AL, .9), n2 = kept(IN, .9); vbars(AL, 1800, 640, 18, 320, .2, q('405', 'w8', 1.2), (i) => i >= n1 ? '#33434b' : NUC); wr(A`بعد «ال» في أوّل كلمة: {m|17} حرفًا لنبلغ {m|0.9}، في المتوسّط`, 1820, 760, 48, '405', 'w8', { c: K.c }); wr(A`هنا: «الكورش»، {m|19} حرفًا`, 1820, 300, 44, '405', 'w8', { c: K.s });
  vbars(IN, 640, 640, 18, 320, .6, q('405', 'w23', 1.2), (i) => i >= n2 ? '#33434b' : NUC, 0, 14); wr(A`وسط الكلمة: أقلّ من {m|4}، في المتوسّط`, 700, 760, 48, '405', 'w23', { c: K.c }); wr(A`هنا: «مسي» من «مسيرة»، حرفان`, 700, 300, 44, '405', 'w23', { c: K.s });
  wr(A`وفي {m|4} أماكن من {m|10}: حرف واحد يكفي`, 700, 860, 48, '405', 'w29', { c: K.s }); wr(A`فعدد ثابت {m|k} إمّا يقطع الكثير هنا، أو يبقي الشاذّ هناك`, 960, 1010, 52, '405', 'w29', { al: 'c', c: K.s }); };
const nucleus = () => { page(P, null); wr(A`الحلّ الثاني: أقلّ عدد من الحروف يبلغ مجموع احتمالاته {m|p}`, 1820, 200, 58, '406', 'w1');
  const v = AL, k = q('406', 'w3', 1.5); let c = 0, x0 = 1700, Wd = 1300;
  v.forEach((p, i) => { const u = cl(k * 20 - i); if (u <= 0) return; const on = c < .9; rrect(x0 - (c + p) * Wd, 360, Math.max(1, p * Wd * u - 3), 90, 3, on ? NUC : '#33434b'); c += p; }); wr(A`بعد «ال»: {m|19} حرفًا`, 1820, 300, 44, '406', 'w3', { c: K.s });
  const kp = pop('406', 'w8'); if (kp > 0) { line([[x0 - .9 * Wd, 330], [x0 - .9 * Wd, 480]], { c: K.y, w: 6, p: cl(kp) }); put(M`p=0.9`, x0 - .9 * Wd, 530, 50, { al: 'c', c: K.y, a: cl(kp) }); put(M`0`, x0, 530, 46, { al: 'c', c: K.s, a: cl(kp) }); }
  wr(M`\min|S|\ \ \text{with}\ \sum_{i\in S}p_i\ge p`, 960, 660, 70, '406', 'w3', { al: 'c', c: K.c });
  term(A`أخذ عيّنات النواة`, M`\text{nucleus sampling}`, 1820, 820, 66, '406', 'w12', { id2: '9406', f2: .02 }); term(A`أعلى {m|p}`, M`\text{top-}p`, 1820, 930, 60, '406', 'w16', { id2: '9406', f2: 'w3' }); };
// the plane of all the ways: repetition rho (log) against real words w
const nres = () => { page(P, null); wr(A`النتيجة عند {m|p=0.9}`, 1820, 200, 62, '407', 'w1', { c: QU });
  const rr = v => LG(Math.max(v, 3e-4)), F = plot(200, 300, 900, 560, [LG(2e-4), 0.2, .1, 1.04], { gx: [[-3, M`10^{-3}`], [-2, M`10^{-2}`], [-1, M`10^{-1}`], [0, M`1`]], gy: [[.2, M`0.2`], [.6, M`0.6`], [1, M`1`]], x: A`{m|\rho}: تكرار`, y: A`{m|w}: كلمات حقيقيّة`, p: pop('407', 'w1') });
  const TT = ['tau 0', 'tau 0.3', 'tau 0.5', 'tau 0.7', 'tau 0.85', 'tau 1', 'tau 1.3', 'tau 1.6', 'tau 2', 'tau 3']; curve(F, TT.map(k => [rr(W[k].repeat), W[k].words]), q('407', 'w1', 2), GREY, { r: 9, w: 4 });
  const pt = (k, c, f) => { const u = pop('407', f); if (u <= 0) return; dot(F.X(rr(W[k].repeat)), F.Y(W[k].words), 20 * cl(u), c); };
  pt('top-p 0.9', NUC, 'w7'); pt('tau 0.7', HOT, 'w22'); const ur = pop('407', 'w1'); if (ur > 0) { const x = F.X(rr(R.repeat)), y = F.Y(R.words); poly([[x, y - 26], [x + 8, y - 8], [x + 26, y - 8], [x + 12, y + 4], [x + 18, y + 24], [x, y + 12], [x - 18, y + 24], [x - 12, y + 4], [x - 26, y - 8], [x - 8, y - 8]], REAL, cl(ur)); }
  key(A`درجة الحرارة من {m|0} إلى {m|3}`, 1860, 380, GREY, pop('407', 'w1')); key(A`النصّ الحقيقيّ`, 1860, 470, REAL, pop('407', 'w1')); key(A`أعلى {m|p=0.9}`, 1860, 560, NUC, pop('407', 'w7')); key(A`{m|\tau=0.7}`, 1860, 650, HOT, pop('407', 'w22'));
  wr(A`{m|w=0.96} بدل {m|0.87}، و{m|\rho<0.01}`, 1820, 760, 46, '407', 'w7', { c: K.s }); wr(A`و{m|\tau=0.7}: {m|\rho=0.017}، ضعفه`, 1820, 840, 46, '407', 'w22', { c: K.s });
  wr(A`حيث يعرف النموذج، يختار من قليل`, 1820, 950, 56, '408', 'w7', { c: NUC }); wr(A`وحيث لا يعرف، يترك للقرعة مجالًا`, 1820, 1040, 56, '408', 'w13', { c: HOT }); };
const lit = () => { page(P, null); wr(A`في الأبحاث`, 960, 200, 76, '409', 'w1', { al: 'c', c: QU });
  const k1 = pop('409', 'w2'); card(A`هولتزمان وزملاؤه {m|2020}: أخذ عيّنات النواة`, 960, 360, 58, k1, { c: NUC });
  if (k1 > 0) alpha(cl(q('409', 'w11', 1)), () => { put(M`\text{\textquotedblleft Natural language does not maximize probability.\textquotedblright}`, 960, 500, 50, { al: 'c', c: K.w }); put(M`\text{Holtzman et al., ICLR 2020}`, 960, 570, 40, { al: 'c', c: K.s }); });
  const k2 = pop('409', 'w19'); card(A`{m|2023}: نبقي ما مفاجأته قريبة من الإنتروبيا`, 960, 730, 58, k2, { c: K.g }); if (k2 > 0) put(M`\text{Meister et al., TACL 2023: locally typical sampling}`, 960, 840, 40, { al: 'c', c: K.s, a: cl(k2) });
  wr(A`فكرة المجموعة النمطيّة نفسها`, 960, 980, 66, '409', 'w31', { al: 'c', c: QU }); };
export const s4 = [{ n: 'tail', from: '401', f: tail }, { n: 'topk', from: '404', f: topk }, { n: 'place', from: '405', f: place }, { n: 'nucleus', from: '406', f: nucleus }, { n: 'nres', from: '407', f: nres }, { n: 'lit', from: '409', f: lit }];
