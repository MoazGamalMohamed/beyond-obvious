// s0.js: lines 015-017: the title, the road of the lecture, the two tools and the ledger
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, alpha, group, num, rrect, TAU, PI } from 'board';
import { wr, pop, fade, page, road, dial, vec, coin, splitter, photon, plotBox, debt, A0, A1, PH } from './kit.js'; import { shot, over, veil, dim, cap, f1 } from './lab3d.js';
// ---- 015: the name of the lecture ----
const title = () => {
  const t = B.T, u = lin(at('015') - .5, at('016'), t); shot({ two: 1, photons: [0, .33, .66].flatMap(d => { const v = (t * .22 + d) % 1, m = v > .24 && v < .8; return m ? [{ w: ['S', 'B1', 'M1', 'B2', 'D0'], u: v, a: .5, k: .8 }, { w: ['S', 'B1', 'M2', 'B2', 'D0'], u: v, a: .5, k: .8 }] : [{ w: ['S', 'B1', 'M1', 'B2', 'D0'], u: v }]; }).slice(0, 8), cam: [lerp(-2.6, -1.9, u), 1.05, lerp(2.2, 2.45, u)], look: [.1, .1, -.3], fov: 38 }); dim(.42);
  cap(f1('015', 1), A`الحوسبة الكمّيّة من الصفر`, 1810, 330, 84, { c: K.w }); cap(f1('015', 5), A`المحاضرة الأولى`, 1810, 470, 72, { c: K.c }); cap(f1('015', 7), A`*فوتون واحد وطريقان`, 1810, 690, 170, { c: K.y }); cap(f1('015', 11), A`اللبنة الأولى في الحاسوب الكمّيّ`, 1810, 860, 84);
};
// ---- 016: the road ----
const I = [() => { for (const [x, a] of [[-58, 0], [58, B.T * 2.2]]) coin(x, 0, 46, a); }, () => dial(0, 0, 74, 1, B.T * 1.3, A0), () => { rrect(-118, -46, 236, 92, 14, '#16303b'); put(M`|\psi\rangle`, 0, 26, 88, { al: 'c', c: K.y }); }, () => { line([[-120, 0], [120, 0]], { c: '#22303a', w: 6 }); rrect(-52, -52, 104, 104, 10, '#16303b'); put(M`H`, 0, 28, 84, { al: 'c', c: K.c }); }, () => { const P = Array.from({ length: 61 }, (_, i) => [-110 + i * 220 / 60, -40 * Math.cos(i / 60 * TAU * 1.5)]); line(P, { c: '#2b6f94', w: 7 }); for (let i = 0; i <= 60; i += 7) dot(P[i][0], P[i][1], 10, '#c4402f'); }];
const way = () => { B.board(); road('016', A`طريق المحاضرة`, ['w4', 'w10', 'w13', 'w19', 'w22'], I, [A`الاحتمال؟`, A`السهم`, A`الحالة`, A`البوّابة`, A`الامتحان`]); };
// ---- 017: what we need, what we borrow ----
const tools = () => {
  page(-1, A`عُدّتنا`); wr(M`+`, 640, 520, 330, '017', 'w5', { al: 'c', c: K.c }); wr(M`\times`, 1130, 520, 330, '017', 'w6', { al: 'c', c: K.o }); wr(A`الجمع`, 640, 690, 100, '017', 'w5', { al: 'c' }); wr(A`والضرب`, 1130, 690, 100, '017', 'w6', { al: 'c' });
  debt(960, 900, fade('017', 'w16'), A`ما نستعيره بلا برهان`, 54);
};
export const scenes = [{ n: 'title3d', from: '015', f: title }, { n: 'road', from: '016', f: way }, { n: 'tools', from: '017', f: tools }];
