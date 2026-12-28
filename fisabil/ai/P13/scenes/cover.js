// cover.js: the cover of the video (engine/poster.js): the isoFLOP parabola with its three points and vertex, and the calibration of a stated probability
import * as B from 'board'; import { K, A, M, put, rrect, dot, line, lerp, poly } from 'board'; import { scale } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 300, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 700, 60, 960, 620, 1400); G.addColorStop(0, '#3d4a66'); G.addColorStop(.5, '#1f2740'); G.addColorStop(1, '#0a0e1a'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  const X = x => 230 + (x - 5.8) * 520, Y = y => 940 - (y - 2.16) * 1700, par = x => 2.196 + 0.4 * (x - 6.6) * (x - 6.6);
  line([...Array(61)].map((_, i) => { const x = 5.8 + i * 1.4 / 60; return [X(x), Y(par(x))]; }), { c: '#7fb8e0', w: 10 });
  [[6, 2.34], [6.5, 2.20], [7, 2.26]].forEach(([x, y]) => dot(X(x), Y(y), 26, '#5fc3e8')); const vx = X(6.6), vy = Y(2.196); poly([[vx, vy - 30], [vx + 30, vy], [vx, vy + 30], [vx - 30, vy]], '#e8c56a');
  scale(1400, 720, 1.05, -.06, '#d7dee2');
  if (!q.bare) over(() => put(A`التدريج والمعايرة`, 960, q.ty, 210, { al: 'c', c: K.y, p: 1 })); }
