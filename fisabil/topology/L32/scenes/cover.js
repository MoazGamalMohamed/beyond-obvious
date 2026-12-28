// cover.js: the picture of Lecture 32 in the list of videos: the warm wave that runs along the equator of a turning Earth
import * as B from 'board'; import { A, M, put, K, arrow, dot, TAU } from 'board'; import { photo } from 'card';
const ground = g => { const G = g.createLinearGradient(0, 0, 1000, 1080); G.addColorStop(0, '#04080b'); G.addColorStop(1, '#0d2530'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); };
export function poster(o = {}) {
  const g = B.g; ground(g); g.save(); g.beginPath(); g.arc(560, 540, 484, 0, TAU); g.clip(); photo('kelF', 247 / 985, 20 / 554, 490 / 985, 488 / 554, 70, 52, 982, 976, {}); g.restore(); arrow(190, 480, 900, 480, { c: '#ffffff', w: 34, h: 92 }); if (o.bare) return;
  put(A`شرقًا`, 1850, 470, 270, { al: 'r', c: K.y }); put(A`دائمًا!`, 1850, 800, 240, { al: 'r', c: '#ffffff' });
}
