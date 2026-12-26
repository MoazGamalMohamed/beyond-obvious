// cover.js: the cover of the video (engine/poster.js): the tip of a pencil stands on one sheet of its own graphite; under it the second cone opens, tip to tip; the question: how did the electron lose its mass?
import * as B from 'board'; import { K, A, put, rng, TAU, dot, line } from 'board';
const TX = 610, TY = 560;                                                                             // the tip: the pencil above, the cone of the filled seats below
const flatten = (X, Z) => { const s = 1 / (1 - Z * .00062); return [TX + X * s, TY + Z * .30 * s]; };                          // the sheet, seen from the side
function sheet(g) {                                                                                   // honeycomb in the plane of the tip
  const b = 46, S3 = Math.sqrt(3); g.save(); g.lineCap = 'round';
  for (let i = -22; i <= 22; i++) for (let j = -13; j <= 13; j++) {
    const x = (i - j) * S3 / 2 * b, z = (i + j) * 1.5 * b; if (Math.abs(x) > 900 || Math.abs(z) > 520) continue; const E = [[x, z - b], [x + S3 / 2 * b, z + b / 2], [x - S3 / 2 * b, z + b / 2]], [px, py] = flatten(x, z), r = Math.hypot(x / 760, z / 470), a = Math.max(0, 1 - r) ** .8; if (a <= .01) continue;
    for (const [x1, z1] of E) { const [qx, qy] = flatten(x1, z1); g.globalAlpha = .75 * a; g.strokeStyle = '#8fdcf5'; g.lineWidth = 2.6 * (1 + z * .0008); g.beginPath(); g.moveTo(px, py); g.lineTo(qx, qy); g.stroke(); }
    g.globalAlpha = a; g.fillStyle = '#e8fbff'; g.beginPath(); g.ellipse(px, py, 5, 3.4, 0, 0, TAU); g.fill();
  } g.restore();
}
function lowerCone(g, H = 455, R = 430) {
  g.save(); const y1 = TY + H, ry = R * .2, L = g.createLinearGradient(0, TY, 0, y1 + ry); L.addColorStop(0, 'rgba(235,250,255,.98)'); L.addColorStop(.22, 'rgba(92,200,234,.95)'); L.addColorStop(.7, 'rgba(30,110,160,.92)'); L.addColorStop(1, 'rgba(14,60,96,.9)');
  g.shadowColor = 'rgba(90,200,255,.7)'; g.shadowBlur = 60 * g.getTransform().a; g.fillStyle = L; g.beginPath(); g.moveTo(TX, TY); g.lineTo(TX + R, y1); g.ellipse(TX, y1, R, ry, 0, 0, Math.PI); g.closePath(); g.fill(); g.shadowBlur = 0;
  const D = g.createLinearGradient(TX - R, 0, TX + R, 0); D.addColorStop(0, 'rgba(4,18,30,.55)'); D.addColorStop(.36, 'rgba(255,255,255,.20)'); D.addColorStop(.62, 'rgba(255,255,255,0)'); D.addColorStop(1, 'rgba(4,18,30,.6)'); g.fillStyle = D; g.fill();
  g.strokeStyle = 'rgba(225,248,255,.5)'; for (let k = 1; k <= 6; k++) { const u = k / 6.6; g.lineWidth = 2 + 1.4 * u; g.beginPath(); g.ellipse(TX, TY + H * u, R * u, ry * u, 0, 0, Math.PI); g.stroke(); }
  for (let k = 0; k <= 12; k++) { const f = Math.PI * k / 12; g.lineWidth = 2.2; g.strokeStyle = 'rgba(225,248,255,.34)'; g.beginPath(); g.moveTo(TX, TY); g.lineTo(TX + R * Math.cos(f), y1 + ry * Math.sin(f)); g.stroke(); } g.restore();
}
function pencil(g, R = 205, H = 345) {
  const y0 = TY - H, F = [[-R, -R / 2, '#c98a12', '#e0a321'], [-R / 2, R / 2, '#f2b62c', '#ffd35c'], [R / 2, R, '#b5790c', '#9c6606']], dip = [34, 62, 34]; g.save();
  const W = g.createLinearGradient(TX - R, 0, TX + R, 0); W.addColorStop(0, '#a9743f'); W.addColorStop(.38, '#f3d3a0'); W.addColorStop(.62, '#e2b67c'); W.addColorStop(1, '#8a5a2c'); g.fillStyle = W; g.beginPath(); g.moveTo(TX - R, y0 - 6); g.lineTo(TX + R, y0 - 6); g.lineTo(TX, TY); g.closePath(); g.fill();
  const Q = rng(5); g.save(); g.clip(); for (let i = 0; i < 26; i++) { const x = (2 * Q() - 1) * R * .96, u = .25 + .6 * Q(); g.strokeStyle = 'rgba(120,72,30,' + (.10 + .16 * Q()) + ')'; g.lineWidth = 2 + 2 * Q(); g.beginPath(); g.moveTo(TX + x, y0); g.lineTo(TX + x * (1 - u), y0 + H * u); g.stroke(); } g.restore();
  const G = g.createLinearGradient(TX - R * .3, 0, TX + R * .3, 0); G.addColorStop(0, '#20262b'); G.addColorStop(.4, '#8b979f'); G.addColorStop(.6, '#4a545b'); G.addColorStop(1, '#14181c'); g.fillStyle = G; const v = .33; g.beginPath(); g.moveTo(TX - R * v, TY - H * v); g.quadraticCurveTo(TX, TY - H * v + 26, TX + R * v, TY - H * v); g.lineTo(TX, TY); g.closePath(); g.fill();
  F.forEach(([a, b, c0, c1], i) => { const C = g.createLinearGradient(TX + a, 0, TX + b, 0); C.addColorStop(0, c0); C.addColorStop(1, c1); g.fillStyle = C; g.beginPath(); g.moveTo(TX + a, -20); g.lineTo(TX + b, -20); g.lineTo(TX + b, y0 - 4); g.quadraticCurveTo(TX + (a + b) / 2, y0 - 4 + dip[i] * 1.5, TX + a, y0 - 4); g.closePath(); g.fill(); });
  g.fillStyle = 'rgba(255,255,255,.34)'; g.fillRect(TX - R / 2 + 16, -20, 15, y0 + 14); g.restore();
}
export function poster(o = {}) {
  const g = B.g, q = { tx: 1850, ...o }, S = g.getTransform().a, over = f => { g.save(); g.shadowColor = 'rgba(2,8,14,.95)'; g.shadowBlur = 30 * S; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(TX, TY, 40, TX, TY, 1350); G.addColorStop(0, '#2c5f7c'); G.addColorStop(.42, '#122c3d'); G.addColorStop(1, '#050d14'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  lowerCone(g); sheet(g);
  { const Q = rng(9); g.save(); g.lineCap = 'round'; for (let i = 0; i < 620; i++) { const u = Q(), X = -780 * u, y = (Q() - .5) * 34, [a, c] = flatten(X, y + 6), [d, e] = flatten(X + 26 + 30 * Q(), y + 6); g.globalAlpha = .20 + .4 * Q(); g.strokeStyle = Q() < .5 ? '#c3ccd2' : '#8d989f'; g.lineWidth = 1.5 + 3 * Q(); g.beginPath(); g.moveTo(a, c); g.lineTo(Math.min(d, TX), e); g.stroke(); } g.restore(); }    // the line that the pencil has drawn
  g.save(); g.shadowColor = 'rgba(0,0,0,.55)'; g.shadowBlur = 40 * S; pencil(g); g.restore();
  { const G = g.createRadialGradient(TX, TY, 0, TX, TY, 190); G.addColorStop(0, 'rgba(255,255,255,1)'); G.addColorStop(.12, 'rgba(255,236,170,.9)'); G.addColorStop(.4, 'rgba(255,190,90,.28)'); G.addColorStop(1, 'rgba(255,190,90,0)'); g.save(); g.globalCompositeOperation = 'lighter'; g.fillStyle = G; g.fillRect(TX - 200, TY - 200, 400, 400); g.restore(); }
  if (!q.bare) over(() => { put(A`كيف فقد`, q.tx, 300, 235, { c: K.w, p: 1 }); put(A`الإلكترون`, q.tx, 585, 215, { c: K.w, p: 1 }); put(A`كتلته؟`, q.tx, 905, 290, { c: K.y, p: 1 }); });
}
