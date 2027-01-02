import { init as I0, begin, jpg, fill, sm, W, H, ctx } from 'core'; import { S, E, at, DUR } from './clock.js'; import * as a from './s0.js'; import * as b from './s1.js'; import * as c from './s2.js'; import * as d from './s4.js'; import * as e from './s5.js';
export const dur = DUR; const gap = (i, j, k = .5) => E(i) + (S(j) - E(i)) * k;
// [start, picture, fade in from dark (0 = hard cut)]
const SH = [[0, a.open, 0], [gap(1, 2), a.quote, 0], [gap(2, 3), a.dark, .25], [S(90) - .35, a.paper, .25], [S(4) - .25, b.morph, 0], [gap(4, 101), b.build, .2], [gap(108, 201), c.lights, 0], [gap(201, 202), c.cloud, .25], [gap(202, 203), c.guess, .25], [gap(203, 301, .9), c.control, .2], [gap(301, 302), c.silver, .15], [gap(303, 304), c.gold, .25], [gap(305, 306), c.limit, .25], [gap(306, 307), c.decay, .25], [gap(308, 401), d.cloudpath, .25], [gap(401, 402), d.nucleus, .25], [gap(402, 403), d.graph, .25], [gap(405, 406), d.stadium, .25], [gap(406, 501), e.ceiling, .25], [gap(501, 502), e.alarm, .2], [gap(503, 504), e.moon, .25], [gap(504, 505), e.soil, .2], [gap(505, 601), e.few, .25], [gap(601, 602), e.next, .25]];
export const cover = () => { begin(); a.cover(); return jpg(.93); };
export const shots = SH.map(s => [s[0], s[1].name]);
export const ready = async () => { await Promise.all(['700 40px Cairo', '800 40px Cairo', '900 40px Cairo', '600 40px Cairo'].flatMap(f => [document.fonts.load(f, 'قياس'), document.fonts.load(f, 'abc 123')])); };
export const init = s => I0(s);
export function frame(t, q = .93) {
  begin(); let k = 0; while (k + 1 < SH.length && t >= SH[k + 1][0]) k++; const [t0, f, fi] = SH[k]; fill('#050a12'); ctx().save(); f(t); ctx().restore(); begin(); const nx = SH[k + 1], A = fi ? 1 - sm(t, t0, t0 + fi) : 0, B = nx && nx[2] ? sm(t, nx[0] - nx[2], nx[0]) : 0, D = Math.max(A, B, sm(t, DUR - .8, DUR)); if (D > 0) { ctx().globalAlpha = D; fill('#04080e'); } return q ? jpg(q) : null;
}
