// Things are held, not floating (from case 21 on): an arm that comes into the picture, the thing in its hand, the closed fingers over it; and a square magnifier that somebody holds.
import { closedHand } from './hand.js';
const INK = '#1a0838';
const stroke = (g, P, c, w) => { g.strokeStyle = c; g.lineWidth = w; g.lineCap = g.lineJoin = 'round'; g.beginPath(); g.moveTo(...P[0]); g.quadraticCurveTo(...P[1], ...P[2]); g.stroke(); };
// hand at (x, y), the arm comes from (fx, fy). o.sl sleeve, o.sk skin, o.r size of the hand, o.thing(g) = what it holds, drawn round the middle of the hand (between arm and fingers), o.bend, o.d side of the thumb
export function heldArm(g, x, y, fx, fy, o = {}) {
  const { sl = '#f0b428', sk = '#a86a40', r = 58, bend = .16, thing, d = fx > x ? 1 : -1, w = r * 1.5 } = o, dx = x - fx, dy = y - fy, m = [(x + fx) / 2 - dy * bend * d, (y + fy) / 2 + dx * bend * d], a = Math.atan2(y - m[1], x - m[0]), e = [x - Math.cos(a) * r * 1.15, y - Math.sin(a) * r * 1.15], P = [[fx, fy], m, e];
  stroke(g, P, INK, w + r * .42); stroke(g, P, sl, w);
  const n = [-Math.sin(a), Math.cos(a)], c = [e[0] - Math.cos(a) * r * .1, e[1] - Math.sin(a) * r * .1]; g.strokeStyle = 'rgba(26,8,56,.32)'; g.lineWidth = r * .2; g.beginPath(); g.moveTo(c[0] - n[0] * w * .44, c[1] - n[1] * w * .44); g.lineTo(c[0] + n[0] * w * .44, c[1] + n[1] * w * .44); g.stroke();
  if (thing) { g.save(); g.translate(x, y); thing(g); g.restore(); }
  closedHand(g, x, y, d, sk, r, a - Math.PI / 2);
}
const frame = (g, q, w, c) => { g.lineWidth = w; g.strokeStyle = c; g.beginPath(); g.roundRect(-q, -q, 2 * q, 2 * q, q * .36); g.stroke(); };
// the frame, the handle and the arm of a square magnifier: middle (x, y), half size r, rot = direction of the handle
export function squareFrame(g, x, y, r, rot = .7, o = {}) {
  const q = r * .92, c = Math.cos(rot), s = Math.sin(rot), b = Math.min(q * 1.3, q / Math.max(Math.abs(c), Math.abs(s))), h = b + Math.max(120, r * .55), H = [x + c * h, y + s * h], L = 1500, down = s > -.2;
  const F = o.from || [H[0] + (c >= 0 ? 1 : -1) * L * (down ? .42 : .8), H[1] + L * (down ? .8 : .5)];
  const bar = g => { g.rotate(rot); g.lineCap = 'round'; for (const [col, w] of [[INK, 64], ['#9a5a30', 40]]) { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); g.moveTo(b - h + (w < 50 ? 6 : 0), 0); g.lineTo(110, 0); g.stroke(); } };
  if (o.arm === 0) { g.save(); g.translate(...H); bar(g); g.restore(); } else heldArm(g, H[0], H[1], F[0], F[1], { ...o, thing: bar });
  g.save(); g.translate(x, y); frame(g, q, 48, INK); frame(g, q, 25, o.c || '#e8b03c'); g.restore();
}
// a square magnifier in the hand (hx, hy) of a person who stands there already: the handle ends in the closed fingers; rot = direction from the glass to the hand
export const frameAt = (hx, hy, r, rot) => { const q = r * .92, c = Math.cos(rot), s = Math.sin(rot), h = Math.min(q * 1.3, q / Math.max(Math.abs(c), Math.abs(s))) + Math.max(120, r * .55); return [hx - c * h, hy - s * h]; };
export function inHand(g, hx, hy, r, rot, sk = '#a86a40', o = {}) { const [x, y] = frameAt(hx, hy, r, rot); squareFrame(g, x, y, r, rot, { ...o, arm: 0 }); closedHand(g, hx, hy, Math.cos(rot) < 0 ? -1 : 1, sk, o.hr || 42, rot + Math.PI / 2); return [x, y]; }
// replaces the old round k.lens(x, y, r, zoom, direction)
export function squareLens(k, o0 = {}) { const st = k.st; let c;
  k.lens = (x, y, r, z, rot = .7, o = {}) => { if (r < 12) return; const s = st.sc, q = r * .92; c ||= document.createElement('canvas'); c.width = c.height = Math.ceil(2 * q * s); c.getContext('2d').drawImage(st.cv, (x - q / z) * s, (y - q / z) * s, 2 * q / z * s, 2 * q / z * s, 0, 0, c.width, c.height);
    st.ov(g => { g.save(); g.translate(x, y); g.beginPath(); g.roundRect(-q, -q, 2 * q, 2 * q, q * .36); g.clip(); g.drawImage(c, -q, -q, 2 * q, 2 * q); g.fillStyle = 'rgba(255,255,255,.16)'; g.beginPath(); g.moveTo(-q * .8, -q * .2); g.lineTo(-q * .1, -q * .9); g.lineTo(q * .2, -q * .9); g.lineTo(-q * .8, q * .12); g.closePath(); g.fill(); g.restore(); squareFrame(g, x, y, r, rot, { ...o0, ...o }); }); };
}
