// cover.js: the cover of the video (engine/poster.js): sampling at a temperature tau and the curvature h that keeps the old loss
import * as B from 'board'; import { K, A, M, put, rrect, dot, line, lerp } from 'board'; import { die } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 300, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 700, 60, 960, 620, 1400); G.addColorStop(0, '#3d4a66'); G.addColorStop(.5, '#1f2740'); G.addColorStop(1, '#0a0e1a'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  die(1330, 720, 2.2, 5, -.25);
  line([[820, 560], [820, 880]], { c: '#c9d3d8', w: 12 }); const P = [[820, 720]]; for (let i = 1; i < 14; i++) P.push([lerp(820, 420, i / 14), 720 + (i % 2 ? -40 : 40)]); P.push([420, 720]); line(P, { c: '#7fd18b', w: 10 }); dot(380, 720, 46, '#e8c56a');
  if (!q.bare) over(() => put(A`أخذ العيّنات والنسيان`, 960, q.ty, 210, { al: 'c', c: K.y, p: 1 })); }
