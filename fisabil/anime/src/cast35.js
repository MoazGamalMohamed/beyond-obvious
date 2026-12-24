// Case 35 cast: Léon Foucault, 31, who builds his instruments himself (straight straw-coloured hair parted on one side, one lock that always falls out, a short blue work coat with rolled cuffs, a mustard waistcoat, a loose dark red neck bow,
// a little brass ball on a thread hanging from his pocket).
import * as THREE from 'three';
import { loadChar, T as toon, outline, lerp } from './cast.js'; import { lock } from './cast3.js'; import { wear, coat, dbl } from './cast5.js';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), PI = Math.PI; const rnd = k => () => (k = (k * 16807) % 2147483647) / 2147483647;
const M = (g, m, w = .003) => { const o = w ? outline(new THREE.Mesh(g, typeof m == 'string' ? toon(m) : m), w) : new THREE.Mesh(g, typeof m == 'string' ? toon(m) : m); o.castShadow = true; return o; };
const brows = (hd, c, r = .006, h = 0) => { for (const s of [-1, 1]) hd.add(lock([V(s * .016, .0895 + h, -.1088), V(s * .038, .0985 + h, -.1038), V(s * .062, .0905 + h, -.0878)], r, c, .5)); };
const at = (s, ph, k) => { const w = Math.sqrt(Math.max(.01, 1 - s * s)); return V(s * .1 * k, .11 + Math.sin(ph) * .1 * w * k, .011 - Math.cos(ph) * .108 * w * k); };
export async function makeFoucault() {
  const b = await loadChar('Base_Male.vrm'); b.name = 'F';
  wear(b, { vest: [[0, '#6a4a14'], [.12, '#a8782a'], [.22, '#d8a540'], [.34, '#f0c868'], [1, '#fff0c4']], legs: [[0, '#14181c'], [.1, '#2c363e'], [.22, '#4a5862'], [.4, '#72828c'], [1, '#c4d0d4']], shoes: [[0, '#0c0806'], [.12, '#2a1a10'], [.3, '#5a3820'], [1, '#e8c89c']], eye: [[0, '#10160c'], [.2, '#2e4a26'], [.4, '#5c8a4a'], [.65, '#b4d8a0'], [1, '#ffffff']], brow: '#a07a44' });
  b.tex(/SKIN/, (u, v, r, g, bl) => (() => [r * .995, g * .96, bl * .92])); b.shade(/SKIN/, '#dc9c82');
  const hd = b.raw('head'); hd.scale.setScalar(1.11); const H = b.hair = new THREE.Group(); hd.add(H); const R = rnd(1851), c1 = ['#8a6a34', '#ccA458'.toLowerCase(), '#f0d290'], c2 = ['#7a5a2a', '#b88e46', '#e0bc74'];
  const cap = M(new THREE.SphereGeometry(1, 28, 20), '#b48c48', 0); cap.scale.set(.099, .095, .105); cap.position.set(0, .109, .013); H.add(cap);
  // the side parting is on his left: a long smooth sweep over the forehead to his right, a short one on the other side
  const pt = .42; for (let r = 0; r < 3; r++) for (let i = 0; i < 13; i++) { const s = pt + (i < 10 ? -(i + .2) / 9.6 * 1.34 : (i - 9.6) / 3.2 * .5), d = i < 10 ? -1 : 1, a = Math.abs(s), p0 = .46 + .2 * a * a + r * .95 + .16 * (i % 2) * (r ? 1 : .3), P = []; for (let k = 0; k <= 8; k++) { const q = k / 8, up = 1.045 - .012 * r + (r ? .012 : .07) * Math.sin(Math.min(1, q * 1.7) * PI); P.push(at(Math.max(-.97, Math.min(.97, s + d * .2 * q)), Math.min(p0 + q * 1.55, 3.6), up)); } H.add(lock(P, .0215 + .002 * R(), (i * 5 + r) % 3 ? c1 : c2, .4)); }
  // the lock that always falls out
  for (let i = 0; i < 2; i++) H.add(lock([V(.03 - .014 * i, .206, -.082), V(.004 - .016 * i, .214, -.118), V(-.03 - .012 * i, .186, -.128), V(-.05 - .008 * i, .152 + .01 * i, -.118)], .0125 - .002 * i, i ? c2 : c1, .5));
  // smooth sides that cover the top of the ears, straight at the neck
  for (let r = 0; r < 4; r++) for (let i = 0; i < 14; i++) { const a = lerp(-1.62, 1.62, (i + r * .35) / 13.6), sx = Math.sin(a), cz = Math.cos(a); H.add(lock([V(sx * .098, .158 - .026 * r, .013 + cz * .098), V(sx * .107, .124 - .026 * r, .014 + cz * .106), V(sx * .104, .082 - .02 * r, .013 + cz * .103), V(sx * .098, .056 - .019 * r, .013 + cz * .099)], .0148, (i + r) % 3 ? c1 : c2, .45)); }
  brows(hd, c2, .0064, .001);
  const ch = coat(b, '#3f6a92', '#24425e', { len: .5, open: .62, flare: .14, cuff: '#f4ead2' });
  const nk = b.raw('neck'); { const c = M(new THREE.CylinderGeometry(.066, .06, .036, 36, 1, true, PI + .42, 2 * PI - .84), dbl('#fffaf0'), .0022); c.position.set(0, .012, -.006); nk.add(c); const t = M(new THREE.TorusGeometry(.058, .0085, 10, 30), '#9c3a2a', .0018); t.rotation.x = PI / 2 + .12; t.position.set(0, -.006, -.01); nk.add(t); for (const s of [-1, 1]) { const w = M(new THREE.SphereGeometry(.024, 16, 12), '#b2442f', .002); w.scale.set(1.3, .8, .4); w.position.set(s * .028, -.018, -.08); w.rotation.z = -s * .28; nk.add(w); const e = new THREE.Shape(); e.moveTo(-.009, 0); e.lineTo(.009, 0); e.lineTo(.013, -.062); e.lineTo(-.011, -.056); e.closePath(); const q = M(new THREE.ExtrudeGeometry(e, { depth: .004, bevelEnabled: false }), dbl('#b2442f'), .0016); q.position.set(s * .01, -.026, -.084); q.rotation.set(-.34, 0, s * .26); nk.add(q); } }
  for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { const u = M(new THREE.SphereGeometry(.0098, 14, 10), '#e8d8b0', .0016); u.scale.z = .6; u.position.set(s * (.112 + .003 * i), -.02 - .06 * i, -.13 + .004 * i); ch.add(u); }
  // a brass ball on a thread, from the pocket; b.ball swings with the scenes
  { const g = b.ball = new THREE.Group(); const l = M(new THREE.CylinderGeometry(.0016, .0016, .06, 6), '#fff4d8', 0); l.position.y = -.03; g.add(l); const q = M(new THREE.SphereGeometry(.0135, 18, 14), '#e8b03c', .0016); q.position.y = -.066; g.add(q); g.position.set(-.082, -.1, -.142); ch.add(g); }
  const ex = b.expr.bind(b); b.expr = o => ex({ ...o, happy: (o.happy || 0) * .65 }); return b;
}
