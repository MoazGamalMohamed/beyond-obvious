// kit.js: Lecture 21's logic chain, its colours (question = gold, key = blue, value = green, weight = orange, place = purple, wrong = red) and the drawings its pages share
import * as B from 'board'; import { setChain } from 'kit'; import { K, M, A, put, line, dot, ring, rrect, poly, group, alpha, lerp, cl } from 'board';
export * from '../../L20/scenes/kit.js';
setChain([A`كلّ كلمة تسأل`, A`من يخبرها بالترتيب؟`, A`رؤوس كثيرة`, A`نظرتان`, A`الحساب`]);
export const PL = K.p;
export const S = [A`لم تدخل`, A`الحقيبة`, A`في`, A`السيّارة`, A`لأنّها`, A`كبيرة`], S2 = [A`لم تدخل`, A`الحقيبة`, A`في`, A`السيّارة`, A`لأنّها`, A`صغيرة`];
// a suitcase, a car seen from the side, about 300 wide
export const bag = (x, y, s, c = '#a5552f') => { if (s <= 0) return; group(x, y, s, () => { rrect(-55, -150, 110, 70, 20, null, { s: '#5a4028', w: 15 }); rrect(-150, -105, 300, 220, 26, c, { s: '#5a2c18', w: 7 }); for (const k of [-90, 90]) { rrect(k - 13, -105, 26, 220, 4, '#6d3a20'); rrect(k - 17, -10, 34, 26, 5, '#e8c56a'); } }); };
export const car = (x, y, s, c = '#3f86a8') => { if (s <= 0) return; group(x, y, s, () => { poly([[-120, -40], [-72, -120], [70, -120], [128, -40]], c); poly([[-92, -44], [-60, -102], [-8, -102], [-8, -44]], '#cfe6ee'); poly([[10, -44], [10, -102], [60, -102], [98, -44]], '#cfe6ee'); rrect(-190, -46, 380, 100, 30, c); rrect(150, -20, 36, 24, 8, '#ffe9a3'); for (const k of [-105, 105]) { dot(k, 58, 44, '#11191d'); dot(k, 58, 20, '#8ea3ae'); } }); };
// a clock that tells the place t: three hands, each with its own speed (turns per step)
export const SP = [1 / 6, 1 / 24, 1 / 96], HC = [K.r, K.y, K.c];
export const clock = (x, y, r, t, k = 1) => { if (k <= 0) return; group(x, y, Math.min(k, 1.05), () => { dot(0, 0, r, '#f0e8d2'); ring(0, 0, r, { c: PL, w: Math.max(5, r * .07) }); for (let i = 0; i < 12; i++) { const a = i / 12 * 6.2832; line([[r * .8 * Math.sin(a), -r * .8 * Math.cos(a)], [r * .9 * Math.sin(a), -r * .9 * Math.cos(a)]], { c: '#7a6f55', w: Math.max(2, r * .03) }); } [.42, .6, .76].forEach((l, i) => { const j = 2 - i, a = t * SP[j] * 6.2832; line([[0, 0], [r * l * Math.sin(a), -r * l * Math.cos(a)]], { c: ['#c0392b', '#b07b10', '#1f6f92'][j], w: r * [.05, .08, .12][j] }); }); dot(0, 0, r * .08, INK2); }); };
const INK2 = '#22303a';
// a guest at the table, seen from above
export const guest = (x, y, s, c, a = 0) => { if (s <= 0) return; group(x, y, s, () => { const g = B.g; g.save(); g.rotate(a); rrect(-78, -30, 156, 58, 29, c); dot(-58, 44, 15, '#b98058'); dot(58, 44, 15, '#b98058'); dot(0, 8, 31, '#b98058'); dot(0, -4, 33, '#2b2018'); g.restore(); }); };
// a reporter's microphone
export const mic = (x, y, s, c) => { if (s <= 0) return; group(x, y, s, () => { poly([[-22, 10], [22, 10], [13, 150], [-13, 150]], '#39464e'); dot(0, -30, 52, '#9fb0b8'); for (const d of [-26, 0, 26]) line([[d - 14, -72 + Math.abs(d) * .4], [d - 14, 10]], { c: '#6d7f88', w: 4 }); rrect(-56, -8, 112, 26, 8, c); }); };
// a square table of weights, words ask from the right
export const heat = (W, x, y, c, k = 1, col = [255, 171, 94]) => { W.forEach((r, i) => r.forEach((v, j) => { if (i * r.length + j >= W.length * r.length * k) return; const n = r.length; rrect(x + (n - 1 - j) * c + 1, y + i * c + 1, c - 2, c - 2, Math.min(4, c * .08), `rgb(${[27, 48, 58].map((b, q) => Math.round(lerp(b, col[q], cl(v)))).join(',')})`); })); };
// an arc from (x0, y) up to (x1, y), height h
export const bow = (x0, x1, y, h, o) => line(Array.from({ length: 41 }, (_, i) => { const u = i / 40; return [lerp(x0, x1, u), y - 4 * h * u * (1 - u)]; }), o);
