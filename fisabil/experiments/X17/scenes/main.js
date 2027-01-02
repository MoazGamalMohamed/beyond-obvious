import { film } from 'film'; import { S, E, DUR } from './clock.js'; import * as a from './a.js'; import * as b from './b.js'; import * as c from './c.js';
const gap = (i, j, k = .5) => E(i) + (S(j) - E(i)) * k;
const L = [[1, a.dots], [2, a.lines, 0], [3, a.who, 0], [90, a.paper, .25], [101, a.balls, .25], [102, a.waves, .2], [103, a.ball, .2], [201, b.gun, .25], [202, b.wire, .2], [203, b.far, .2], [204, b.alone, .2], [301, b.ten, .25], [302, b.hundred, 0], [303, b.thousands, 0], [304, b.seventy, 0], [305, b.all, .2], [401, c.self, .25], [402, c.chance, .2], [403, c.nobody, .2], [404, c.heart, .25], [501, c.short, .25], [502, c.see, .2], [503, c.corona, .2], [601, c.final, .25], [602, c.next, .25]];
const SH = L.map(([i, f, d], k) => [k ? gap(L[k - 1][0], i, S(i) - E(L[k - 1][0]) > 2 ? .9 : .5) : 0, f, d ?? 0]);
export const { dur, shots, cover, ready, init, frame } = film(SH, DUR, a.cover);
