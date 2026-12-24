// Case 26 cast: Oskar Pfungst, 30, the man who sees what nobody sees (short straight sandy hair combed over from a low parting, round spectacles,
// a sage green jacket over a cream waistcoat, a rust bow tie, a stop-watch on a cord round his neck).
import * as THREE from 'three';
import { loadChar, T as toon, outline, lerp } from './cast.js'; import { lock } from './cast3.js'; import { wear, coat, dbl } from './cast5.js'; import { glasses } from './cast2.js';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), PI = Math.PI; const rnd = k => () => (k = (k * 16807) % 2147483647) / 2147483647;
const M = (g, m, w = .003) => { const o = w ? outline(new THREE.Mesh(g, typeof m == 'string' ? toon(m) : m), w) : new THREE.Mesh(g, typeof m == 'string' ? toon(m) : m); o.castShadow = true; return o; };
export async function makeOskar() {
  const b = await loadChar('Base_Male.vrm'); b.name = 'P';
  wear(b, { vest: [[0, '#6a5a3a'], [.12, '#a8946a'], [.22, '#dcc898'], [.34, '#f4e6c0'], [1, '#fffaf0']], legs: [[0, '#1a1c1c'], [.1, '#2c3234'], [.22, '#4e585a'], [.4, '#7c8888'], [1, '#d8e0dc']], shoes: [[0, '#0c0806'], [.12, '#3a2014'], [.3, '#7a4a28'], [1, '#e8c89c']], eye: [[0, '#0a1418'], [.2, '#1c4a58'], [.4, '#3a8a9c'], [.65, '#a0dce4'], [1, '#ffffff']], brow: '#8a5a28' });
  b.shade(/SKIN/, '#dc9c7c');
  const hd = b.raw('head'); hd.scale.set(1.1, 1.14, 1.1); const H = b.hair = new THREE.Group(); hd.add(H); const R = rnd(2611), dk = ['#8a5a22', '#d09a48', '#ffe09a'], dk2 = ['#7a4c1a', '#bc8438', '#f0c878'];
  const cap = M(new THREE.SphereGeometry(1, 28, 20), '#b07c34', 0); cap.scale.set(.1, .093, .105); cap.position.set(0, .111, .012); H.add(cap);
  // combed over from a low parting on his left: long flat locks run across the head, the back is cut short
  const sc = (s, ph, k) => { const w = Math.sqrt(Math.max(.01, 1 - s * s)); return V(s * .1 * k, .11 + Math.sin(ph) * .096 * w * k, .011 - Math.cos(ph) * .107 * w * k); }, pt = .56;
  for (let r = 0; r < 7; r++) for (let i = 0; i < 12; i++) { const s = ((i + (r % 2) * .5) / 11.5 * 2 - 1) * .93, a = Math.abs(s), ph = .74 + r * .38 - .08 * a, e = (s > pt ? 1 : -1) * .1 * (1 - a * .8); if (ph > 2.95) continue; H.add(lock([sc(s, ph, 1), sc(s + e, ph + .16, 1.06), sc(s + e * 1.9, ph + .34, 1.06), sc(s + e * 2.6, ph + .56, 1.0)], .0195 + .002 * R(), (i * 5 + r) % 3 ? dk : dk2, .32)); }
  for (let i = 0; i < 9; i++) { const u = i / 8; H.add(lock([V(.062 - .012 * u, .172 + .02 * u, -.076 + .03 * u), V(.04 - .05 * u, .196 + .014 * u, -.1 + .036 * u), V(.012 - .085 * u, .186 + .012 * u, -.114 + .046 * u), V(-.026 - .075 * u, .152 + .004 * u, -.112 + .066 * u)], .0185, i % 3 == 1 ? dk2 : dk, .5)); } for (const [x, y] of [[.074, .158], [.086, .14]]) H.add(lock([V(.06, .184, -.07), V(x + .008, y + .024, -.076), V(x + .014, y, -.056)], .014, dk, .45));
  H.add(lock([V(.05, .194, -.05), V(.056, .228, -.066), V(.034, .24, -.078)], .0085, dk, .5)); // one hair that never lies down
  for (let i = 0; i < 9; i++) { const s = (i / 8 * 2 - 1) * .84, w = Math.sqrt(1 - s * s); H.add(lock([V(s * .1, .09, .014 + .098 * w), V(s * .103, .062, .018 + .1 * w), V(s * .097, .036, .016 + .098 * w)], .018, i % 3 ? dk : dk2, .4)); }
  for (const s of [-1, 1]) { hd.add(lock([V(s * .093, .098, -.03), V(s * .099, .08, -.034), V(s * .094, .062, -.038)], .0115, dk2, .45)); hd.add(lock([V(s * .014, .1015, -.1098), V(s * .037, .1105, -.105), V(s * .062, .101, -.0885)], .0058, dk2, .5)); }
  b.specs = glasses(hd, { col: '#7a4a1c', y: .0635, z: -.114, w: .0315, h: .0315, gap: .041, r: .0036, sq: 2 });
  const ch = coat(b, '#6f9a80', '#3f6452', { len: .34, open: .6, flare: .12, cuff: '#3f6452' });
  const nk = b.raw('neck'); { const c = M(new THREE.CylinderGeometry(.064, .06, .042, 36, 1, true, PI + .36, 2 * PI - .72), dbl('#fffaf0'), .0022); c.position.set(0, .012, -.006); nk.add(c); for (const s of [-1, 1]) { const w = M(new THREE.SphereGeometry(.022, 16, 12), '#c8562c', .002); w.scale.set(1.35, .85, .42); w.position.set(s * .027, -.016, -.079); w.rotation.z = -s * .12; nk.add(w); } const k = M(new THREE.SphereGeometry(.0105, 14, 10), '#9a3c1c', .0018); k.position.set(0, -.016, -.085); nk.add(k); }
  // the stop-watch on its cord
  { const c = new THREE.CatmullRomCurve3([V(-.062, .06, -.07), V(-.052, -.02, -.128), V(-.02, -.1, -.146), V(0, -.13, -.148), V(.02, -.1, -.146), V(.052, -.02, -.128), V(.062, .06, -.07)]); ch.add(M(new THREE.TubeGeometry(c, 40, .003, 6), '#7a2c14', .0012)); const w = b.watch = new THREE.Group(); const d = M(new THREE.CylinderGeometry(.027, .027, .011, 30), '#e8b03c', .0018); d.rotation.x = PI / 2; const f = new THREE.Mesh(new THREE.CircleGeometry(.0222, 30), new THREE.MeshBasicMaterial({ color: '#fff8e4', side: THREE.DoubleSide })); f.rotation.y = PI; f.position.z = -.0062; const h = new THREE.Mesh(new THREE.PlaneGeometry(.0028, .017), new THREE.MeshBasicMaterial({ color: '#2a1a16', side: THREE.DoubleSide })); h.position.set(.003, .006, -.0068); h.rotation.z = -.4; w.add(d, f, h); w.position.set(0, -.157, -.151); ch.add(w); }
  for (let i = 0; i < 2; i++) { const u = M(new THREE.SphereGeometry(.0095, 14, 10), '#3a2414', .0016); u.scale.z = .6; u.position.set(.105, -.06 - .065 * i, -.13); ch.add(u); }
  return b;
}
