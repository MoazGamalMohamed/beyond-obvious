// kit.js: Lecture 32's logic chain, its colours (question and answer = gold, bits = blue, big model = blue, small model = purple, memory = orange, processor = green, error = red) and the drawings its pages share: a phone, a row of bits, the memory and the processor with the wire between them, the levels of a rounded weight, bars of two distributions
import * as B from 'board'; import { setChain, wr, pop } from 'kit'; import { K, M, A, put, line, arrow, dot, rrect, poly, alpha, cl, lerp, q, num } from 'board';
export * from '../../L31/scenes/kit.js';
export { key, diam } from '../../L27/scenes/kit.js';
import { model as _model } from '../../L23/scenes/kit.js';   // named here so that b.sh also prepares the writing inside their drawings
setChain([A`التكلفة`, A`بتّات أقلّ`, A`معلّم وطالب`, A`خبراء`, A`مسوّدة`, A`أقلّ طاقة`]);
export const MEM = K.o, CPU = K.g, BIT = K.c, BIG = K.c, SMALL = K.p, GREY = '#8fa3ad';
// a phone of height h, centre x, y; m = what stands on its screen
export const phone = (x, y, h, k = 1, m, z = 60) => { if (k <= 0) return; const w = h * .5; alpha(cl(k), () => { rrect(x - w / 2, y - h / 2, w, h, h * .07, '#0b151b', { s: '#c9d3d8', w: 9 }); rrect(x - w / 2 + 16, y - h / 2 + 34, w - 32, h - 68, 10, '#17323d'); dot(x, y - h / 2 + 18, 6, '#4b5d66'); if (m) put(m, x, y + z * .3, z, { al: 'c', c: K.y }); }); };
// a row of bits from the left edge x: S = '0110...', cells of width w, the first k of them shown
export const bitrow = (S, x, y, w, k, c = BIT) => [...S].forEach((b, i) => { const u = cl(k * S.length - i); if (u > 0) alpha(u, () => { rrect(x + i * w + 3, y - w * .6, w - 6, w * 1.2, 7, b === '1' ? c : '#16323e', { s: c, w: 4 }); put(b === '1' ? M`1` : M`0`, x + (i + .5) * w, y + w * .24, w * .72, { al: 'c', c: b === '1' ? '#10222b' : c }); }); });
// a named part of the computer
export const part = (m, x, y, w, h, c, k = 1, z = 56) => { if (k <= 0) return; alpha(cl(k), () => { rrect(x - w / 2, y - h / 2, w, h, 18, '#122730', { s: c, w: 7 }); put(m, x, y - h / 2 + z * 1.25, z, { al: 'c', c }); }); };
// the memory as a rack of small cells
export const rack = (x, y, n, m, s, c, k = 1) => { if (k > 0) alpha(cl(k), () => { for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) rrect(x + (i - n / 2) * s + 3, y + (j - m / 2) * s + 3, s - 6, s - 6, 4, c, { a: .35 + .5 * Math.abs(Math.sin(i * 7.3 + j * 3.1)) }); }); };
// two distributions side by side, from right to left: L = [[name, p, q], ...]; kp, kq = how much of each stands; common part lit by ks
export const pair = (x0, y0, L, u, st, kp, kq, ks = 0, o = {}) => L.forEach(([m, p, r], i) => { const x = x0 - i * st, w = st * .36, a = p * u * cl(kp * L.length - i), b = r * u * cl(kq * L.length - i); rrect(x + 2, y0 - a, w, a, 5, BIG); if (b > 0) rrect(x - w - 2, y0 - b, w, b, 5, SMALL); if (m) put(m, x, y0 + (o.z ?? 56) * 1.05, o.z ?? 56, { al: 'c', a: cl(Math.max(kp, kq) * L.length - i) });
  const h = Math.min(p, r) * u; if (ks > 0) alpha(cl(ks * L.length - i), () => rrect(x - w - 6, y0 - h, 2 * w + 12, h, 5, null, { s: K.y, w: 6 })); });
export const LET = [A`م`, A`ع`, A`ق`, A`و`, A`أ`, A`ت`, A`س`, A`ب`, A`ح`]; const ABC9 = 'معقوأتسبح';
// the opinions of the big and the middle model after «في ال»: the nine most probable letters of the big one
export const opinion = S => [...ABC9].map((c, i) => [LET[i], S.op.p[S.op.abc.indexOf(c)], S.op.q[S.op.abc.indexOf(c)]]);
// a spring from the wall x0 to the ball x1
export const spring = (x0, x1, y, h, c = K.s) => { const P = [[x0, y]], n = 12; for (let i = 0; i <= n; i++) P.push([lerp(x0 + 20, x1 - 40, i / n), y + (i === 0 || i === n ? 0 : i % 2 ? -h : h)]); P.push([x1 - 20, y]); line(P, { c, w: 7 }); };
