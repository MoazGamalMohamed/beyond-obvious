// cover.js: the cover of the video (engine/poster.js): the cat that turns over with a bend, and the paper cone laid flat
import * as B from 'board'; import { K, A, put, line, poly, arrow, dot, TAU, PI } from 'board'; import { bentCat, view, cone } from './kit.js';
export function poster(o = {}) {
  const g = B.g, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(700, 640, 40, 900, 640, 1300); G.addColorStop(0, '#2c6374'); G.addColorStop(.45, '#17303f'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  // three moments of one fall: belly up, half way, feet down
  const BE = 49.8 * PI / 180, V = (x, y, s) => view(x, y, s, -.42, .2); g.save(); g.globalAlpha = .55; bentCat(V(330, 200, 105), .12, 0, { f0: PI, beta0: BE }); g.restore(); g.save(); g.globalAlpha = .8; bentCat(V(520, 470, 150), BE, PI * .9, { f0: PI, beta0: BE }); g.restore(); bentCat(V(500, 800, 225), .10, TAU, { f0: PI, beta0: BE });
  { const G = g.createLinearGradient(700, 0, 1920, 0); G.addColorStop(0, 'rgba(5,8,18,0)'); G.addColorStop(1, 'rgba(5,8,18,.55)'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  if (!o.bare) over(() => { put(A`انقلبت`, 1840, 330, 270, { p: 1 }); put(A`بلا سند!`, 1840, 640, 270, { c: K.y, p: 1 }); put(A`كيف؟`, 1840, 930, 230, { p: 1 }); });
}
