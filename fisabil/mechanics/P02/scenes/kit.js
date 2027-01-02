// kit.js: problem session 2 (Lectures 4 and 5). Colours with a fixed meaning, the chain of the ten problems, the pages that every problem has, numbers of the tests
import * as B from 'board'; import { setChain, wr, page, fade, N } from 'kit'; import SIM from 'sim';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, q, TAU, PI, rrect, group, num, rgba } from 'board';
export * from 'kit'; export { plotBox, sg } from 'plots'; export { debt, TM, ball, shade } from 'parts'; export { SIM };
export { bl, BLO, BLC, over, cap, f1, veil, linT, w, EN, tip, pivot, pen, mark } from '../../M03/scenes/kit.js';
import { cap, f1, veil, w, linT } from '../../M03/scenes/kit.js'; import { TM } from 'parts';
setChain([A`الرافعة`, A`المرآة`, A`الكراسي`, A`الميزان`, A`السلّم`, A`الحلقة`, A`اللفّة`, A`الكرتان`, A`الشاحنة`, A`المربّع`]);        // the ten problems; page(n) lights the one we are on
// ---------- colours: T orange, U purple, angles green, forces red, λ pink, lengths and places cyan ----------
export const CT = K.o, CU = K.p, CS = K.y, C1 = K.g, CF = K.r, CL = '#ff9fc6', CD = K.c, WS = SIM.workshop;
// the clock that runs while the viewer tries, and the words under it
export const tryIt = (id, nx, x = 300, y = 860) => { TM(x, y, at(id, 'e'), at(nx)); cap(lin(0, .4, B.T - at(id, 'e')), A`أوقفوا الفيديو وحاولوا`, x + 1530, 1020, 84, { c: K.y }); };
// "what stays": the last page of a problem: a mark, one or two sentences, a small drawing
export const gist = (n, id, a, b, pic, g1 = 0, g2 = 'w9') => { page(n, null); put(A`خلاصة المسألة`, 1800, 260, 76, { c: K.s, p: q(id, 0, .7) }); rrect(1850, 330, 10, 460, 5, K.y, { a: fade(id, 0) }); wr(a, 1790, 470, 104, id, g1, { c: K.y }); if (b) wr(b, 1790, 670, 92, id, g2); alpha(fade(id, 0), () => pic && pic()); };
export const strip = (m, id, f, o = {}) => wr(m, 1830, 1020, o.z ?? 96, id, f, { c: K.y, ...o });
