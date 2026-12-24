// Case 25 cast: Richard Carrington, 33, a rich young man who built his own observatory (chestnut hair with a deep side parting and one wave over the forehead, short side whiskers, clean chin,
// a long brown frock coat with a dark velvet collar, a mustard waistcoat, a high white collar with a teal cravat, a watch on a chain because he writes down every second, a pencil behind his ear).
import * as THREE from 'three';
import { loadChar, T as toon, outline, lerp } from './cast.js'; import { lock } from './cast3.js'; import { wear, coat, dbl } from './cast5.js';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), PI = Math.PI; const rnd = k => () => (k = (k * 16807) % 2147483647) / 2147483647;
const M = (g, m, w = .003) => { const o = w ? outline(new THREE.Mesh(g, typeof m == 'string' ? toon(m) : m), w) : new THREE.Mesh(g, typeof m == 'string' ? toon(m) : m); o.castShadow = true; return o; };
export async function makeCarrington() {
  const b = await loadChar('Base_Male.vrm'); b.name = 'C';
  wear(b, { vest: [[0, '#6a4208'], [.12, '#a06a14'], [.22, '#d89a2c'], [.34, '#f0bc54'], [1, '#fff0c4']], legs: [[0, '#1c1a1a'], [.1, '#33302e'], [.22, '#5c5650'], [.4, '#8c8478'], [1, '#e0d8c8']], shoes: [[0, '#0c0806'], [.12, '#2a1a10'], [.3, '#5a3820'], [1, '#e8c89c']], eye: [[0, '#0c1410'], [.2, '#24483c'], [.4, '#4a8a70'], [.65, '#a8d8c0'], [1, '#ffffff']], brow: '#4a2c18' });
  b.tex(/SKIN/, (u, v, r, g, bl) => (() => [r * .97, g * .92, bl * .86])); b.shade(/SKIN/, '#cc8e74');
  const hd = b.raw('head'); hd.scale.set(1.1, 1.15, 1.11); const H = b.hair = new THREE.Group(); hd.add(H); const R = rnd(925), dk = ['#5a3018', '#9a5a2c', '#e0a060'], dk2 = ['#4a2612', '#844a22', '#c88848'];
  const cap = M(new THREE.SphereGeometry(1, 28, 20), '#7a4420', 0); cap.scale.set(.1, .096, .107); cap.position.set(0, .111, .012); H.add(cap);
  // a parting on his right side: all locks sweep away from it and end in a soft curl behind the ears
  const sc = (s, ph, k) => { const w = Math.sqrt(Math.max(.01, 1 - s * s)); return V(s * .1 * k, .11 + Math.sin(ph) * .1 * w * k, .011 - Math.cos(ph) * .108 * w * k); }, pt = -.42;
  for (let r = 0; r < 7; r++) for (let i = 0; i < 12; i++) { const s = ((i + (r % 2) * .5) / 11.5 * 2 - 1) * .93, a = Math.abs(s), ph = .66 + r * .4 - .1 * a, e = (s > pt ? 1 : -1) * .07 * (1 - a); if (ph > 3.0) continue; H.add(lock([sc(s, ph, 1), sc(s + e, ph + .2, 1.1), sc(s + e * 2, ph + .46, 1.11), sc(s + e * 2.6, ph + .78, 1.05), sc(s + e * 2.6, ph + .92, 1.1)], .021 + .002 * R(), (i * 5 + r) % 3 ? dk : dk2, .45)); }
  // the wave over the forehead: three locks that rise at the parting and roll down to the other temple
  for (let i = 0; i < 4; i++) H.add(lock([V(-.044, .186 - .004 * i, -.07), V(-.012 + .008 * i, .222 - .012 * i, -.104), V(.05 + .01 * i, .204 - .016 * i, -.124), V(.092, .166 - .014 * i, -.088), V(.108, .138 - .012 * i, -.05)], .019 - .0015 * i, i % 2 ? dk2 : dk, .55)); H.add(lock([V(-.05, .186, -.066), V(-.078, .184, -.082), V(-.1, .15, -.066), V(-.106, .118, -.036)], .018, dk, .55));
  // ends that turn up over the collar, short side whiskers in front of the ears
  for (let i = 0; i < 9; i++) { const s = (i / 8 * 2 - 1) * .86, w = Math.sqrt(1 - s * s); H.add(lock([V(s * .102, .085, .014 + .1 * w), V(s * .107, .05, .018 + .108 * w), V(s * .104, .024, .02 + .11 * w), V(s * .106, .01, .024 + .118 * w)], .0205, i % 3 ? dk : dk2, .55)); }
  for (const s of [-1, 1]) { for (let i = 0; i < 5; i++) hd.add(lock([V(s * .092, .1 - .015 * i, -.03 - .005 * i), V(s * .102, .084 - .015 * i, -.038 - .006 * i), V(s * .097, .062 - .015 * i, -.048 - .007 * i), V(s * .085, .046 - .014 * i, -.056 - .006 * i)], .0145 - .0008 * i, i % 2 ? dk : dk2, .5)); hd.add(lock([V(s * .016, .0915, -.1088), V(s * .038, .1025, -.1038), V(s * .063, .091, -.0875)], .0063, dk2, .5)); }
  // the pencil behind his left ear
  { const p = b.pencil = new THREE.Group(); p.add(M(new THREE.CylinderGeometry(.0058, .0058, .13, 6), '#e8b03c', .0016)); const t = M(new THREE.ConeGeometry(.0058, .02, 6), '#f4d8a4', .0014); t.position.y = -.075; p.add(t); const r = M(new THREE.CylinderGeometry(.006, .006, .014, 10), '#2f7f84', .0014); r.position.y = .072; p.add(r); p.position.set(.112, .118, -.018); p.rotation.set(1.25, 0, .22); hd.add(p); }
  const ch = coat(b, '#7c4a30', '#3a2018', { len: .7, open: .62, flare: .15, cuff: '#3a2018' });
  // the high collar points and the cravat, tied in a flat bow
  const nk = b.raw('neck'); { const g = new THREE.CylinderGeometry(.066, .058, .05, 36, 1, true, PI + .42, 2 * PI - .84); const c = M(g, dbl('#fff8e8'), .0022); c.position.set(0, .018, -.006); nk.add(c); const t = M(new THREE.TorusGeometry(.0575, .0125, 10, 30), '#2f7f84', .002); t.rotation.x = PI / 2 + .1; t.position.set(0, -.008, -.01); nk.add(t); for (const s of [-1, 1]) { const w = M(new THREE.SphereGeometry(.024, 16, 12), '#3a9490', .002); w.scale.set(1.3, .72, .42); w.position.set(s * .029, -.014, -.077); w.rotation.z = s * .16; nk.add(w); } const k = M(new THREE.SphereGeometry(.0115, 14, 10), '#1f6a72', .0018); k.position.set(0, -.014, -.083); nk.add(k); }
  // coat buttons, the watch chain across the waistcoat
  for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { const u = M(new THREE.SphereGeometry(.0105, 14, 10), '#e8b03c', .0016); u.scale.z = .6; u.position.set(s * (.112 + .003 * i), -.02 - .06 * i, -.13 + .004 * i); ch.add(u); }
  { const c = new THREE.CatmullRomCurve3([V(-.07, -.1, -.128), V(-.03, -.135, -.142), V(.03, -.14, -.142), V(.078, -.112, -.126)]); ch.add(M(new THREE.TubeGeometry(c, 30, .0036, 6), '#ffd87a', .0012)); }
  return b;
}
// his pocket watch, open: it is held in one hand
export const watch25 = () => { const G = new THREE.Group(); const c = M(new THREE.CylinderGeometry(.036, .036, .012, 32), '#e8b03c', .002); c.rotation.x = PI / 2; G.add(c); const f = new THREE.Mesh(new THREE.CircleGeometry(.03, 32), new THREE.MeshBasicMaterial({ color: '#fff8e4' })); f.position.z = .0066; G.add(f); for (const [a, l] of [[.55, .016], [-1.9, .023]]) { const h = new THREE.Mesh(new THREE.PlaneGeometry(.0032, l), new THREE.MeshBasicMaterial({ color: '#2a1a16' })); h.geometry.translate(0, l / 2, 0); h.rotation.z = a; h.position.z = .0075; G.add(h); } const r = M(new THREE.TorusGeometry(.01, .003, 8, 18), '#e8b03c', .0014); r.position.y = .045; G.add(r); return G; };
