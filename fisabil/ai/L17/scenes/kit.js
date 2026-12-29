// kit.js: Lecture 17's logic chain, its colours (word = gold, neighbour = blue, from the text = green, from the lot = violet, wrong = red) and the drawings its pages share
import * as B from 'board'; import { setChain, wr, pop } from 'kit'; import { K, M, A, put, line, dot, ring, rrect, poly, group, alpha, arrow, wd } from 'board'; import SIM from 'sim';
export { tick, cross } from 'kit'; export * from '../../L15/scenes/kit.js'; export { SIM };
import { PAPER, INK } from '../../L15/scenes/kit.js';
setChain([A`رقم لا معنى له`, A`الكلمة وجيرانها`, A`من النصّ أم عشوائيّ؟`, A`حساب الكلمات`, A`حدود التضمين`]);
export const WO = K.y, NE = K.c, TRUE_ = K.g, LOT = K.p, BAD = K.r;
// baseline and size of a word on a card of height h: a tall or deep letter must stay inside the card
const seat = (m, z, h) => { const [, a, , b] = B.span(m, 0, 0, z, 0, -1), e = z * .1, s = Math.min(1, (h - 2 * e) / (b - a)); let d = z * .32; if (d + a * s < e - h / 2) d = e - h / 2 - a * s; if (d + b * s > h / 2 - e) d = h / 2 - e - b * s; return [d, z * s]; };
// a word on a paper card, centre x, y; k = how far it has come in; o.c = colour of its rim, o.f = its ground
export const card = (m, x, y, z, k = 1, o = {}) => { if (k <= 0) return 0; const w = o.W ?? wd(m, z) + z * .7, h = z * 1.62; group(x, y, Math.min(k, 1.1), () => { rrect(-w / 2, -h / 2, w, h, z * .18, o.f || PAPER, { s: o.c || '#b9a878', w: o.c ? 8 : 3 }); const [d, s] = seat(m, z, h); put(m, 0, d, s, { al: 'c', c: o.i || INK }); }); return w; };
// words side by side from right to left; returns their centres. a(i) = how far word i has come in; st(i) = its look
export const say = (W, xr, y, z, a = () => 1, st = () => ({}), g = 18) => { let x = xr; return W.map((m, i) => { const w = wd(m, z) + z * .7, c = x - w / 2; card(m, c, y, z, a(i), st(i)); x -= w + g; return [c, w]; }); };
// a vector of numbers: a row of coloured cells, n of them
export const strip = (V, x, y, W, H, k = 1, o = {}) => { const n = V.length, c = W / n; V.forEach((v, i) => { if (i >= n * k) return; const u = Math.max(-1, Math.min(1, v / (o.top ?? 1))); rrect(x + i * c + .5, y, c - 1, H, 0, u > 0 ? `rgb(${Math.round(24 + 231 * u)},${Math.round(40 + 169 * u)},${Math.round(49 + 43 * u)})` : `rgb(${Math.round(24 - 62 * -u * -.9)},${Math.round(40 + 150 * -u)},${Math.round(49 + 183 * -u)})`); }); rrect(x - 4, y - 4, W + 8, H + 8, 6, null, { s: o.c || K.s, w: 4 }); };
// a sack
export const sack = (x, y, k) => group(x, y, k, () => { const g = B.g; g.fillStyle = '#6b4f7d'; g.beginPath(); g.moveTo(-150, -190); g.bezierCurveTo(-330, -20, -330, 230, -180, 250); g.lineTo(180, 250); g.bezierCurveTo(330, 230, 330, -20, 150, -190); g.closePath(); g.fill(); g.fillStyle = '#4a3658'; g.beginPath(); g.ellipse(0, -190, 150, 34, 0, 0, 7); g.fill(); line([[-165, -160], [165, -160]], { c: '#d8c08a', w: 12 }); });
// a glass with steam
export const glass = (x, y, s, t) => group(x, y, s, () => { poly([[-90, -120], [90, -120], [66, 130], [-66, 130]], 'rgba(220,235,240,.18)'); poly([[-80, -60], [80, -60], [62, 118], [-62, 118]], '#a4532a'); line([[-90, -120], [-66, 130], [66, 130], [90, -120]], { c: '#dfeaf0', w: 9 }); for (const k of [-1, 0, 1]) line(Array.from({ length: 20 }, (_, i) => [k * 46 + 14 * Math.sin(i * .5 + t * 2.4 + k), -145 - i * 7]), { c: K.w, w: 7, a: .45 }); });
export const dash = (x0, y0, x1, y1, c, p = 1, w = 6) => line([[x0, y0], [x1, y1]], { c, w, p, dash: [18, 14] });
