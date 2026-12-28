// cover.js: the cover (engine/poster.js): the shuttle in the cold night, the curve of the probability, and the flights without damage (blue)
import * as B from 'board'; import { K, A, M, put, dot, line } from 'board'; import { shuttle, sig, YS, NS } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createLinearGradient(0, 0, 0, 1080); G.addColorStop(0, '#060c18'); G.addColorStop(.7, '#12324a'); G.addColorStop(1, '#1b4a5e'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); } const r = B.rng(5); for (let i = 0; i < 90; i++) dot(r() * 1920, r() * 620, 1.5 + 2.5 * r(), '#dfefff', { a: .7 });
  line(Array.from({ length: 121 }, (_, i) => [i * 16, 930 - 760 * sig((60 - i) / 7)]), { c: K.g, w: 20, a: .9 }); for (let i = 0; i < 16; i++) dot(1010 + i * 55, 1000, 17, NS); shuttle(430, 640, 1.35, { joint: 1 });
  if (!q.bare) over(() => { put(A`البيانات التي`, 1860, 290, 180, { p: 1 }); put(A`أهملها الرسم`, 1860, 600, 210, { c: K.y, p: 1 }); }); }
