// hand.js: hands that can really hold something. Local frame of a hand: wrist at the origin, fingers run along +y, the palm looks to +z, a held bar runs along x and lies in the crook of the fingers.
import * as L from './lib.js';
const { THREE, V, PI, lerp, mesh } = L;
// k = -1 left hand, +1 right hand (the thumb decides); r = size of the palm. set(c, o): c = 0 flat, .22 at rest, 1 closed fist; o = how far the thumb stands off (0 closed over the fingers .. 1 open)
export function hand(k, r, m, o = {}) {
  const g = new THREE.Group(), n = o.n ?? 4, F = [], fr = o.fr ?? .235, w = r * 1.62; mesh(new L.RoundedBoxGeometry(w, r * 1.55, r * .62, 5, r * .29), m, [0, r * .80, 0], { to: g }); mesh(new THREE.SphereGeometry(r * .46, 20, 14), m, [0, r * .10, 0], { to: g });
  const seg = (to, l, q) => { const b = new THREE.Group(); to.add(b); mesh(new THREE.CapsuleGeometry(q, l, 6, 14), m, [0, l / 2, 0], { to: b }); return b; };
  for (let i = 0; i < n; i++) { const u = n > 1 ? i / (n - 1) - .5 : 0, ln = 1 - .30 * Math.abs(u + .12 * k), q = r * fr * (1 - .10 * Math.abs(u)), a = seg(g, r * .62 * ln, q); a.position.set(u * w * .80, r * 1.50, r * .04); const b = seg(a, r * .46 * ln, q * .96), c = seg(b, r * .34 * ln, q * .92); b.position.y = r * .62 * ln; c.position.y = r * .46 * ln; F.push([a, b, c, u]); }
  const t0 = seg(g, r * .55, r * fr * 1.12), t1 = seg(t0, r * .48, r * fr * 1.05); t0.position.set(k * w * .40, r * .42, r * .10); t1.position.y = r * .55; g.r = r;
  g.set = (c = .22, th = null) => { const o = th ?? 1 - c; F.forEach(([a, b, d, u]) => { a.rotation.set(1.45 * c, 0, -u * .30 * (1 - c)); b.rotation.x = 1.75 * c; d.rotation.x = 1.05 * c; }); t0.rotation.set(lerp(1.15, .25, o), 0, -k * lerp(.10, .85, o)); t1.rotation.set(lerp(.55, .10, o), 0, k * lerp(.95, .15, o)); }; g.set(); return g;
}
const X = V(), Y = V(), Z = V(), T = V(), MT = new THREE.Matrix4();
// puts a hand so that the middle of its grip lies at p. fw = where the fingers point, pl = where the palm looks; ax = direction of the held bar (then the fingers close round it). dp = how deep the thing lies in the hand (in palms)
export function place(h, p, fw, pl, o = {}) {
  Y.set(...fw).normalize(); if (o.ax) { X.set(...o.ax).normalize(); Y.addScaledVector(X, -Y.dot(X)).normalize(); Z.crossVectors(X, Y); if (Z.dot(T.set(...pl)) < 0) { X.negate(); Z.negate(); } } else { Z.set(...pl); Z.addScaledVector(Y, -Z.dot(Y)).normalize(); X.crossVectors(Y, Z); }
  MT.makeBasis(X, Y, Z); h.quaternion.setFromRotationMatrix(MT); const s = h.scale.x * h.r; h.position.set(...p); if (o.grip !== 0) h.position.addScaledVector(Y, -(o.gy ?? 1.62) * s).addScaledVector(Z, -(o.dp ?? .62) * s); return h.position;
}
// a hold: { p: middle of the thing, R: its radius, ax: its axis, fw, pl, c, th }. The palm touches the surface and the fingers close as far as the thing allows.
export function hold(h, q, r = h.r * h.scale.x) { const u = (q.R ?? .02) / r; h.set(q.c ?? Math.max(.22, Math.min(.93, 1.0 - .36 * u)), q.th ?? Math.min(1, .10 + .40 * u)); return place(h, q.p, q.fw ?? [0, -1, 0], q.pl ?? [0, 0, -1], { ax: q.ax ?? [1, 0, 0], dp: .31 + u, gy: q.gy ?? Math.max(1.15, 1.62 - .30 * u) }); }
