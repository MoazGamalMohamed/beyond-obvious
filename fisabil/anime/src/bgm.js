// Soft moving backgrounds in place of fans of rays: each film gives its own small motif.
// softBack(k, motif) returns a function with the same call as rays(g, x, y, t, [colour]).
import * as E from './engine.js'; const { W, H, rng } = E, PI = Math.PI, TAU = PI * 2;
export function softBack(k, motifs) {
  // light without a visible edge (an edge looks like a sun or a halo)
  const glow = (g, x, y, r, c, a) => { const q = g.createRadialGradient(x, y, 0, x, y, r * 1.25); for (const [p, v] of [[0, 1], [.18, .86], [.36, .58], [.54, .31], [.72, .12], [.88, .03], [1, 0]]) q.addColorStop(p, `rgba(${c},${a * v})`); g.save(); g.globalCompositeOperation = 'lighter'; g.translate(x, y); g.scale(1.9, .8); g.translate(-x, -y); g.fillStyle = q; g.fillRect(x - r * 1.25, y - r * 1.25, r * 2.5, r * 2.5); g.restore(); }, base = c => c.replace(/,\s*[\d.]+\)$/, '').replace(/^rgba?\(/, '');
  const now = t => { const L = k.TL.lines; let i = 0; while (i + 1 < L.length && L[i + 1].t0 - .1 <= t) i++; return i; };
  const kinds = [
    // wide bands, all parallel, drifting slowly
    (g, c, t) => { g.save(); g.translate(960, 540); g.rotate(-.42); g.fillStyle = c; for (let i = -5; i <= 5; i++) { const x = i * 330 + (t * 26) % 330; g.fillRect(x, -1300, 120 + 40 * ((i + 5) % 3), 2600); } g.restore(); },
    // round soft hills along the bottom
    (g, c, t) => { g.fillStyle = c; for (const [b, a, w, p] of [[600, 90, .0034, .4], [760, 70, .0049, 2.1]]) { g.beginPath(); g.moveTo(-20, H + 40); for (let x = -20; x <= W + 20; x += 30) g.lineTo(x, b - a * Math.sin(x * w + p + t * .06)); g.lineTo(W + 20, H + 40); g.fill(); } },
    // the motif, floating
    (g, c, t, s) => { const R = rng(s * 7 + 3); for (let i = 0; i < 15; i++) { const x = (R() * 2200 + t * (10 + 16 * R())) % 2200 - 140, y = -40 + (i % 5) * 230 + 120 * R() + 16 * Math.sin(t * .8 + i); g.save(); g.translate(x, y); g.rotate(.3 * Math.sin(t * .4 + i * 2)); g.fillStyle = g.strokeStyle = c; g.lineWidth = 12; motifs[(i + s) % motifs.length](g, 44 + 46 * R()); g.restore(); } },
  ];
  return (g, x, y, t, cs) => { const c = cs[0], i = now(t); g.save(); kinds[i % 3](g, c, t, i); g.restore(); glow(g, x, Math.max(y, 640) + 60, 640, base(c), .3); };
}
// ---- small motifs: each is drawn round 0,0 with radius r in one colour
const circ = (g, x, y, r) => { g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); };
export const MOT = {
  clover: (g, r) => { for (let i = 0; i < 3; i++) circ(g, Math.cos(i * 2.1 - 1.57) * r * .44, Math.sin(i * 2.1 - 1.57) * r * .44, r * .4); },
  drop: (g, r) => { g.beginPath(); g.moveTo(0, -r); g.bezierCurveTo(r * .3, -r * .4, r * .7, 0, r * .6, r * .4); g.arc(0, r * .4, r * .6, 0, PI); g.bezierCurveTo(-r * .7, 0, -r * .3, -r * .4, 0, -r); g.fill(); },
  dots: (g, r) => { for (const [x, y, q] of [[0, 0, .3], [.8, .3, .2], [.2, .9, .24]]) circ(g, x * r, y * r, q * r); },
  book: (g, r) => { for (const q of [-1, 1]) { g.beginPath(); g.roundRect(q > 0 ? r * .06 : -r * .86, -r * .56, r * .8, r * 1.1, 8); g.fill(); } },
  popcorn: (g, r) => { for (const [x, y, q] of [[-.4, -.1, .42], [.35, -.25, .46], [.1, .35, .44], [-.15, -.5, .34]]) circ(g, x * r, y * r, q * r); },
  wave: (g, r) => { g.beginPath(); for (let i = 0; i <= 24; i++) g.lineTo((i / 12 - 1) * r * 1.3, Math.sin(i / 24 * TAU * 1.5) * r * .4); g.lineCap = 'round'; g.stroke(); },
  tiles: (g, r) => { for (const [x, y] of [[0, 0], [1, 0], [0, 1], [1, 1]]) { g.beginPath(); g.roundRect((x - 1) * r * .8 + 5, (y - 1) * r * .8 + 5, r * .7, r * .7, 9); g.fill(); } },
  kernels: (g, r) => { for (let i = 0; i < 9; i++) { g.beginPath(); g.roundRect((i % 3 - 1.5) * r * .6, (Math.floor(i / 3) - 1.5) * r * .6, r * .5, r * .5, r * .18); g.fill(); } },
  sprout: (g, r) => { g.beginPath(); g.moveTo(0, r); g.quadraticCurveTo(r * .1, 0, 0, -r * .1); g.lineCap = 'round'; g.stroke(); circ(g, -r * .42, -r * .34, r * .34); circ(g, r * .42, -r * .5, r * .36); },
  spark: (g, r) => { g.lineCap = 'round'; for (let i = 0; i < 5; i++) { const a = i / 5 * PI + .2; g.beginPath(); g.moveTo(-Math.cos(a) * r * .7, -Math.sin(a) * r * .7); g.lineTo(Math.cos(a) * r * .7, Math.sin(a) * r * .7); g.stroke(); } },
  zig: (g, r) => { g.lineCap = 'round'; [.25, .6, 1, .45, .7, .2].forEach((h, i) => { g.beginPath(); g.moveTo((i / 2.5 - 1) * r, -h * r * .6); g.lineTo((i / 2.5 - 1) * r, h * r * .6); g.stroke(); }); }, // bars of a shaking needle (a zigzag reads as the letters W, M, N)
  dash: (g, r) => { g.lineCap = 'round'; g.setLineDash([r * .5, r * .42]); g.beginPath(); g.arc(0, r * .6, r * 1.1, PI * 1.2, PI * 1.8); g.stroke(); g.setLineDash([]); },
  cloud: (g, r) => { circ(g, -r * .5, .1 * r, r * .38); circ(g, 0, -.12 * r, r * .52); circ(g, r * .55, .1 * r, r * .4); g.beginPath(); g.roundRect(-r * .85, r * .06, r * 1.8, r * .44, r * .2); g.fill(); },
  bird: (g, r) => { g.lineCap = 'round'; g.beginPath(); g.moveTo(-r, -r * .2); g.quadraticCurveTo(-r * .4, -r * .6, 0, 0); g.quadraticCurveTo(r * .4, -r * .6, r, -r * .2); g.stroke(); },
  bubble: (g, r) => { g.beginPath(); g.arc(0, 0, r * .6, 0, 7); g.stroke(); circ(g, r * .9, -r * .6, r * .2); },
  tile1: (g, r) => { g.beginPath(); g.roundRect(-r * .6, -r * .6, r * 1.2, r * 1.2, 14); g.stroke(); },
};
