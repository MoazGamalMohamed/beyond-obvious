// film.js : the frame function of a film from its list of shots [[start, picture, fade in from dark (0 = hard cut)], ...]
import { init as I0, begin, jpg, fill, sm, ctx } from 'core';
export const film = (SH, DUR, cov, dark = '#04080e') => ({
  dur: DUR, cover: () => { begin(); cov(); return jpg(.93); }, shots: SH.map(s => [s[0], s[1].name]), init: s => I0(s),
  ready: async () => { await Promise.all(['700 40px Cairo', '800 40px Cairo', '900 40px Cairo', '600 40px Cairo'].flatMap(f => [document.fonts.load(f, 'قياس'), document.fonts.load(f, 'abc 123')]).concat(document.fonts.load('500 40px Caveat', 'Result'))); },
  frame(t, q = .93) { begin(); let k = 0; while (k + 1 < SH.length && t >= SH[k + 1][0]) k++; const [t0, f, fi] = SH[k]; fill('#050a12'); ctx().save(); f(t); ctx().restore(); begin(); const nx = SH[k + 1], A = fi ? 1 - sm(t, t0, t0 + fi) : 0, B = nx && nx[2] ? sm(t, nx[0] - nx[2], nx[0]) : 0, D = Math.max(A, B, sm(t, DUR - .8, DUR)); if (D > 0) { ctx().globalAlpha = D; fill(dark); } return q ? jpg(q) : null; } });
