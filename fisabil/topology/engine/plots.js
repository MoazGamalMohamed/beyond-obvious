// plots.js: framed plots on the board: plotBox(x, y, width, height, [x range], [y range]) gives the two scales and the frame with ticks (Lectures 5 to 9 and the problem sessions)
import * as B from 'board'; import { K, M, A, put, line, rrect, num, lin } from 'board';
const f1 = v => { const s = Math.abs(v - Math.round(v)) < 1e-9 ? String(Math.round(Math.abs(v))) : Math.abs(v).toFixed(Math.abs(v * 10 - Math.round(v * 10)) < 1e-6 ? 1 : 2); return s; };
export const plotBox = (x0, y0, W, H, [xa, xb], [ya, yb]) => {
  const x = v => x0 + W * (v - xa) / (xb - xa), y = v => y0 + H - H * (v - ya) / (yb - ya);
  const frame = (o = {}) => { rrect(x0, y0, W, H, 0, 'rgba(8,18,24,.55)', { s: '#9fb4bf', w: 4 }); const z = o.z ?? 50; (o.xt || []).forEach(v => { line([[x(v), y0 + H], [x(v), y0 + H - 16]], { c: '#9fb4bf', w: 3 }); line([[x(v), y0], [x(v), y0 + 16]], { c: '#9fb4bf', w: 3 }); sg(v, x(v), y0 + H + z * .98, z, 'c'); }); (o.yt || []).forEach(v => { line([[x0, y(v)], [x0 + 16, y(v)]], { c: '#9fb4bf', w: 3 }); line([[x0 + W, y(v)], [x0 + W - 16, y(v)]], { c: '#9fb4bf', w: 3 }); sg(v, x0 - 18, y(v) + z * .33, z, 'r'); }); if (o.xl) put(o.xl, o.xlx ?? x0 + W, y0 + H + z * 2.25, z * 1.1, { c: K.s, al: 'r' }); if (o.yl) put(o.yl, x0, y0 - 22, z * 1.1, { c: K.s, al: 'l' }); };
  return { x, y, frame, x0, y0, W, H };
};
// a signed number with a true minus sign
export const sg = (v, x, y, z, al, o = {}) => { const s = f1(v), n = num(s, x, y, z, { al, c: K.s, ...o, a: 0 }), wd = Array.from(s).reduce((a, c) => a + (c === '.' ? .28 : .5), 0) * z; if (v < 0) { const X = al === 'c' ? x + z * .16 : x; num(s, X, y, z, { al, c: K.s, ...o }); const L = al === 'c' ? X - wd / 2 : X - wd; line([[L - z * .44, y - z * .27], [L - z * .10, y - z * .27]], { c: o.c || K.s, w: Math.max(2.5, z * .055) }); } else num(s, x, y, z, { al, c: K.s, ...o }); };
