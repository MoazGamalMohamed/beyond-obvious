// cover.js: the picture of Lecture 25 in the list of videos: the man who vanished and the torn electron
import * as B from 'board'; import { K, M, A, put, line, dot, ring, poly, alpha, lerp, rrect, TAU, PI } from 'board'; import { half, glow, card, HA, HB } from './kit.js';
export function poster(o = {}) {
  const g = B.g, G = g.createLinearGradient(0, 0, 1920, 1080); G.addColorStop(0, '#0a1c26'); G.addColorStop(1, '#1d4152'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080);
  glow(1450, 560, 620, 560, .42, '120,190,230'); g.save(); g.beginPath(); g.rect(1010, 0, 910, 1080); g.clip(); card('ettore', 1450, 640, 900, 1); g.restore(); const F = g.createLinearGradient(1000, 0, 1300, 0); F.addColorStop(0, '#12303e'); F.addColorStop(1, 'rgba(18,48,62,0)'); g.fillStyle = F; g.fillRect(960, 0, 340, 1080);
  half(300, 740, 250, -1, { look: [.6, -.2], lit: 1 }); half(660, 740, 250, 1, { look: [-.3, -.2], lit: 1 }); if (o.bare) return;
  put(A`تنبّأ به`, 940, 210, 200, { al: 'r', c: '#ffffff' }); put(A`ثم اختفى`, 940, 430, 230, { al: 'r', c: K.y });
}
