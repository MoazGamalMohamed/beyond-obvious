// cover.js: the cover (engine/poster.js): the elephant of four complex numbers and von Neumann's sentence
import * as B from 'board'; import { K, A, M, put, dot, line } from 'board'; import { elephant, CV } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createLinearGradient(0, 0, 0, 1080); G.addColorStop(0, '#0a1820'); G.addColorStop(1, '#1b4a5e'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); } for (let i = 1; i < 20; i++) line([[i * 96, 0], [i * 96, 1080]], { c: '#234653', w: 2 }); for (let i = 1; i < 12; i++) line([[0, i * 96], [1920, i * 96]], { c: '#234653', w: 2 });
  elephant(560, 625, 6.5, { fill: '#24505f', w: 20, eye: 1, wag: .35 });
  if (!q.bare) over(() => { put(A`بأربعة بارامترات`, 1865, 330, 140, { p: 1 }); put(A`أرسم فيلًا!`, 1865, 600, 210, { c: K.y, p: 1 }); put(A`فون نويمان`, 1865, 850, 130, { p: 1 }); }); }
