// cover.js: the cover of the video (engine/poster.js): a sentence whose next word is covered, and the name of the model
import * as B from 'board'; import { K, A, M, put } from 'board'; import { card, slab } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 560, 60, 960, 560, 1500); G.addColorStop(0, '#2d5a72'); G.addColorStop(.5, '#152a3a'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  card(A`عاصمة`, 1610, 260, 190, 1); card(A`مصر`, 1090, 260, 190, 1); slab(860, 260, 740, 290);
  if (!q.bare) over(() => { put(M`\text{GPT}`, 1440, 850, 340, { al: 'c', p: 1, c: K.w }); put(A`كيف يولّد`, 560, 690, 200, { al: 'c', p: 1, c: K.y }); put(A`النصّ؟`, 560, 940, 240, { al: 'c', p: 1, c: K.y }); }); }
