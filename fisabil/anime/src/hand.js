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
// A closed hand that really looks like one: four folded fingers side by side, knuckles away from the arm, the thumb across them. Same size and place as the old round one.
// rot = 0: the arm comes from above (the knuckles point down); held rods lie across the fingers.
export function closedHand(g, x, y, d, skin, r = 34, rot = 0) {
  const s = r / 34; g.save(); g.translate(x, y); g.rotate(rot); g.scale(s * d, s); g.lineCap = g.lineJoin = 'round';
  const F = [[-27, 25], [-9, 32], [9, 31], [26, 23]];                                  // the four fingers: place, how far the knuckle reaches
  const back = () => { g.beginPath(); g.moveTo(-25, -30); g.quadraticCurveTo(0, -38, 25, -30); g.lineTo(34, 2); g.lineTo(-36, 2); g.closePath(); };
  g.strokeStyle = INK; g.lineWidth = 13; back(); g.stroke();
  for (const [a, l] of F) { g.lineWidth = 32; g.beginPath(); g.moveTo(a, -6); g.lineTo(a, l - 8); g.stroke(); }
  g.fillStyle = g.strokeStyle = skin; g.lineWidth = 1; back(); g.fill();
  for (const [a, l] of F) { g.lineWidth = 19; g.beginPath(); g.moveTo(a, -6); g.lineTo(a, l - 8); g.stroke(); }
  g.strokeStyle = 'rgba(26,8,56,.6)'; g.lineWidth = 4.5; for (const [a, b] of [[-18, 26], [0, 31], [18, 26]]) { g.beginPath(); g.moveTo(a, b); g.lineTo(a, 2); g.stroke(); }
  // the thumb lies over the first fingers
  const th = () => { g.beginPath(); g.moveTo(-34, -14); g.quadraticCurveTo(-30, 4, -6, 5); };
  g.strokeStyle = INK; g.lineWidth = 27; th(); g.stroke(); g.strokeStyle = skin; g.lineWidth = 16; th(); g.stroke(); g.restore();
}
// The hand at the end of a drawn arm: open when it is lifted, closed (relaxed) when it hangs or holds something. h = hand, S = shoulder, d = side (1 right, -1 left), r = size.
export function autoHand(g, h, S, d, skin, r = 34, t = 0) {
  const ex = (S[0] + h[0]) / 2 + d * 34, ey = (S[1] + h[1]) / 2 + 40, dx = h[0] - ex, dy = h[1] - ey;
  if ((h[1] < S[1] + 10 || h[2] === 'dn' || h[2] === 'up') && h[2] !== 'cl' && h[2] !== 'hold') openHand(g, h[0], h[1], r / 34 * .74, d, skin, t, d * Math.atan2(dx, -dy)); else closedHand(g, h[0], h[1], d, skin, r, Math.atan2(dy, dx) - Math.PI / 2);
}
