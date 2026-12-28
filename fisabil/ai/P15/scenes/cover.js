// cover.js: the cover of the video (engine/poster.js): a square of noise, an arrow, and a phone
import * as B from 'board'; import { K, A, M, put, arrow, rrect } from 'board'; import { phone } from './kit.js';
const rnd = i => { const v = Math.sin(i * 127.1 + 11.7) * 43758.5453; return v - Math.floor(v); };
export function poster(o = {}) { const g = B.g, q = { ty: 300, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 700, 60, 960, 620, 1400); G.addColorStop(0, '#3d4a66'); G.addColorStop(.5, '#1f2740'); G.addColorStop(1, '#0a0e1a'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  for (let j = 0; j < 20; j++) for (let i = 0; i < 20; i++) { const v = Math.round(40 + 200 * rnd(j * 20 + i)); rrect(1240 + i * 22, 500 + j * 22, 22.5, 22.5, 0, `rgb(${v},${v},${v})`); }
  arrow(1140, 720, 800, 720, { c: K.o, w: 26, h: 70 }); phone(520, 720, 520, 1, M`4`, 150);
  if (!q.bare) over(() => put(A`من الضجيج إلى الهاتف`, 960, q.ty, 200, { al: 'c', c: K.y, p: 1 })); }
