// cover.js: the cover of the video (engine/poster.js): moments that turn along a crystal, and the pendulum that goes over the top in the same way
import * as B from 'board'; import SIM from 'sim'; import { K, A, put, line, dot, ring, arrow, lerp, TAU, PI } from 'board'; import { tint } from './kit.js';
export function poster(o = {}) {
  const g = B.g, c = { ty: 250, px: 400, py: 640, l: 290, hy: 850, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); }, PR = SIM.screw.prof['0.55'];
  { const G = g.createRadialGradient(1100, 760, 40, 1000, 700, 1300); G.addColorStop(0, '#27596a'); G.addColorStop(.45, '#17303f'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  const beta = u => { const n = Math.floor(u), f = (u - n) * 120, i = Math.min(119, Math.floor(f)); return lerp(PR[i], PR[i + 1], f - i) + TAU * n; };
  // the pendulum at equal times: slow at the top, fast below
  for (let k = 0; k < 18; k++) { const a = beta(k / 18), x = c.px + c.l * Math.sin(a), y = c.py - c.l * Math.cos(a); g.save(); g.globalAlpha = .20; line([[c.px, c.py], [x, y]], { c: '#d9c7a8', w: 8 }); g.restore(); g.save(); g.globalAlpha = .5; dot(x, y, 24, '#e08a3c'); g.restore(); }
  { const a = -.62, x = c.px + c.l * Math.sin(a), y = c.py - c.l * Math.cos(a); line([[c.px, c.py], [x, y]], { c: '#f0e2c6', w: 18 }); dot(c.px, c.py, 22, '#8a6a4c'); g.save(); g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 24; const G = g.createRadialGradient(x - 24, y - 28, 6, x, y, 76); G.addColorStop(0, '#ffe2b0'); G.addColorStop(.4, '#ffab4a'); G.addColorStop(1, '#a34c12'); g.fillStyle = G; g.beginPath(); g.arc(x, y, 74, 0, TAU); g.fill(); g.restore(); }
  // the moments along the crystal
  g.save(); g.shadowColor = 'rgba(0,0,0,.55)'; g.shadowBlur = 18; line([[840, c.hy], [1860, c.hy]], { c: '#4d6d7b', w: 16 }); for (let i = 0; i < 11; i++) { const x = 880 + i * 94, a = beta(.42 + i / 11 * 1.2), l = 112; arrow(x - l * Math.sin(a) * .8, c.hy + l * Math.cos(a), x + l * Math.sin(a) * .8, c.hy - l * Math.cos(a), { c: tint(Math.cos(a)), w: 25, h: 74 }); } g.restore();
  { const G = g.createLinearGradient(0, 0, 0, 430); G.addColorStop(0, 'rgba(5,8,18,.75)'); G.addColorStop(1, 'rgba(5,8,18,0)'); g.fillStyle = G; g.fillRect(0, 0, 1920, 430); }
  if (!c.bare) over(() => { put(A`مغناطيس`, 1830, 270, 250, { p: 1 }); put(A`أم بندول؟`, 1830, 560, 250, { c: K.y, p: 1 }); });
}
