// s3.js: lines 301-308: an answer of k = 10 letters counts only if all are right; each letter right with probability p: P = p^10 = 0.03, 0.11, 0.35, 0.60 at p = 0.7, 0.8, 0.9, 0.95;
// half right at p = 0.5^(1/10) = 0.933; ln P = 10 ln p = -10 s, s = -ln p the surprise of the right letter: a straight line; 400 000 answers drawn letter by letter agree
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, fade, pop, page, head, sumUp, plot, fn, pts, hline, key, tick, AN, LET, WHOLE } from './kit.js';
const P = 2, PS = [0.7, 0.8, 0.9, 0.95];
const letters = (y, k, u = 1) => { for (let i = 0; i < 10; i++) { const v = cl(k * 10 - i); if (v <= 0) continue; const x = 1500 - i * 118; alpha(v, () => { rrect(x - 48, y - 48, 96, 96, 14, '#16323e', { s: LET, w: 5 }); if (u > 0) put(M`p`, x, y + 16, 46, { al: 'c', c: LET, a: cl(u) }); }); } };
const task = () => { page(P, null); head(3, A`القدرات الطارئة`, '301');
  letters(400, q('301', 'w3', 1.2), pop('301', 'w18'));
  wr(A`جواب من عشرة حروف`, 1820, 560, 60, '301', 'w3'); wr(A`يُحسب صحيحًا فقط إذا صحّت حروفه كلّها`, 1820, 650, 56, '301', 'w7', { c: WHOLE }); wr(A`كلّ حرف يصحّ باحتمال {m|p}، مستقلًّا عن غيره`, 1820, 740, 56, '301', 'w18', { c: LET });
  wr(A`نسبة الأجوبة الصحيحة عند {m|p=0.7,\ 0.8,\ 0.9,\ 0.95}؟`, 1820, 890, 58, '302', 'w1', { c: AN }); wr(A`وعند أيّ {m|p} يصحّ النصف؟`, 1820, 990, 58, '302', 'w15', { c: AN }); };
const curves = () => { page(P, null);
  const F = plot(230, 300, 840, 600, [0.6, 1.0, 0, 1.0], { gx: [[0.6, M`0.6`], [0.7, M`0.7`], [0.8, M`0.8`], [0.9, M`0.9`], [1, M`1`]], gy: [[0, M`0`], [0.5, M`0.5`], [1, M`1`]], x: M`p`, y: A`النسبة الصحيحة`, z: 36 });
  const k1 = q('303', 'w4', 1.2); fn(F, x => x ** 10, 0.6, 1.0, k1, WHOLE); fn(F, x => x, 0.6, 1.0, q('305', 'w4', 1), LET, { w: 5 });
  pts(F, PS.map(p => [p, p ** 10]), q('303', 'w15', 2.5), WHOLE, { full: true }); pts(F, PS.map(p => [p, p]), q('305', 'w4', 1.2), LET, { full: true });
  const kh = pop('304', 'w1'); if (kh > 0) { hline(F, 0.5, AN, kh); alpha(cl(kh), () => line([[F.X(0.933), F.Y(0)], [F.X(0.933), F.Y(0.5)]], { c: AN, w: 4 })); }
  key(A`صواب الحروف {m|p}`, 780, 680, LET, pop('305', 'w4'), 38); key(A`صواب الجواب كلّه {m|P=p^{10}}`, 780, 740, WHOLE, pop('305', 'w13'), 38);
  wr(M`P=p^{10}`, 1820, 340, 72, '303', 'w4', { al: 'r', c: WHOLE });
  [[M`0.7\to0.03`, 'w9'], [M`0.8\to0.11`, 'w13'], [M`0.9\to0.35`, 'w16'], [M`0.95\to0.60`, 'w19']].forEach(([m, w], i) => wr(m, 1820, 450 + i * 80, 54, '303', w, { al: 'r' }));
  wr(M`p_{1/2}=0.5^{1/10}=0.933`, 1820, 820, 60, '304', 'w5', { al: 'r', c: AN });
  wr(A`النموذج تحسّن بهدوء، والمقياس هو الذي قفز`, 1820, 970, 54, '305', 'w21', { c: AN }); };
const straight = () => { page(P, null);
  const F = plot(230, 300, 840, 560, [0, 0.4, -4, 0], { gx: [[0, M`0`], [0.1, M`0.1`], [0.2, M`0.2`], [0.3, M`0.3`], [0.4, M`0.4`]], gy: [[-4, M`-4`], [-2, M`-2`], [0, M`0`]], x: M`s`, y: M`\ln P`, z: 36 });
  fn(F, s => -10 * s, 0, 0.4, q('306', 'w5', 1.2), WHOLE); pts(F, PS.map(p => [-Math.log(p), 10 * Math.log(p)]), q('306', 'w10', 1.5), WHOLE, { full: true });
  wr(M`\ln P=10\ln p=-10\,s`, 1820, 340, 70, '306', 'w1', { al: 'r', c: WHOLE }); wr(A`{m|s=-\ln p}: مفاجأة الحرف الصحيح`, 1820, 440, 52, '306', 'w10', { c: LET });
  wr(A`خطّ مستقيم بلا قفزة`, 1820, 540, 60, '306', 'w13', { c: AN });
  wr(A`أربعمئة ألف جواب، حرفًا حرفًا عشوائيًّا:`, 1820, 720, 50, '307', 'w3', { c: K.s }); wr(M`0.029,\ \ 0.108,\ \ 0.350,\ \ 0.599`, 1820, 810, 56, '307', 'w10', { al: 'r' });
  wr(A`وعند {m|p=0.933}: يصحّ {m|0.50}`, 1820, 910, 54, '307', 'w16', { c: AN }); if (on('307', 'w16')) tick(1150, 880, 80, q('307', 'w16', .5)); };
const sum3 = () => { page(P, null); letters(480, 1, 1); sumUp(A`مقياس الكلّ أو لا شيء يصنع قفزة من تحسّن هادئ`, A`قبل أن نقول: ظهرت قدرة طارئة، نسأل: بأيّ مقياس قسناها؟`, '308', 'w3', 'w13'); };
export const s3 = [{ n: 'task3', from: '301', f: task }, { n: 'curves3', from: '303', f: curves }, { n: 'line3', from: '306', f: straight }, { n: 'sum3', from: '308', f: sum3 }];
