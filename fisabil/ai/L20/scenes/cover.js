// cover.js: the cover of the video (engine/poster.js): the number, and the word that looks at its last digit first
import * as B from 'board'; import { K, A, M, put, rrect, line, poly } from 'board'; import { card, PAPER, INK } from './kit.js';
const beam = (x0, y0, x1, y1, w, c) => { poly([[x0 - 14, y0], [x0 + 14, y0], [x1 + w, y1], [x1 - w, y1]], c); };
export function poster(o = {}) { const g = B.g, q = { ty: 330, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 700, 60, 760, 560, 1500); G.addColorStop(0, '#1f5a6b'); G.addColorStop(.5, '#12303c'); G.addColorStop(1, '#070f14'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  rrect(180, 90, 640, 430, 26, PAPER, { s: '#b9a878', w: 8 }); put(M`7`, 350, 415, 380, { al: 'c', c: INK }); put(M`9`, 640, 415, 380, { al: 'c', c: '#c4470f' }); beam(700, 700, 640, 455, 105, 'rgba(255,209,92,.55)'); beam(270, 700, 350, 455, 105, 'rgba(92,200,234,.35)'); card(A`تسعة`, 700, 800, 170, 1, { c: K.y, f: '#f7e3ae' }); card(A`وسبعون`, 270, 800, 150, 1, { c: K.c, f: '#d8edf5' });
  if (!q.bare) over(() => { put(A`كيف يعمل`, 1830, q.ty + 130, 200, { p: 1, c: K.w }); put(A`الانتباه؟`, 1830, q.ty + 440, 270, { p: 1, c: K.y }); }); }
