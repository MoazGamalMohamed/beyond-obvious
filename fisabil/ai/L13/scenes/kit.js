// kit.js: Lecture 13's logic chain, its colours (ink wanted = gold, ink not wanted = blue, error = red, good = green, slope = orange) and the drawings its pages share
import * as B from 'board'; import { setChain, wr } from 'kit'; import { K, M, A, put, line, dot, ring, rrect, poly, alpha, group, lerp, clip, arrow } from 'board'; import SIM from 'sim';
export * from '../../L12/scenes/kit.js'; export { SIM }; import { px } from '../../L02/scenes/kit.js'; export { code } from '../../L05/scenes/kit.js';
setChain([A`النزول التدرّجيّ العشوائيّ`, A`البرنامج كلّه`, A`ماذا تعلّم كلّ عصبون؟`, A`المثال العدائيّ`, A`متى لا نثق بها؟`]);
export const YES = K.y, NO = K.c, SL = K.o, BAD = K.r, GOOD = K.g;
export const DN = [A`صفر`, A`واحد`, A`اثنان`, A`ثلاثة`, A`أربعة`, A`خمسة`, A`ستّة`, A`سبعة`, A`ثمانية`, A`تسعة`];
// a map of 28 x 28 weights: gold = wants ink here, blue = wants no ink here, dark = does not care
const MAP = {}, mix = (a, b, u) => a.map((v, i) => Math.round(lerp(v, b[i], u)));
export const wmap = (s, x, y, S, o = {}) => { const id = s.slice(200, 900); let c = MAP[id]; if (!c) { c = MAP[id] = document.createElement('canvas'); c.width = c.height = 28; const g = c.getContext('2d'), d = g.createImageData(28, 28), b = px(s); for (let i = 0; i < 784; i++) { const v = (b[i] - 128) / 127, C = mix([13, 28, 36], v > 0 ? [255, 209, 92] : [86, 190, 232], Math.min(1, Math.abs(v) * 1.15)); d.data.set([...C, 255], 4 * i); } g.putImageData(d, 0, 0); }
  const g = B.g; g.save(); g.globalAlpha *= o.a ?? 1; g.imageSmoothingEnabled = false; g.drawImage(c, x, y, S, S); g.restore(); rrect(x - 3, y - 3, S + 6, S + 6, 6, null, { s: o.s || K.s, w: o.w ?? 3, a: o.a ?? 1 }); };
// the pot of soup with a spoon: u = 0 spoon in the pot, 1 = spoon lifted; r = angle of the stirring
export const pot = (x, y, s, u, r = 0) => group(x, y, s, () => { const g = B.g, ell = (cy, a, b, c) => { g.fillStyle = c; g.beginPath(); g.ellipse(0, cy, a, b, 0, 0, 2 * Math.PI); g.fill(); };
  rrect(-420, 20, 840, 60, 24, '#5f717b'); g.fillStyle = '#7d929d'; g.beginPath(); g.moveTo(-340, -110); g.lineTo(-320, 250); g.quadraticCurveTo(0, 350, 320, 250); g.lineTo(340, -110); g.closePath(); g.fill(); ell(-110, 340, 92, '#a9bbc4'); ell(-104, 312, 78, '#c8712f');
  for (let i = 0; i < 16; i++) { const a = i * 2.4 + r * (1.2 - i * .02), R = 40 + (i * 53) % 230, X = R * Math.cos(a), Y = -104 + .24 * R * Math.sin(a); g.fillStyle = ['#f0b34c', '#7fae54', '#e8dcc0'][i % 3]; g.beginPath(); g.ellipse(X, Y, 20, 11, a, 0, 7); g.fill(); }
  const sx = 130 * Math.cos(r) * (1 - u) + 60 * u, sy = -100 + 26 * Math.sin(r) * (1 - u) - 290 * u; line([[sx, sy], [sx + 230, sy - 250]], { c: '#d9b27a', w: 20 }); g.fillStyle = '#d9b27a'; g.beginPath(); g.ellipse(sx, sy, 62, 34, -.2, 0, 7); g.fill(); if (u > .05) { g.fillStyle = '#c8712f'; g.beginPath(); g.ellipse(sx, sy - 4, 48, 22, -.2, 0, 7); g.fill(); } });
// a sealed envelope
export const seal = (x, y, s, o = 0) => group(x, y, s, () => { rrect(-210, -130, 420, 270, 14, '#efe5c8', { s: '#b9a878', w: 5 }); poly(o > .5 ? [[-210, -126], [210, -126], [0, -290]] : [[-210, -126], [210, -126], [0, 40]], '#dccf9f'); if (o < .5) { dot(0, 34, 40, '#b2402f'); ring(0, 34, 40, { c: '#8a2f22', w: 5 }); } });
// repeatable random numbers for the drawings
export const lot = n => { const x = Math.sin(n * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); };
export const bell = n => Math.sqrt(-2 * Math.log(1e-9 + lot(n))) * Math.cos(6.28318 * lot(n + .37));
