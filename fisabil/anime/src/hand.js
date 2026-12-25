// A drawn open hand (palm, four fingers, thumb) for the flat characters. (x, y) = middle of the palm, d = 1: the thumb is on the left side, -1: on the right side.
const INK = '#1a0838';
export function openHand(g, x, y, s, d, skin, t = 0, rot = 0) {
  const F = [[-26, -.3, 58], [-9, -.1, 72], [9, .08, 68], [25, .28, 52]], sway = .05 * Math.sin(t * 3.1 + d);
  g.save(); g.translate(x, y); g.scale(s * d, s); g.rotate(rot + sway); g.lineCap = 'round'; g.lineJoin = 'round';
  const pass = (c, w) => { g.strokeStyle = c; g.fillStyle = c;
    F.forEach(([fx, a, l], i) => { const b = a + .05 * Math.sin(t * 2.6 + i * .8); g.lineWidth = 17 + w; g.beginPath(); g.moveTo(fx, -14); g.lineTo(fx + Math.sin(b) * l, -14 - Math.cos(b) * l); g.stroke(); });
    g.lineWidth = 18 + w; g.beginPath(); g.moveTo(-22, 14); g.quadraticCurveTo(-50, 4, -60, -24); g.stroke();
    g.beginPath(); g.ellipse(0, 4, 36 + w / 2, 34 + w / 2, 0, 0, 7); g.fill(); };
  pass(INK, 20); pass(skin, 0);
  g.strokeStyle = 'rgba(26,8,56,.28)'; g.lineWidth = 5; g.beginPath(); g.moveTo(-16, 6); g.quadraticCurveTo(2, 14, 20, 2); g.stroke();
  g.restore();
}
// A relaxed closed hand of the same size as the old round one: folded fingers and a thumb.
export function closedHand(g, x, y, d, skin, r = 34, rot = 0) {
  const s = r / 34; g.save(); g.translate(x, y); g.rotate(rot); g.scale(s * d, s); g.lineCap = g.lineJoin = 'round'; g.strokeStyle = INK; g.fillStyle = skin;
  g.lineWidth = 12; g.beginPath(); g.ellipse(0, 0, 36, 33, 0, 0, 7); g.fill(); g.stroke();
  g.lineWidth = 5; g.strokeStyle = 'rgba(26,8,56,.55)'; for (const [a, b] of [[-9, 30], [3, 31], [15, 27]]) { g.beginPath(); g.moveTo(a + 6, b); g.lineTo(a + 8, b - 17); g.stroke(); }
  g.strokeStyle = INK; g.lineWidth = 9; g.beginPath(); g.ellipse(-24, -10, 13, 21, .5, 0, 7); g.fillStyle = skin; g.fill(); g.stroke(); g.restore();
}
// The hand at the end of a drawn arm: open when it is lifted, closed (relaxed) when it hangs or holds something. h = hand, S = shoulder, d = side (1 right, -1 left), r = size.
export function autoHand(g, h, S, d, skin, r = 34, t = 0) {
  const ex = (S[0] + h[0]) / 2 + d * 34, ey = (S[1] + h[1]) / 2 + 40, dx = h[0] - ex, dy = h[1] - ey;
  if ((h[1] < S[1] + 10 || h[2] === 'dn' || h[2] === 'up') && h[2] !== 'cl' && h[2] !== 'hold') openHand(g, h[0], h[1], r / 34 * .74, d, skin, t, d * Math.atan2(dx, -dy)); else closedHand(g, h[0], h[1], d, skin, r, Math.atan2(dy, dx) - Math.PI / 2);
}
