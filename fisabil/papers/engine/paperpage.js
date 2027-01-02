// paperpage.js: the page of the paper itself, shown once near the start of a film (line 90, «هذه هي الورقة»), and the known English name of an idea at the word where it is said
// scenes/paper.js of a film: export default { j: journal, ref: 'volume, page', y: year, t: title, au: [authors], more: true (et al.), ar: [A`..`, A`..`], col: colour of the journal, terms: [{ id, w: word, t: English name, x, y, s: size, e: [id, word] last moment (default: end of the line), al }] }
import * as B from 'board'; import { A, put, lab, alpha, ss, cl, lerp, rrect, line } from 'board'; import P from 'paper'; import TL from 'timeline';
const F = 'Liberation Serif', has = P && TL.lines['90'], ids = Object.keys(TL.lines).sort((a, b) => TL.lines[a].s - TL.lines[b].s);
const nx = has ? ids[ids.indexOf('90') + 1] : null, ta = has ? TL.lines['90'].s - .55 : 0, tb = has ? TL.lines[nx].s - .15 : 0;
const wrap = (s, W) => { const o = []; let l = ''; for (const w of s.split(' ')) { const q = l ? l + ' ' + w : w; if (B.g.measureText(q).width > W && l) { o.push(l); l = w; } else l = q; } o.push(l); return o; };
function page(t) {
  const g = B.g, W = 940, H = 1180, c = P.col || '#9c2f2a', k = ss(ta + .1, ta + .95, t); g.save(); g.translate(560, lerp(1750, 690, k)); g.rotate(lerp(.1, -.035, k));
  g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 60; g.shadowOffsetY = 18; g.fillStyle = '#fffdf6'; g.fillRect(-W / 2, -H / 2, W, H); g.shadowColor = 'transparent';
  const L = -W / 2 + 64, R = W / 2 - 64; g.textBaseline = 'alphabetic'; g.textAlign = 'left'; g.fillStyle = c; let z = 76; do g.font = `bold ${z--}px "${F}"`; while (g.measureText(P.j).width > R - L - 190); g.fillText(P.j, L, -H / 2 + 112);
  g.fillStyle = '#55524a'; g.font = `34px "${F}"`; g.textAlign = 'right'; g.fillText(P.ref, R, -H / 2 + 108); g.fillStyle = c; g.fillRect(L, -H / 2 + 138, R - L, 7); g.textAlign = 'left';
  let s = 80, T; do { s -= 2; g.font = `bold ${s}px "${F}"`; T = wrap(P.t, R - L); } while (T.length * s > 400 || T.some(x => g.measureText(x).width > R - L)); for (let w = R - L; w > 200; w -= 10) { const q = wrap(P.t, w); if (q.length > T.length) break; T = q; } let y = -H / 2 + 165 + s; g.fillStyle = '#1c1b18'; T.forEach((x, i) => { g.globalAlpha = ss(0, .35, t - ta - .55 - .14 * i); g.fillText(x, L, y); y += s * 1.12; }); g.globalAlpha = 1;
  g.font = `italic 40px "${F}"`; g.fillStyle = '#3b3a34'; y += 8; wrap(P.au.join(', ') + (P.more ? ' et\u00a0al.' : ''), R - L).forEach(x => { g.fillText(x, L, y); y += 46; }); y += 16;
  g.fillStyle = '#cfcabb'; for (let r = 0; y < H / 2 - 40; r++, y += 27) for (const q of [0, 1]) { const w = (R - L - 40) / 2; g.fillRect(L + q * (w + 40), y, w * (r % 9 === 8 ? .55 : 1), 11); }
  g.restore();
}
export function paper(t) {                                                       // drawn over the finished frame
  if (!P) return; const g = B.g;
  if (has && t > ta && t < tb) alpha(ss(ta, ta + .4, t) * (1 - ss(tb - .4, tb, t)), () => {
    g.fillStyle = '#0d121e'; g.fillRect(0, 0, B.W, B.H); page(t); const a = d => ss(0, .5, t - ta - d), n = P.ar.length, z = P.z || 128;
    alpha(a(.6), () => { g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.fillStyle = '#ffd24a'; g.font = `bold 190px "${F}"`; g.fillText(P.y, 1480, 300); });
    P.ar.forEach((m, i) => alpha(a(.9 + .25 * i), () => put(m, 1480, 660 + (i - (n - 1) / 2) * z * (n < 3 ? 1.85 : 1.55) + 40, z, { al: 'c', c: '#f6f2e6' })));
  });
  for (const o of P.terms || []) { const a = B.at(o.id, o.w ? 'w' + o.w : 0), b = o.e ? B.at(o.e[0], o.e[1]) : B.at(o.id, 'e') + .5; if (t < a || t > b) continue;
    alpha(ss(a, a + .35, t) * (1 - ss(b - .35, b, t)), () => { const s = o.s || 64; g.save(); g.font = `bold ${s}px "${F}"`; g.textAlign = 'center'; g.textBaseline = 'middle'; const w = g.measureText(o.t).width + s * 1.1; rrect(o.x - w / 2, o.y - s * .72, w, s * 1.44, s * .72, 'rgba(13,18,30,.88)', { s: '#ffd24a', w: 4 }); g.fillStyle = '#ffffff'; g.fillText(o.t, o.x, o.y + s * .04); g.restore(); }); }
}
