// cover.js: the cover of the video (engine/poster.js): a phone that holds billions of weights, and the question of the lecture
import * as B from 'board'; import { K, A, M, put, dot, rrect } from 'board'; import { phone } from './kit.js';
export function poster(o = {}) { const g = B.g, r = B.rng(3), over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 420, 60, 960, 520, 1500); G.addColorStop(0, '#2b5a50'); G.addColorStop(.5, '#14303a'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  dot(960, 390, 430, '#ffd24a', { a: .13 }); phone(960, 390, 700, 1); for (let i = 0; i < 12; i++) for (let j = 0; j < 22; j++) rrect(810 + i * 25, 88 + j * 27.6, 20, 22, 4, [K.c, K.y, K.g, K.p][Math.floor(r() * 4)], { a: .9 });
  if (!o.bare) over(() => { put(A`كيف يعمل على هاتف؟`, 960, 970, 240, { al: 'c', p: 1, c: K.y }); }); }
