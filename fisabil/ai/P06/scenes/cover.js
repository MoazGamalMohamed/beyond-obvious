// cover.js: the cover of the video (engine/poster.js): a ball that finds the hand, by going back in time
import * as B from 'board'; import { K, A, M, put, line, dot, arrow } from 'board'; import { SIM, pitch, flight, tennis, PX, PY } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 330, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createLinearGradient(0, 0, 0, 1080); G.addColorStop(0, '#0d2240'); G.addColorStop(.75, '#2d6a86'); G.addColorStop(1, '#1c3f33'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  g.save(); g.translate(0, 60); [0, 1, 2].forEach(n => flight(SIM.tracks[n], { c: '#9fc3d6', a: .55, w: 9 })); flight(SIM.tracks[20], { c: K.y, w: 16 }); pitch(); tennis(PX(24), PY(1), 30); g.restore();
  if (!q.bare) over(() => { put(A`رمية تتعلّم`, 960, q.ty, 230, { al: 'c', c: K.y, p: 1 }); }); }
