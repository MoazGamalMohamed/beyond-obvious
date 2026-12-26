// cover.js: the cover of the video (engine/poster.js): a road of two lanes, electrons with their arrow up run to the right, those with their arrow down run to the left, and above the road stands a sign: no turning back
import * as B from 'board'; import { K, M, A, put, TAU, PI, line, arrow, dot, ring, poly, rrect, rng } from 'board'; import { walker, UP, DN } from './kit.js'; import { rock } from './s3.js';
export function poster(o = {}) {
  const g = B.g, q = { tx: 1866, ...o }, S = g.getTransform().a, over = f => { g.save(); g.shadowColor = 'rgba(2,8,14,.95)'; g.shadowBlur = 30 * S; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(520, 420, 60, 520, 420, 1500); G.addColorStop(0, '#3c6f93'); G.addColorStop(.42, '#16314a'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  // the road
  { const G = g.createLinearGradient(0, 640, 0, 1080); G.addColorStop(0, '#24566d'); G.addColorStop(1, '#0d2733'); g.fillStyle = G; g.fillRect(0, 660, 1920, 420); g.fillStyle = '#9fe0ff'; g.fillRect(0, 652, 1920, 12); }
  const lane = (y, c) => { g.save(); g.shadowColor = c; g.shadowBlur = 40 * S; g.fillStyle = c; g.globalAlpha = .9; g.fillRect(0, y - 5, 1920, 10); g.restore(); }; lane(806, UP); lane(982, DN);
  rock(1500, 1080, 250, 1);
  // the sign: no turning back
  g.fillStyle = '#7f8d96'; g.fillRect(398, 480, 34, 190); g.save(); g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 40 * S; dot(415, 290, 262, '#ffffff'); g.restore(); dot(415, 290, 262, '#d8231f'); dot(415, 290, 204, '#ffffff'); g.lineCap = 'butt'; g.strokeStyle = '#15191c'; g.lineWidth = 46; g.beginPath(); g.moveTo(492, 420); g.lineTo(492, 262); g.arc(420, 262, 72, 0, PI, true); g.lineTo(348, 330); g.stroke(); poly([[290, 318], [406, 318], [348, 420]], '#15191c'); g.save(); g.translate(415, 290); g.rotate(PI / 4); g.fillStyle = '#d8231f'; g.fillRect(-232, -25, 464, 50); g.restore();
  for (const x of [170, 640, 1110]) { walker(x, 806, 62, 1, { look: [.7, 0] }); arrow(x + 96, 806, x + 216, 806, { c: '#7ee2a8', w: 20, h: 54 }); } for (const x of [430, 900]) walker(x, 982, 50, 0, { look: [-.7, 0] });
  if (!q.bare) over(() => { put(A`طريق`, q.tx, 290, 300, { c: K.w, p: 1 }); put(A`بلا عودة!`, q.tx, 580, 270, { c: K.y, p: 1 }); });
}
