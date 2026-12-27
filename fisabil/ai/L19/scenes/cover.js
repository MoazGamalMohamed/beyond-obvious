// cover.js: the cover of the video (engine/poster.js): the sentence that stops, and the hidden word
import * as B from 'board'; import { K, A, M, put, rrect } from 'board'; import { card, tall } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 330, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 760, 60, 760, 560, 1500); G.addColorStop(0, '#5a3b7a'); G.addColorStop(.5, '#241b3c'); G.addColorStop(1, '#0c0a18'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  tall(A`الشمس`, 1010, 270, 150); tall(A`تدور`, 610, 270, 150); tall(A`حول`, 240, 270, 150); card(A`؟`, 610, 740, 330, 1, { c: K.y, f: '#e9dcf2' });
  if (!q.bare) over(() => { put(A`ما الكلمة`, 1820, q.ty + 130, 190, { p: 1, c: K.w }); put(A`التالية؟`, 1820, q.ty + 430, 240, { p: 1, c: K.y }); }); }
