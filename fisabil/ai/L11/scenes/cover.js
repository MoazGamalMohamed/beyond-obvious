// cover.js: the cover of the video (engine/poster.js): the dark stair, its lamp, and the network of three neurons that solves it
import * as B from 'board'; import { K, A, M, put, line, dot } from 'board'; import { stairs, web, IN, H1, H2, OUT } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 215, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 420, 60, 760, 560, 1500); G.addColorStop(0, '#6b5a2a'); G.addColorStop(.5, '#2a2c33'); G.addColorStop(1, '#0a1118'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  stairs(560, 560, 1.16, 1, 0, { man: 3 }); web([[1740, [750, 940], IN, 44], [1500, [750, 940], [H1, H2], 58], [1270, [845], OUT, 66]], { w: 8 });
  if (!q.bare) over(() => { put(A`عصبون واحد`, 1850, q.ty, 200, { p: 1 }); put(A`لا يكفي!`, 1850, q.ty + 300, 210, { c: K.y, p: 1 }); }); }
