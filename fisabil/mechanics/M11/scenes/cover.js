// cover.js: the cover of Lecture 11: the gold leaf in the dark, most particles go through, one comes back
import * as B from 'board'; import { K, A, M, put, line } from 'board'; import { over } from './kit.js'; import { shotLab, dir, HT } from './rig3d.js';
export const poster = () => {
  const P = []; for (let i = 0; i < 12; i++) P.push([-3.6 + i * .33, HT, 0, 1.1]); for (let i = 0; i < 9; i++) P.push([...dir([.02, -.05, .07, .01, -.12, .2, -.02, .05, .33][i], .5 + i * .33), 1.1]); for (let i = 0; i < 7; i++) P.push([...dir(2.55, .3 + i * .36), 2.0 + i * .12]);
  shotLab({ cam: [-2.4, 3.6, 7.0], look: [.1, .5, .2], fov: 40, lamp: 1, scr: 1, p: P, f: [[0, 0, 1], [.05, .1, .8], [-.06, -.1, .9], [.1, -.05, .7], [-.13, .08, .8], [.2, .1, .6], [.33, 0, .7], [-.02, .2, .7], [2.55, 0, 1.6]] });
  const g = B.g, d = g.createLinearGradient(0, 0, 0, 1080); d.addColorStop(0, 'rgba(3,7,11,.1)'); d.addColorStop(.5, 'rgba(3,7,11,0)'); d.addColorStop(1, 'rgba(3,7,11,.93)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*ارتدّت إلى الخلف!`, 1850, 740, 210, { c: K.y }); put(A`النواة التي لم يرها أحد`, 1850, 910, 140, { c: K.w }); put(A`الميكانيكا التحليليّة {m|\cdot} {m|11}`, 80, 1010, 72, { al: 'l', c: K.s }); });
};
