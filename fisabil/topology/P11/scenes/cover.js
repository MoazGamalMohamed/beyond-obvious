// cover.js: the cover of the video (engine/poster.js): two sheets, each with a zero, and the bridge between them
import * as B from 'board'; import { K, A, M, put } from 'board'; import { sheetPair } from './kit.js';
export function poster(o = {}) {
  const g = B.g, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 540, 40, 760, 560, 1300); G.addColorStop(0, '#0d4a5c'); G.addColorStop(.45, '#12243a'); G.addColorStop(1, '#060a12'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  g.save(); g.translate(400, 540); g.scale(1.05, 1.6); sheetPair(0, 0, 1, {}); g.restore(); put(M`0`, 400, 460, 230, { al: 'c', c: K.w, p: 1 }); put(M`0`, 400, 765, 230, { al: 'c', c: K.w, p: 1 });
  if (!o.bare) over(() => { put(M`0+0=1`, 1830, 450, 262, { al: 'r', c: K.y, p: 1 }); put(A`كيف؟`, 1780, 800, 260, { p: 1 }); });
}
