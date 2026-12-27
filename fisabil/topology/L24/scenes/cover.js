// cover.js: the cover of the video (engine/poster.js): the magician's two glasses; one is full and runs over, the other is empty, and under the lifted cloth a tube full of electrons
import * as B from 'board'; import { K, A, put, TAU, line, poly, lerp } from 'board'; import { trick, glow, electron, wizard, sparkle, WATER } from './kit.js';
export function poster(o = {}) {
  const g = B.g, S0 = g.getTransform().a, q = { ...o }, X = 640, Y = 600, S = 1.30, D = 215 * S, over = f => { g.save(); g.shadowColor = 'rgba(2,8,14,.95)'; g.shadowBlur = 30 * S0; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(X, 420, 40, X, 560, 1500); G.addColorStop(0, '#5b4a8c'); G.addColorStop(.34, '#2a2b5e'); G.addColorStop(1, '#070b18'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  poly([[X - 90, 0], [X + 90, 0], [X + 760, 1080], [X - 760, 1080]], 'rgba(255,240,200,.10)'); { const F = g.createLinearGradient(0, 880, 0, 1080); F.addColorStop(0, 'rgba(60,34,20,.0)'); F.addColorStop(.12, '#4a2a18'); F.addColorStop(1, '#2a160c'); g.fillStyle = F; g.fillRect(0, 880, 1920, 200); }
  glow(X - D, 330, 380, 330, .55, '120,215,255'); trick(X, Y, S, { l: 1, r: .07, lift: .60, run: 1, goat: 0 });
  // the first glass runs over: two streams over its rim
  for (const s of [-1, 1]) { const rx = X - D + s * 138 * S, ry = Y - 300 * S; g.strokeStyle = '#8fdcff'; g.lineCap = 'round'; g.lineWidth = 20; g.beginPath(); g.moveTo(rx - s * 34, ry - 4); g.quadraticCurveTo(rx + s * 34, ry - 6, rx + s * 38, ry + 130); g.stroke(); g.fillStyle = '#8fdcff'; for (const [dx, dy, r] of [[40, 176, 13], [34, 226, 10], [44, 268, 8]]) { g.beginPath(); g.ellipse(rx + s * dx, ry + dy, r * .8, r * 1.25, 0, 0, TAU); g.fill(); } }
  // electrons in the tube, on their way to the first glass
  const yb = Y + 20 * S + 235 * S; for (let i = 0; i < 6; i++) electron(lerp(X - D + 95, X + D - 95, i / 5), yb, 25, { look: [-.9, 0] }); for (const [x, y] of [[X - D, yb - 150], [X + D, yb - 150]]) electron(x, y, 25, { look: [0, x < X ? -.9 : .9] });
  { const tip = wizard(1555, 912, 4.15, -1, { up: .75 }); glow(tip[0], tip[1], 90, 90, .7, '255,236,170'); sparkle(tip[0], tip[1], 120, 1, 1); }
  if (!q.bare) over(() => { put(A`من ملأ`, 1862, 280, 250, { al: 'r', c: K.w, p: 1 }); put(A`الكأس؟`, 1862, 545, 262, { al: 'r', c: K.y, p: 1 }); });
}
