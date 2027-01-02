// cover.js: the cover of Lecture 2: the three ramps, the balls in the middle of the race
import * as B from 'board'; import { K, A, M, put } from 'board'; import { over } from './kit.js'; import { shotRace } from './ramps3d.js';
export const poster = () => {
  shotRace(.52, { cam: [2.5, 1.95, 3.0], look: [.72, .72, 0], fov: 36 });
  const g = B.g, d = g.createLinearGradient(0, 0, 0, 1080); d.addColorStop(0, 'rgba(3,7,11,.8)'); d.addColorStop(.36, 'rgba(3,7,11,0)'); d.addColorStop(.66, 'rgba(3,7,11,0)'); d.addColorStop(1, 'rgba(3,7,11,.88)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*أيّ منحدر أسرع؟`, 960, 262, 180, { al: 'c', c: K.y }); put(A`معادلة أويلر ولاغرانج`, 1840, 985, 110, { c: K.w }); put(A`الميكانيكا التحليليّة {m|\cdot} {m|2}`, 80, 985, 72, { al: 'l', c: K.s }); });
};
