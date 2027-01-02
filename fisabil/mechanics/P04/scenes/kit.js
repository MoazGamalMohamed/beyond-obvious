// kit.js: problem session 4 (Lectures 9, 10 and 11). Colours with a fixed meaning, the chain of the ten problems, the pages that every problem has, numbers of the tests
import * as B from 'board'; import { setChain, wr, page, fade, N } from 'kit'; import SIM from 'sim';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, q, TAU, PI, rrect, group, num, rgba } from 'board';
export * from 'kit'; export { plotBox, sg } from 'plots'; export { debt, TM, ball, shade } from 'parts'; export { SIM };
export { bl, BLO, BLC, over, cap, f1, veil, linT, w, EN, tip, pivot, pen, mark } from '../../M03/scenes/kit.js';
import { cap, f1, veil, w, linT } from '../../M03/scenes/kit.js'; import { TM } from 'parts';
setChain([A`اللحاق`, A`الانتفاخ`, A`الرادار`, A`الشبكة`, A`المرّيخ`, A`الصخرة`, A`المشتري`, A`بلوتو`, A`السقوط`, A`الزائر`]);        // the ten problems; page(n) lights the one we are on
// ---------- colours as in Lectures 9 to 11: speed cyan, impact parameter and momentum green, angle and period yellow, head-on energy orange, U purple, forces red ----------
export const CV = K.c, CB = K.g, CH = K.y, CF = K.r, CE = K.o, CU = K.p, CA = '#ff9fc6', VS = SIM.voyage;
// the clock that runs while the viewer tries, and the words under it
export const tryIt = (id, nx, x = 300, y = 860) => { TM(x, y, at(id, 'e'), at(nx)); cap(lin(0, .4, B.T - at(id, 'e')), A`أوقفوا الفيديو وحاولوا`, x + 1530, 1020, 84, { c: K.y }); };
// the last page of a problem: a mark, one or two sentences, a small drawing
export const gist = (n, id, a, b, pic, g1 = 0, g2 = 'w9') => { page(n, null); put(A`خلاصة المسألة`, 1800, 260, 76, { c: K.s, p: q(id, 0, .7) }); rrect(1850, 330, 10, 460, 5, K.y, { a: fade(id, 0) }); wr(a, 1790, 470, 104, id, g1, { c: K.y }); if (b) wr(b, 1790, 670, 92, id, g2); alpha(fade(id, 0), () => pic && pic()); };
// captions over a picture: [cue, line id, text, size, colour] one after the other; the last one goes out at `end`
export const caps = (L, x = 1830, y = 980) => L.forEach(([id, n, m, z = 120, c], i) => { const nx = L[i + 1], out = nx ? f1(nx[0], nx[1], .2) : 0; cap(f1(id, n) * (1 - out), m, x, y, z, c ? { c } : {}); });
// Sun, Earth, planets on the board
export const sunB = (x, y, r = 46) => { const g = B.g, G = g.createRadialGradient(x, y, r * .2, x, y, r * 2.3); G.addColorStop(0, 'rgba(255,214,110,.95)'); G.addColorStop(.42, 'rgba(255,178,60,.85)'); G.addColorStop(.5, 'rgba(255,160,40,.28)'); G.addColorStop(1, 'rgba(255,150,30,0)'); g.fillStyle = G; g.beginPath(); g.arc(x, y, r * 2.3, 0, TAU); g.fill(); dot(x, y, r, '#ffd35e'); };
export const earthB = (x, y, r) => { dot(x, y, r, '#1f6a94'); const g = B.g; g.save(); g.beginPath(); g.arc(x, y, r, 0, TAU); g.clip(); g.fillStyle = '#5f9a5c'; for (const [a, b, c, d, e] of [[-.35, -.3, .42, .3, .4], [.3, .25, .34, .44, -.3], [.55, -.45, .25, .2, .2]]) { g.beginPath(); g.ellipse(x + a * r, y + b * r, c * r, d * r, e, 0, TAU); g.fill(); } g.restore(); ring(x, y, r, { c: '#7cc4e6', w: Math.max(3, r * .05) }); };
export const marsB = (x, y, r) => { dot(x, y, r, '#c4583a'); dot(x - r * .3, y - r * .2, r * .25, '#9c4028'); ring(x, y, r, { c: '#e88a68', w: Math.max(3, r * .08) }); };
// an ellipse with the Sun (or the Earth) in the focus at x, y; a = half the long axis, e = eccentricity, ro = direction of the nearest point (mathematical angle), part u0..u1 of the angle
export const ell = (x, y, a, e, ro = 0, u0 = 0, u1 = TAU, n = 160) => Array.from({ length: n + 1 }, (_, i) => { const f = lerp(u0, u1, i / n), r = a * (1 - e * e) / (1 + e * Math.cos(f)); return [x + r * Math.cos(f + ro), y - r * Math.sin(f + ro)]; });
// angle from the nearest point after the share m of one turn (Kepler's equation)
export const nu = (e, m) => { const Mn = TAU * m; let E = Mn + e * Math.sin(Mn); for (let i = 0; i < 30; i++) E -= (E - e * Math.sin(E) - Mn) / (1 - e * Math.cos(E)); return Mn + 2 * Math.atan2(e * Math.sin(E) / (1 + Math.sqrt(1 - e * e)), 1 - e * Math.cos(E) / (1 + Math.sqrt(1 - e * e))) + (E - Mn); };
export const tab = (a, u) => { const x = cl(u) * (a.length - 1), i = Math.min(a.length - 2, Math.floor(x)); return lerp(a[i], a[i + 1], x - i); };
