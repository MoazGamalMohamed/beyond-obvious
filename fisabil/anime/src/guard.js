// One place for the rules that hold in every film from case 21 on (called first in build(k)):
// people keep their hands low (o.up = 1 lets them rise), grown women have long hair, sleepers get small bubbles, puffs of dust are five clouds of different size.
export function guard(k) { if (k.guarded) return; k.guarded = 1;
  const man0 = k.man; if (man0) k.man = (g, x, y, s, t, o = {}) => man0(g, x, y, s, t, { ...o, long: o.long == 1 ? 2 : o.long, hands: o.hands ? o.hands.map((h, i) => !h || o.up || h[1] >= 130 ? h : [(i ? 1 : -1) * Math.max(118, Math.min(150, Math.abs(h[0]))), 176 + .12 * h[1], h[2]]) : [[-126, 194], [126, 194]] });
  k.zz = (g, x, y, t) => { for (let i = 0; i < 3; i++) { const q = (t * .4 + i / 3) % 1; k.circ(g, x + 40 * Math.sin(q * 5 + i), y + 90 - 170 * q, (12 + 16 * q) * Math.sin(q * Math.PI), '#dff6ee', 8); } };
  k.poof = (g, x, y, q, s = 1) => { if (q <= 0 || q >= 1) return; const r = Math.pow(Math.sin(Math.min(1, q * 1.02) * Math.PI), .55), e = .74 + .26 * q, P = [[-86, 24, 62], [70, -34, 72], [16, 66, 54], [-22, -58, 60], [112, 50, 42]]; for (const [a, b, R] of P) k.circ(g, x + a * s * e, y + b * s * e, R * s * r + 9 * Math.min(1, r * 4), k.INK); for (const [a, b, R] of P) k.circ(g, x + a * s * e, y + b * s * e, R * s * r, '#fff6dc'); };
}
// hands of the small 2D characters: h = hand, S = shoulder, d = side; a hand above the shoulder comes down in front of the body ([x, y, 'up'] stays)
export const dn = (h, S, d) => h[2] == 'up' || h[2] == 'hold' || h[1] >= S[1] + 12 ? h : [S[0] + d * Math.max(30, Math.min(130, d * (h[0] - S[0]))), S[1] + 56 + .15 * (h[1] - S[1]), h[2] || 'dn'];
// the same for the 3D people: hands above the chest come down in front of the body and open, unless the scene says up: 1
export function calmHands(HAND) { const lerp = (a, b, q) => a + (b - a) * q, RP = [-1, -.5, 0], LP = [1, -.5, 0];
  const low = (h, d) => { if (!h || h[1] <= 1.16) return h; const w = Math.min(1, (h[1] - 1.16) / .14); return [lerp(h[0], d * .38, w), Math.min(h[1], 1.17), lerp(h[2], .34, w), w > .5 ? HAND.open : h[3]]; };
  return o => o.up ? o : { ...o, r: low(o.r, -1), l: low(o.l, 1), rp: o.r && o.r[1] > 1.3 ? RP : o.rp, lp: o.l && o.l[1] > 1.3 ? LP : o.lp }; }
