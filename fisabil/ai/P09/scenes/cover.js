// cover.js: the cover of the video (engine/poster.js): the coin and the player who is sure
import * as B from 'board'; import { K, A, M, put } from 'board'; import { coin, bubble } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 330, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 640, 60, 700, 600, 1500); G.addColorStop(0, '#6b4a1e'); G.addColorStop(.5, '#2a2733'); G.addColorStop(1, '#0a0f18'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  coin(480, 730, 290, .42); if (!q.bare) { bubble(M`90\,\%`, 1330, 630, 620, 250, 200, 1, '#f4f1e6'); over(() => { put(A`كم تخسر الثقة؟`, 960, q.ty, 240, { al: 'c', c: K.y, p: 1 }); put(A`أنا واثق`, 1330, 990, 150, { al: 'c', c: K.w }); }); } }
