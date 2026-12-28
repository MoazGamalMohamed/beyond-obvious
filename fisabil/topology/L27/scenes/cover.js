// cover.js: the picture of Lecture 27 in the list of videos: the wheel of eight answers inside the compass of the classes
import * as B from 'board'; import { K, M, A, put, line, dot, ring, TAU, PI } from 'board'; import { glow, compass, wheel } from './kit.js';
const ground = g => { const G = g.createLinearGradient(0, 0, 1000, 1080); G.addColorStop(0, '#081821'); G.addColorStop(1, '#17394a'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); };
export function poster(o = {}) {
  const g = B.g, X = 480, Y = 540, R = 415; ground(g); glow(X, Y, 760, 760, .22, '92,200,234'); dot(X, Y, R * 1.02, '#0d242f'); wheel(X, Y, R, .35, { r0: .30 }); ring(X, Y, R + 18, { c: '#cfe0e6', w: 16 }); for (let i = 0; i < 64; i++) { const h = i / 64 * TAU, r = i % 8 ? R + 32 : R + 26; line([[X + r * Math.cos(h), Y + r * Math.sin(h)], [X + (R + 48) * Math.cos(h), Y + (R + 48) * Math.sin(h)]], { c: '#8fb3c4', w: i % 8 ? 5 : 10 }); } compass(X, Y, R * .30, { names: 0 }); if (o.bare) return;
  put(A`جدول دوريّ`, 1850, 430, 212, { al: 'r', c: '#ffffff' }); put(A`ثانٍ!`, 1850, 830, 340, { al: 'r', c: K.y });
}
