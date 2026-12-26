// cover.js: the cover of the video (engine/poster.js): the wire of a hospital magnet seen along its field, with the lattice of vortices in it, and the electron that counts them
import * as B from 'board'; import { K, A, put, line, dot, ring, rrect, lerp, TAU, PI } from 'board'; import { electron, curl } from './kit.js'; import { blend } from 'parts';
export function poster(o = {}) {
  const g = B.g, q = { ty: 268, ex: 400, ey: 520, er: 150, rot: -.07, cy: 760, R: 300, d: 236, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(1000, 700, 40, 1000, 700, 1300); G.addColorStop(0, '#4a3a86'); G.addColorStop(.4, '#22284f'); G.addColorStop(1, '#080d18'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  g.save(); g.translate(960, q.cy); g.rotate(q.rot);
  // the wire: a round bar, copper at its edges, the superconductor in the middle
  const band = (r, stops) => { const G = g.createLinearGradient(0, -r, 0, r); stops.forEach(([u, c]) => G.addColorStop(u, c)); g.fillStyle = G; g.fillRect(-1200, -r, 2400, 2 * r); };
  g.save(); g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 40; g.shadowOffsetY = 26; band(q.R, [[0, '#5b3018'], [.2, '#c97f45'], [.36, '#f4bd86'], [.6, '#b46a37'], [1, '#3d1f10']]); g.restore();
  band(q.R * .86, [[0, '#33464f'], [.2, '#8fa9b5'], [.38, '#dcebf1'], [.62, '#86a1ae'], [1, '#26363e']]);
  // the vortices: a triangular lattice laid on the round bar
  for (let j = -2; j <= 2; j++) for (let i = -6; i <= 6; i++) { const u = j * q.d * Math.sqrt(3) / 2, f = u / (q.R * .86); if (Math.abs(f) > 1.45) continue; const x = i * q.d + (j & 1) * q.d / 2, y = q.R * .86 * Math.sin(f), k = Math.cos(f), r = 74; g.save(); g.translate(x, y); g.scale(1, k); const G = g.createRadialGradient(0, 0, 4, 0, 0, r * 1.25); G.addColorStop(0, '#12081f'); G.addColorStop(.16, '#2a1250'); G.addColorStop(.3, '#8a4df0'); G.addColorStop(.62, 'rgba(122,70,214,.75)'); G.addColorStop(1, 'rgba(122,70,214,0)'); g.fillStyle = G; g.beginPath(); g.arc(0, 0, r * 1.25, 0, TAU); g.fill(); for (let n = 0; n < 3; n++) curl(0, 0, r * .74, n * TAU / 3 + i, n * TAU / 3 + i + 1.35, { c: '#f3e8ff', w: 8, h: 26 }); g.restore(); }
  g.restore();
  { const G = g.createLinearGradient(0, 0, 0, 470); G.addColorStop(0, 'rgba(5,8,18,.85)'); G.addColorStop(1, 'rgba(5,8,18,0)'); g.fillStyle = G; g.fillRect(0, 0, 1920, 470); }
  g.save(); g.fillStyle = 'rgba(3,8,14,.55)'; g.beginPath(); g.ellipse(q.ex + 8, q.ey + q.er * 1.2, q.er * .9, q.er * .2, 0, 0, TAU); g.filter = 'blur(10px)'; g.fill(); g.restore(); electron(q.ex, q.ey, q.er, { look: [.8, .5], scarf: -1.3, lift: .9 });
  if (!q.bare) over(() => { put(A`كم دوّامة`, 1800, q.ty, 205, { p: 1 }); put(A`في هذا السلك؟`, 1225, q.ty, 205, { c: K.y, p: 1 }); });
}
