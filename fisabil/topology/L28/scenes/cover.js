// cover.js: the picture of Lecture 28 in the list of videos: a crystal that is cut by its mirror, and four cones on its face
import * as B from 'board'; import { A, put, K } from 'board'; import { glow, salt, view, faceMap } from './kit.js';
const ground = g => { const G = g.createLinearGradient(0, 0, 1000, 1080); G.addColorStop(0, '#081821'); G.addColorStop(1, '#17394a'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); };
export function poster(o = {}) {
  const g = B.g; ground(g); glow(560, 620, 760, 700, .25, '92,200,234'); salt(view(560, 740, 290, .5, .40, .02), 5, { r: .19 }); faceMap(view(560, 380, 330, .5, .40, .02), { lines: 1, on: 1 }); if (o.bare) return;
  put(A`مرآة`, 1850, 440, 330, { al: 'r', c: K.y }); put(A`داخل البلّورة!`, 1850, 800, 170, { al: 'r', c: '#ffffff' });
}
