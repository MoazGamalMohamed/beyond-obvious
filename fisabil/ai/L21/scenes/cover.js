// cover.js: the cover of the video (engine/poster.js): the bag, the car, and the word that must choose
import * as B from 'board'; import { K, A, put, poly } from 'board'; import { card, bag, car, WIN } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(620, 620, 60, 760, 560, 1500); G.addColorStop(0, '#1f5a6b'); G.addColorStop(.5, '#12303c'); G.addColorStop(1, '#070f14'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  const beam = (x1, y1, c) => poly([[540, 380], [600, 380], [x1 + 150, y1], [x1 - 150, y1]], c); beam(900, 560, 'rgba(255,209,92,.6)'); beam(270, 640, 'rgba(92,200,234,.3)'); bag(900, 740, 1.5); car(285, 790, 1.35); card(A`لأنّها كبيرة`, 570, 270, 190, 1, WIN);
  if (!q.bare) over(() => { put(A`أيّتهما`, 1830, 470, 230, { p: 1, c: K.w }); put(A`الكبيرة؟`, 1830, 800, 270, { p: 1, c: K.y }); }); }
