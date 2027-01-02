// kit.js: problem session 3 (Lectures 6, 7 and 8). Colours with a fixed meaning, the chain of the ten problems, the pages that every problem has, numbers of the tests
import * as B from 'board'; import { setChain, wr, page, fade, N } from 'kit'; import SIM from 'sim';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, q, TAU, PI, rrect, group, num, rgba } from 'board';
export * from 'kit'; export { plotBox, sg } from 'plots'; export { debt, TM, ball, shade } from 'parts'; export { SIM };
export { bl, BLO, BLC, over, cap, f1, veil, linT, w, EN, tip, pivot, pen, mark } from '../../M03/scenes/kit.js';
import { cap, f1, veil, w, linT } from '../../M03/scenes/kit.js'; import { TM } from 'parts';
setChain([A`الكبسولة`, A`الاستدارة`, A`العجلة`, A`الكرة`, A`الالتحام`, A`الشمس`, A`الجدار`, A`المحرّك`, A`السلك`, A`الحلقة`]);        // the ten problems; page(n) lights the one we are on
// ---------- colours: T orange, U purple, fields green, forces red, vector potential pink, lengths and places cyan ----------
export const CT = K.o, CU = K.p, CS = K.y, C1 = K.g, CF = K.r, CL = '#ff9fc6', CD = K.c, WS = SIM.station;
// the clock that runs while the viewer tries, and the words under it
export const tryIt = (id, nx, x = 300, y = 860) => { TM(x, y, at(id, 'e'), at(nx)); cap(lin(0, .4, B.T - at(id, 'e')), A`أوقفوا الفيديو وحاولوا`, x + 1530, 1020, 84, { c: K.y }); };
// "what stays": the last page of a problem: a mark, one or two sentences, a small drawing
export const gist = (n, id, a, b, pic, g1 = 0, g2 = 'w9') => { page(n, null); put(A`خلاصة المسألة`, 1800, 260, 76, { c: K.s, p: q(id, 0, .7) }); rrect(1850, 330, 10, 460, 5, K.y, { a: fade(id, 0) }); wr(a, 1790, 470, 104, id, g1, { c: K.y }); if (b) wr(b, 1790, 670, 92, id, g2); alpha(fade(id, 0), () => pic && pic()); };
export const strip = (m, id, f, o = {}) => wr(m, 1830, 1020, o.z ?? 96, id, f, { c: K.y, ...o });

// value of a table of the simulation at the time u (0..1), and the turning body of the astronaut: k = number of cycles done (any real number); gives the two angles (degrees) and the pose
export const tab = (a, u) => { const x = cl(u) * (a.length - 1), i = Math.min(a.length - 2, Math.floor(x)); return lerp(a[i], a[i + 1], x - i); };
export const body = k => { const n = Math.floor(k), u = (k - n) * 6 / 7, T = WS.turn, up = n * 54 + tab(T.up, u), lo = n * 54 + tab(T.lo, u), s = u * 7; return { up: up * PI / 180, lo: lo * PI / 180, U: up, D: lo, arm: ss(2, 3, s) * (1 - ss(5, 6, s)), leg: 1 - ss(2, 3, s) * (1 - ss(5, 6, s)) }; };
