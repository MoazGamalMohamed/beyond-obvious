// cover.js: the picture of Lecture 31 in the list of videos: two sheets of atoms turned against each other and their pattern
import * as B from 'board'; import { A, M, put, K } from 'board'; import { sheets, hol } from './kit.js';
const ground = g => { const G = g.createLinearGradient(0, 0, 1000, 1080); G.addColorStop(0, '#081821'); G.addColorStop(1, '#17394a'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); };
export function poster(o = {}) {
  const g = B.g; ground(g); sheets(520, 540, 490, 46, 6.2 * Math.PI / 180, { r: 9 }); if (o.bare) return;
  put(A`كسور`, 1850, 420, 250, { al: 'r', c: K.y }); put(A`بلا مجال!`, 1850, 760, 230, { al: 'r', c: '#ffffff' });
}
