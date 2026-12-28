// cover.js: the picture of Lecture 29 in the list of videos: a crowd of electrons with one third missing in its middle
import * as B from 'board'; import { A, M, put, K } from 'board'; import { glow, crowd, zero, mid } from './kit.js';
const ground = g => { const G = g.createLinearGradient(0, 0, 1000, 1080); G.addColorStop(0, '#081821'); G.addColorStop(1, '#17394a'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); };
export function poster(o = {}) {
  const g = B.g; ground(g); glow(560, 540, 760, 700, .25, '92,200,234'); crowd(560, 540, 27, '31', { r: .85 }); glow(560, 540, 200, 200, .8, '255,210,74'); mid(M`\tfrac{1}{3}`, 560, 540, 260, { c: K.y }); if (o.bare) return;
  put(A`ثلث`, 1850, 470, 380, { al: 'r', c: K.y }); put(A`إلكترون؟`, 1850, 830, 250, { al: 'r', c: '#ffffff' });
}
