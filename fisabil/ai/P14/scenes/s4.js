// s4.js: lines 401-410: N = 250 000 pages; words on 1/15, 1/50 of them and on 88 pages; surprisals ln 15 = 2.7, ln 50 = 3.9, ln (N / 88) = 7.95; needed ln N = 12.4; the first two leave 333 other pages;
// with all three the excess x = 2.14, e^-x = 0.12 other pages, alone with probability 0.89; if half of the pages with the rare word hold the first one: ln 2 = 0.7 in place of 2.7, alone 0.41; random placing agrees
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, page, head, sumUp, tick, field, lot, AN, RIGHT, WRONG, ONE, RARE, SEC, SOFT } from './kit.js';
const P = 3, n = 100, A1 = lot(n, 667, 3), A2 = lot(n, 200, 8);
const W = [[2.708, ONE, A`جامعة`], [3.912, SEC, A`تأسّست`], [7.952, RARE, A`هايدلبرغ`]];
// the surprisals laid end to end on a line, from the right; x1 = its right end, u = pixels per unit; L = lengths, k = how many are laid
const row = (x1, y, u, L, k, h = 96) => { let a = x1; L.forEach(([v, c, m], i) => { const w = v * u * cl(k - i); if (w > 0) { rrect(a - w, y - h / 2, w - 5, h, 8, c); if (cl(k - i) >= 1) put(m, a - w / 2, y + 16, v < 1.5 ? 30 : 46, { al: 'c', c: '#22303a' }); } a -= w; }); };
const mark = (x1, y0, y1, u, k) => { if (k <= 0) return; const x = x1 - 12.429 * u; alpha(cl(k), () => { line([[x, y0], [x, y1]], { c: AN, w: 7 }); put(M`\ln N=12.4`, x, y0 - 22, 50, { al: 'c', c: AN }); }); };
const task = () => { page(P, null); head(4, A`أيّ الكلمات تجد الصفحة؟`, '401');
  field('p14a', 520, 590, 620, n, i => A1[i] ? [95, 195, 232] : [27, 57, 69], cl(pop('401', 'w13'))); wr(A`صفحات فيها «جامعة»`, 520, 970, 50, '401', 'w13', { al: 'c', c: ONE });
  wr(M`N=2.5\times10^{5}`, 1820, 360, 60, '401', 'w5', { al: 'r' }); wr(A`«جامعة» في صفحة من {m|15}`, 1820, 470, 56, '401', 'w13', { c: ONE }); wr(A`«تأسّست» في صفحة من {m|50}`, 1820, 560, 56, '401', 'w20', { c: SEC }); wr(A`«هايدلبرغ» في {m|88} صفحة`, 1820, 650, 56, '401', 'w26', { c: RARE });
  wr(A`كم صفحة أخرى تحمل الكلمتين الأوليين؟`, 1820, 820, 54, '402', 'w1', { c: AN }); wr(A`وهل تكفي الثلاث؟`, 1820, 920, 54, '402', 'w8', { c: AN }); };
const solve = () => { page(P, null); const u = 108;
  wr(A`مفاجأة الكلمة: {m|\ln\frac{N}{n}}، و{m|n} عدد صفحاتها`, 1820, 290, 60, '403', 'w2'); 
  [[M`\ln15=2.7`, ONE, 'w14', 1690], [M`\ln50=3.9`, SEC, 'w18', 1290], [M`\ln\tfrac{N}{88}=7.95`, RARE, 'w22', 830]].forEach(([m, c, w, x]) => wr(m, x, 420, 56, '403', w, { al: 'c', c }));
  row(1820, 570, u, W, q('403', 'w14', .5) + q('403', 'w18', .5) + q('403', 'w22', .5)); mark(1820, 500, 650, u, pop('404', 'w1'));
  wr(A`الكلمتان وحدهما: {m|6.6}، فتبقى {m|333} صفحة أخرى`, 1820, 760, 54, '404', 'w8', { c: SEC }); wr(A`الثلاث: {m|14.57}، والزيادة {m|x=14.57-12.43\approx2.1}`, 1820, 860, 54, '405', 'w1', { c: AN });
  wr(A`الصفحات الأخرى في المتوسّط: {m|e^{-x}=0.12}`, 1820, 960, 54, '405', 'w12'); wr(A`وحدها: {m|e^{-0.12}=0.89}`, 640, 960, 58, '406', 'w1', { c: RIGHT }); };
const linked = () => { page(P, null); const u = 108;
  wr(A`كلمات مستقلّة`, 1820, 280, 54, '407', -.5, { c: K.s }); row(1820, 390, u, W, 3); mark(1820, 320, 640, u, 1); wr(M`0.89`, 170, 405, 60, '407', -.4, { al: 'c', c: RIGHT });
  wr(A`نصف صفحات «هايدلبرغ» فيها «جامعة»`, 1820, 510, 54, '407', 'w6', { c: ONE }); row(1820, 610, u, [[.693, ONE, M`0.7`], W[1], W[2]], 3 * q('407', 'w14', 1)); wr(M`0.41`, 170, 625, 60, '408', 'w11', { al: 'c', c: WRONG });
  wr(A`تضيف «جامعة» {m|\ln2=0.7} بدلًا من {m|2.7}`, 1820, 740, 56, '407', 'w16', { c: ONE }); wr(A`والزيادة: {m|x=0.1}`, 1820, 830, 56, '408', 'w7', { c: AN });
  wr(A`وزّعنا الكلمات عشوائيًّا وعددنا: {m|333} للكلمتين، ووحدها في {m|0.89}`, 1820, 970, 48, '409', 'w3', { c: K.s }); if (on('409', 'w16')) tick(470, 955, 64, q('409', 'w19', .5)); };
const sum4 = () => { page(P, null); row(1520, 400, 90, W.slice(0, 2), 2, 110); row(1520, 580, 90, W.slice(2), 1, 110); sumUp(A`كلمة نادرة واحدة تنفع أكثر من كلمتين شائعتين`, A`والكلمة التي نتوقّعها من أختها لا تضيف إلّا قليلًا`, '410', 'w3', 'w11'); };
export const s4 = [{ n: 'task4', from: '401', f: task }, { n: 'solve4', from: '403', f: solve }, { n: 'linked4', from: '407', f: linked }, { n: 'sum4', from: '410', f: sum4 }];
