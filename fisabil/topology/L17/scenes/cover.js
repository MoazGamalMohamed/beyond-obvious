// cover.js: the cover of the video (engine/poster.js): electrons run through a bar of iron and all of them drift to one side; what pushes them is only a dashed outline of a hand: who is it?
import * as B from 'board'; import { K, A, put, TAU, PI, rng } from 'board'; import { electron } from './kit.js';
const X0 = -60, X1 = 1190, Y0 = 200, Y1 = 640, SIDE = 58;                                              // the bar from above, its front side below
function bar(g, S) {
  const G = g.createLinearGradient(0, Y0, 0, Y1); [[0, '#8b98a3'], [.22, '#c3ced6'], [.5, '#97a4ae'], [.8, '#6f7c87'], [1, '#5d6973']].forEach(([a, c]) => G.addColorStop(a, c));
  g.save(); g.shadowColor = 'rgba(0,0,0,.7)'; g.shadowBlur = 60 * S; g.shadowOffsetY = 26 * S; g.fillStyle = '#2f3840'; g.fillRect(X0, Y0, X1 - X0, Y1 - Y0 + SIDE); g.restore(); g.fillStyle = G; g.fillRect(X0, Y0, X1 - X0, Y1 - Y0);
  { const F = g.createLinearGradient(0, Y1, 0, Y1 + SIDE); F.addColorStop(0, '#46515a'); F.addColorStop(1, '#222a31'); g.fillStyle = F; g.fillRect(X0, Y1, X1 - X0, SIDE); } g.fillStyle = 'rgba(255,255,255,.55)'; g.fillRect(X0, Y0, X1 - X0, 4); g.fillRect(X0, Y1 - 2, X1 - X0, 4);
  const r = rng(17); g.save(); g.beginPath(); g.rect(X0, Y0, X1 - X0, Y1 - Y0); g.clip(); for (let i = 0; i < 150; i++) { const y = Y0 + r() * (Y1 - Y0), x = X0 + r() * 1100, l = 140 + 420 * r(); g.strokeStyle = r() > .5 ? 'rgba(255,255,255,.10)' : 'rgba(10,20,28,.12)'; g.lineWidth = 1 + 2 * r(); g.beginPath(); g.moveTo(x, y); g.lineTo(x + l, y); g.stroke(); } g.restore();
}
const road = (y0, b) => x => y0 - b * Math.max(0, (x - 60) / 1200) ** 1.9;                              // straight at first, then more and more to the side
const RUN = [[290, 40, 395, 41], [410, 150, 250, 45], [385, 150, 770, 45], [545, 300, 545, 50], [560, 360, 960, 50]];      // where it starts, how far it bends, where it is now, its size
function runners(g) {
  for (const [y0, b, x, r] of RUN) { const f = road(y0, b), n = 26, step = 13; g.save(); g.lineCap = 'round'; for (let k = 0; k < n; k++) { const u = 1 - k / n, a = x - step * k, c = a - step; g.globalAlpha = .62 * u ** 1.3; g.strokeStyle = '#7fe2ff'; g.lineWidth = r * 1.45 * (.35 + .65 * u); g.beginPath(); g.moveTo(a, f(a)); g.lineTo(c, f(c)); g.stroke(); } g.restore(); }
  for (const [y0, b, x, r] of RUN) { const f = road(y0, b), s = (f(x + 5) - f(x - 5)) / 10, n = Math.hypot(1, s); electron(x, f(x), r, { look: [1 / n, s / n] }); }
}
const HAND = [[-58, 230], [-60, 150], [-66, 92], [-92, 60], [-126, 14], [-146, -26], [-138, -52], [-112, -46], [-86, -12], [-66, -6], [-68, -60], [-72, -128], [-66, -158], [-46, -160], [-37, -132], [-31, -66], [-23, -66], [-21, -140], [-17, -182], [2, -192], [19, -178], [19, -136], [17, -64], [25, -62], [37, -128], [45, -162], [65, -166], [77, -148], [71, -104], [55, -44], [62, -36], [82, -80], [95, -108], [114, -106], [119, -86], [107, -44], [90, 12], [80, 66], [66, 112], [60, 150], [58, 230]];
function ghost(g, x, y, s, rot, S) {                                                                    // the hand that nobody sees
  const P = HAND.map(([u, v]) => [x + s * (u * Math.cos(rot) - v * Math.sin(rot)), y + s * (u * Math.sin(rot) + v * Math.cos(rot))]), path = () => { g.beginPath(); g.moveTo(...P[0]); for (let i = 1; i < P.length - 1; i++) { const a = P[i], b = P[i + 1]; g.quadraticCurveTo(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2); } g.lineTo(...P.at(-1)); };
  g.save(); path(); const G = g.createLinearGradient(0, y - 190 * s, 0, y + 150 * s); G.addColorStop(0, 'rgba(255,220,120,.40)'); G.addColorStop(1, 'rgba(255,220,120,.06)'); g.fillStyle = G; g.fill(); g.setLineDash([30, 20]); g.lineCap = 'butt'; g.lineJoin = 'round'; g.shadowColor = '#ffb21a'; g.shadowBlur = 34 * S; g.lineWidth = 11; g.strokeStyle = '#ffe9ad'; path(); g.stroke(); g.shadowBlur = 0; g.strokeStyle = '#ffffff'; g.lineWidth = 7; path(); g.stroke(); g.restore();
}
export function poster(o = {}) {
  const g = B.g, q = { tx: 1866, ...o }, S = g.getTransform().a, over = f => { g.save(); g.shadowColor = 'rgba(2,8,14,.95)'; g.shadowBlur = 30 * S; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(700, 620, 60, 700, 620, 1400); G.addColorStop(0, '#5a3d2c'); G.addColorStop(.45, '#2a1f22'); G.addColorStop(1, '#0b0a10'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  bar(g, S); runners(g); ghost(g, 640, 860, 2.05, .10, S);
  if (!q.bare) over(() => { put(A`من`, q.tx, 410, 320, { c: K.w, p: 1 }); put(A`يدفعها؟`, q.tx, 800, 272, { c: K.y, p: 1 }); });
}
