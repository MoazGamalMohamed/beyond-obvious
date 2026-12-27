// cover.js: the picture of Lecture 25 in the list of videos: the man who vanished and the torn electron
import * as B from 'board'; import { K, M, A, put, line, dot, ring, poly, alpha, lerp, rrect, TAU, PI } from 'board'; import { half, glow, card, HA, HB } from './kit.js';
const ground = g => { const G = g.createLinearGradient(0, 0, 1000, 1080); G.addColorStop(0, '#081821'); G.addColorStop(1, '#17394a'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); };
let veil;                                                                       // the ground once more, fading out to the right: the photograph has no edge on its left side
const soft = () => { if (veil) return veil; veil = document.createElement('canvas'); veil.width = 1920; veil.height = 1080; const v = veil.getContext('2d'); ground(v); v.globalCompositeOperation = 'destination-in'; const F = v.createLinearGradient(985, 0, 1330, 0); F.addColorStop(0, 'rgba(0,0,0,1)'); F.addColorStop(1, 'rgba(0,0,0,0)'); v.fillStyle = F; v.fillRect(0, 0, 1920, 1080); return veil; };
export function poster(o = {}) {
  const g = B.g; ground(g); g.save(); g.beginPath(); g.rect(970, 0, 950, 1080); g.clip(); card('ettore', 1452, 600, 1000, 1, { rot: 0 }); g.fillStyle = 'rgba(14,52,78,.20)'; g.fillRect(960, 0, 960, 1080); g.restore(); g.drawImage(soft(), 0, 0, 1920, 1080);
  half(285, 800, 215, -1, { look: [.6, -.2], lit: .55 }); half(655, 800, 215, 1, { look: [-.3, -.2], lit: .55 }); if (o.bare) return;
  put(A`تنبّأ به`, 960, 235, 205, { al: 'r', c: '#ffffff' }); put(A`ثم اختفى`, 960, 500, 225, { al: 'r', c: K.y });
}
