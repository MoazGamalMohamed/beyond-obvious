// cover.js: the cover of the video (engine/poster.js): a staircase of gold with one step missing, only its dashed outline is left; in the beam of a lamp the thief walks away with a sack, and on the sack stands h/e2
import * as B from 'board'; import { K, M, A, put, TAU, PI, line, rng } from 'board'; import { thief } from './kit.js';
const STEP = [[-40, 700], [110, 700], [110, 560]], GONE = [[110, 520], [110, 190], [1000, 190]], REST = [[1040, 190], [1040, 90], [1960, 90]];
export function poster(o = {}) {
  const g = B.g, q = { tx: 1866, ...o }, S = g.getTransform().a, over = f => { g.save(); g.shadowColor = 'rgba(2,8,14,.95)'; g.shadowBlur = 30 * S; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(620, 600, 60, 620, 600, 1450); G.addColorStop(0, '#28506a'); G.addColorStop(.42, '#14283a'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  // the beam of the lamp
  g.save(); g.globalCompositeOperation = 'screen'; { const G = g.createLinearGradient(40, 0, 640, 1000); G.addColorStop(0, 'rgba(255,238,180,.62)'); G.addColorStop(1, 'rgba(255,238,180,.05)'); g.fillStyle = G; g.beginPath(); g.moveTo(20, -20); g.lineTo(130, -20); g.lineTo(1060, 1040); g.lineTo(150, 1040); g.closePath(); g.fill(); } g.restore();
  { const G = g.createRadialGradient(600, 1010, 20, 600, 1010, 520); G.addColorStop(0, 'rgba(255,236,170,.55)'); G.addColorStop(1, 'rgba(255,236,170,0)'); g.fillStyle = G; g.save(); g.translate(600, 1010); g.scale(1, .16); g.translate(-600, -1010); g.beginPath(); g.arc(600, 1010, 520, 0, TAU); g.fill(); g.restore(); }
  // the staircase of gold: one step is gone
  const gold = P => { g.save(); g.lineJoin = 'round'; g.lineCap = 'round'; g.shadowColor = 'rgba(255,190,40,.55)'; g.shadowBlur = 34 * S; g.lineWidth = 34; g.strokeStyle = '#c98d12'; g.beginPath(); P.forEach((p, i) => g[i ? 'lineTo' : 'moveTo'](...p)); g.stroke(); g.shadowBlur = 0; g.lineWidth = 20; g.strokeStyle = '#ffd24a'; g.stroke(); g.restore(); };
  gold(STEP); g.save(); g.setLineDash([40, 28]); g.lineWidth = 15; g.strokeStyle = '#fff3c4'; g.shadowColor = '#ffb21a'; g.shadowBlur = 26 * S; g.lineJoin = 'round'; g.beginPath(); GONE.forEach((p, i) => g[i ? 'lineTo' : 'moveTo'](...p)); g.stroke(); g.restore(); gold(REST);
  thief(560, 1000, 2.5, { sack: M`\Y{\frac{h}{e^2}}`, go: 1, step: .9, dir: 1 });
  if (!q.bare) over(() => { put(A`من سرق`, q.tx, 500, 250, { c: K.w, p: 1 }); put(A`الهضبة؟`, q.tx, 850, 290, { c: K.y, p: 1 }); });
}
