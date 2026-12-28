// kit.js: Lecture 29's logic chain, its colours (the step-by-step version = green, the direct-answer version = orange, question and ball = gold, a wrong step = red, what is still known = blue, votes = purple) and the drawings its pages share: cups that change places, tokens of the text, the layers of the transformer as a band
import * as B from 'board'; import { setChain } from 'kit'; import { K, M, A, put, line, dot, rrect, poly, alpha, group, arrow, cl, lerp, io } from 'board'; import { bubble } from '../../L28/scenes/kit.js';
export * from '../../L28/scenes/kit.js';
import { model as _model } from '../../L23/scenes/kit.js';   // named here so that b.sh also prepares the writing inside Lecture 23's drawings
import { card } from '../../L17/scenes/kit.js';
setChain([A`لعبة الأكواب`, A`معلومة أم وقت؟`, A`الأخطاء والتصويت`, A`من الجواب الأخير`, A`هل هذا هو السبب؟`]);
export const WRI = K.g, DIR = K.o, QU = K.y, BAD = K.r, KNO = K.c, VOT = K.p, GREY = '#8fa3ad', HALL = '#7a93a0';
export const DIRS = ['#ffe0bd', '#ffc387', '#ffa24c', '#ef7f1a'];                     // the immediate-answer copy, with 1, 2, 3, 4 layers
export const NUMB = [M`1`, M`2`, M`3`, M`4`, M`5`];
export const SWAP = { 12: M`1{\leftrightarrow}2`, 13: M`1{\leftrightarrow}3`, 14: M`1{\leftrightarrow}4`, 15: M`1{\leftrightarrow}5`, 23: M`2{\leftrightarrow}3`, 24: M`2{\leftrightarrow}4`, 25: M`2{\leftrightarrow}5`, 34: M`3{\leftrightarrow}4`, 35: M`3{\leftrightarrow}5`, 45: M`4{\leftrightarrow}5` };
export const PAIRS = [12, 13, 14, 15, 23, 24, 25, 34, 35, 45];
export const after = (p, s) => { const a = Math.floor(s / 10), b = s % 10; return p === a ? b : p === b ? a : p; };          // the place of the ball after swap s
// one cup, mouth down, on the table line y; o.lift = how far it is raised (0..1), o.ball = the ball lies under it, o.m = its number, below the table
export const ball = (x, y, r) => { dot(x, y - r, r, '#e6ae1f'); dot(x - r * .12, y - r * 1.12, r * .82, K.y); dot(x - r * .36, y - r * 1.42, r * .26, '#fff6d2'); };
export const cup = (x, y, s, o = {}) => { if (s <= 0) return; if (o.ball) ball(x, y, 34 * s); const u = 150 * s * (o.lift ?? 0); group(x, y - u, s, () => { const g = B.g, G = g.createLinearGradient(-80, 0, 80, 0); [[0, '#7d3323'], [.28, '#cf6a4c'], [.45, '#e4876a'], [.75, '#a8472f'], [1, '#6e2a1c']].forEach(([a, c]) => G.addColorStop(a, c)); poly([[-80, 0], [-56, -176], [56, -176], [80, 0]], G); rrect(-88, -16, 176, 18, 8, '#d9795c'); rrect(-60, -186, 120, 16, 7, '#c25c40'); line([[-71, -62], [71, -62]], { c: '#f0c9a4', w: 6, a: .75 }); });
  if (o.m) put(o.m, x, y + 74 * s, 60 * s, { al: 'c', c: o.c ?? K.s, a: Math.min(1, s) }); };
// five cups that change places: S = [[start, length, slot a, slot b], ...] in clock seconds (slots 0..4, from the right); returns for every cup [cup, place, depth], the far ones first
export const stand = (t, S) => { const at = [0, 1, 2, 3, 4], P = []; let mv = null; for (const [t0, d, a, b] of S) { if (t >= t0 + d) [at[a], at[b]] = [at[b], at[a]]; else if (t > t0) mv = [a, b, io((t - t0) / d)]; } at.forEach((c, i) => { let x = i, z = 0; if (mv && (i === mv[0] || i === mv[1])) { const f = i === mv[0]; x = lerp(i, f ? mv[1] : mv[0], mv[2]); z = (f ? 1 : -1) * Math.sin(Math.PI * mv[2]); } P.push([c, x, z]); }); return P.sort((a, b) => a[2] - b[2]); };
// one token of the text
export const piece = (m, x, y, k = 1, o = {}) => card(m, x, y, o.z ?? 54, k, { W: o.W ?? 150, c: o.c, f: o.f, i: o.i });
// a token that is said but not written: a dashed frame in the air
export const ghost = (m, x, y, k, c = DIR, o = {}) => { if (k <= 0) return; const w = o.W ?? 96, h = 84; alpha(cl(k), () => { line([[x - w / 2, y - h / 2], [x + w / 2, y - h / 2], [x + w / 2, y + h / 2], [x - w / 2, y + h / 2], [x - w / 2, y - h / 2]], { c, w: 4, dash: [13, 11] }); put(m, x, y + 19, 56, { al: 'c', c }); }); };
// the transformer seen as a band over the text: L layers between x0 and x1, y = its ground line
export const band = (x0, x1, y, h, L, k, c = K.s) => { if (k <= 0) return; alpha(cl(k), () => { for (let i = 0; i < L; i++) rrect(x0, y - (i + 1) * h, x1 - x0, h - 7, 10, '#1b3945', { s: c, w: 5 }); }); };
export { bubble, card };
