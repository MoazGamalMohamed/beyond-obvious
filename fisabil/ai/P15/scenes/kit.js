// kit.js: problem video 15. Its chain of six problems and the drawings its pages share (question and answers = gold, the near or the big = blue, the far or the small = purple, noise and cost = orange, right = green, copying and error = red)
import * as B from 'board'; import { setChain } from 'kit'; import { K, A, M, put, line, dot, rrect, alpha, cl, num } from 'board';
import { wr } from '../../P14/scenes/kit.js'; export * from '../../P14/scenes/kit.js';
setChain([A`دالّة الدرجة`, A`قوّة الطلب`, A`متى ينسخ النموذج؟`, A`بتّات الوزن على هاتف`, A`كم خبيرًا يعمل؟`, A`طول المسوّدة`]);
export const BIG = K.c, SMALL = K.p, NOISE = K.o, COPY = K.r;
// a phone at x, y (centre), height h; m on its screen
export const phone = (x, y, h, k = 1, m, z = 60) => { if (k <= 0) return; const w = h * .5; alpha(cl(k), () => { rrect(x - w / 2, y - h / 2, w, h, h * .07, '#0b151b', { s: '#c9d3d8', w: 9 }); rrect(x - w / 2 + 16, y - h / 2 + 34, w - 32, h - 68, 10, '#17323d'); dot(x, y - h / 2 + 18, 6, '#4b5d66'); if (m) put(m, x, y + z * .3, z, { al: 'c', c: K.y }); }); };
// bars from right to left at x0 on the line y0: L = [[value, colour, label], ...], u = pixels per unit, st = step, dg = digits; k = how many are up
export const bars = (x0, y0, L, u, k, o = {}) => L.forEach(([v, c, m], i) => { const p = cl(k * L.length - i); if (p <= 0) return; const x = x0 - i * (o.st ?? 200), w = o.w ?? 120, h = v * u * p; rrect(x - w / 2, y0 - h, w, h, 7, c); if (o.dg !== 0) num(v.toFixed(o.dg ?? 2), x, y0 - h - 18, o.z ?? 46, { al: 'c', c }); if (m) put(m, x, y0 + (o.dy ?? 62), o.zm ?? 46, { al: 'c', c: K.s }); });
// the summary page of a problem (its own copy, because the glyph list is read from the files of this folder)
export const sumUp = (m1, m2, id, f1, f2) => { wr(A`الخلاصة`, 960, 190, 92, id, 'w1', { al: 'c', c: K.y }); wr(m1, 960, 890, 76, id, f1, { al: 'c' }); wr(m2, 960, 1020, 66, id, f2, { al: 'c', c: K.y }); };
