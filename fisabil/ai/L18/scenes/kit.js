// kit.js: Lecture 18's logic chain, its colours (memory = gold, letter = blue, message of the error = orange, door = green, wrong = red) and the drawings its pages share
import * as B from 'board'; import { setChain } from 'kit'; import { K, M, A, put, line, dot, ring, rrect, poly, group, alpha, arrow, lerp } from 'board'; import SIM from 'sim';
export { wr, pop, fade, page, tick, cross } from 'kit'; export { SIM }; export { X, plot, curve, lot, PAPER, INK, card, say, dash } from '../../L17/scenes/kit.js';
import { PAPER, INK, card, say, plot, curve } from '../../L17/scenes/kit.js';
setChain([A`تسمع نفسها`, A`أصغر ذاكرة`, A`لماذا لا تتعلّم؟`, A`باب للذاكرة`, A`حقيبة واحدة`]);
export const ME = K.y, IN = K.c, MSG = K.o, DOOR = K.g, BAD = K.r, ID = K.s;
// a neuron with the number it remembers: gold for +, blue for -, dark for 0
export const cell = (x, y, r, v, k = 1, o = {}) => { if (k <= 0) return; group(x, y, Math.min(k, 1.1), () => { const u = Math.max(-1, Math.min(1, v)), m = (a, b) => Math.round(lerp(a, b, Math.abs(u))); dot(0, 0, r, u >= 0 ? `rgb(${m(27, 255)},${m(48, 209)},${m(58, 92)})` : `rgb(${m(27, 92)},${m(48, 195)},${m(58, 232)})`); ring(0, 0, r, { c: o.c || K.s, w: o.w || 6 }); }); };
// an arrow that leaves a neuron on top and comes back to it
export const loop = (x, y, r, p = 1, o = {}) => { const R = r * .95, P = []; for (let i = 0; i <= 50; i++) { const t = -.62 + (Math.PI + 1.24) * i / 50; P.push([x + R * Math.cos(t) * (o.f ? -1 : 1), y - r - R * .75 - R * Math.sin(t)]); } line(P, { c: o.c || ME, w: o.w || 11, p }); if (p >= .98) { const [a, b] = P[50], [c, d] = P[46], L = Math.hypot(a - c, b - d), u = (a - c) / L, v = (b - d) / L, h = o.h || 36; poly([[a + u * h * .8, b + v * h * .8], [a - v * h * .5, b + u * h * .5], [a + v * h * .5, b - u * h * .5]], o.c || ME); } };
// the valleys of one neuron that hears itself: u = what it hears, u(next) = w tanh(u) + x, h = tanh(u). V'(u) = u - w tanh(u) - x: every step moves the ball down the slope of V
export const V = (u, w, x = 0) => u * u / 2 - w * Math.log(Math.cosh(u)) - x * u;
// V drawn: middle x, zero of V at the height y, sx points for each unit of u, sy for each unit of V; returns the place of a point of the curve
export const valley = (x, y, sx, sy, w, o = {}) => { const U = o.U ?? 3.2, at = u => [x + u * sx, y - V(u, w, o.x || 0) * sy], P = []; for (let i = 0; i <= 160; i++) P.push(at(-U + i / 80 * U)); line(P, { c: o.c || K.s, w: 10, p: o.p ?? 1, a: o.a ?? 1 }); return at; };
export const ball = ([x, y], r = 34, c = ME) => { dot(x, y - r - 5, r, c); ring(x, y - r - 5, r, { c: '#0a1216', w: 4 }); };
export const next = (u, w, x = 0) => w * Math.tanh(u) + x;
export const run = (u, w, X) => { const R = [u]; for (const x of X) { u = next(u, w, x); R.push(u); } return R; };
export const along = (R, t) => { const i = Math.max(0, Math.min(R.length - 1, Math.floor(t))), j = Math.min(R.length - 1, i + 1), u = Math.max(0, Math.min(1, t - i)), v = u * u * (3 - 2 * u); return R[i] + (R[j] - R[i]) * v; };
// a door in its frame, open by z (0 shut, 1 open); x, y = middle of the sill
export const door = (x, y, s, z, k = 1) => k <= 0 ? 0 : group(x, y, s * k, () => { rrect(-130, -420, 260, 420, 4, '#0b151b', { s: '#8a6a45', w: 16 }); if (z > .02) poly([[-122, -412], [122, -412], [122, 0], [-122, 0]], `rgba(255,214,120,${.12 + .5 * z})`); const a = Math.sqrt(z) * 1.25, w = 244 * Math.cos(a), d = 70 * Math.sin(a); poly([[-122, -412], [-122 + w, -412 - d], [-122 + w, d], [-122, 0]], '#7a5733'); line([[-122, -412], [-122 + w, -412 - d], [-122 + w, d], [-122, 0], [-122, -412]], { c: '#4e361d', w: 6 }); dot(-122 + w * .86, -200 + d * .1, 13, '#e8c56a'); });
// an open notebook with something written in it
export const book = (x, y, s, m, z = 80, k = 1, c = INK) => k <= 0 ? 0 : group(x, y, s * k, () => { rrect(-170, -110, 168, 220, 8, PAPER, { s: '#b9a878', w: 5 }); rrect(2, -110, 168, 220, 8, PAPER, { s: '#b9a878', w: 5 }); for (let i = 0; i < 5; i++) line([[-150, -66 + i * 36], [-24, -66 + i * 36]], { c: '#d3c69f', w: 3 }); if (m) put(m, 86, z * .32, z, { al: 'c', c }); });
// the title of a paper on a sheet
export const sheet = (L, who, x, y, k) => { if (k <= 0) return; group(x, y, Math.min(k, 1.05), () => { rrect(-640, -210, 1280, 420, 14, PAPER, { s: '#b9a878', w: 4 }); L.forEach((m, i) => put(m, 0, -90 + i * 92, 74, { al: 'c', c: INK })); put(who, 0, 150, 54, { al: 'c', c: '#7a6f55' }); }); };
