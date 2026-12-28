// cover.js: the cover of the video (engine/poster.js): a film with six wires, two meters that disagree, and something hidden between two wires
import * as B from 'board'; import { K, A, M, put, rrect } from 'board'; import { body, wires, dial } from './kit.js';
export function poster(o = {}) {
  const g = B.g, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 540, 40, 760, 560, 1300); G.addColorStop(0, '#0d4a5c'); G.addColorStop(.45, '#12243a'); G.addColorStop(1, '#060a12'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  body(150, 400, 800, 330); wires(150, 400, 800, 330, { L: 100 }); rrect(455, 372, 190, 190, 14, '#0d2630', { s: K.y, w: 7 }); put(M`?`, 550, 530, 190, { al: 'c', c: K.y, p: 1 });
  dial(550, 180, 330, null, '0.857', { a: 1, c: K.y, h: 140, z: 104 }); dial(550, 960, 330, null, '0.571', { a: 1, c: K.c, h: 140, z: 104 });
  if (!o.bare) over(() => { put(A`ماذا يختبئ`, 1870, 460, 190, { p: 1 }); put(A`بين السلكين؟`, 1870, 740, 190, { c: K.y, p: 1 }); });
}
