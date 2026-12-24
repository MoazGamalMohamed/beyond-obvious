// Case 24 cast: al-Hasan ibn al-Haytham, about 48 (dense dark curls with silver at the temples under an ochre headband that is knotted at the side, a short full beard with two silver strokes,
// a deep teal coat with ochre edges over a cream shirt, a broad ochre sash that carries a wooden sighting tube and a reel of red thread: the two tools he follows the light with).
import * as THREE from 'three';
import { loadChar, T as toon, outline, lerp } from './cast.js'; import { lock } from './cast3.js'; import { wear, coat, dbl } from './cast5.js';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), PI = Math.PI; const rnd = k => () => (k = (k * 16807) % 2147483647) / 2147483647;
const M = (g, m, w = .003) => { const o = w ? outline(new THREE.Mesh(g, typeof m == 'string' ? toon(m) : m), w) : new THREE.Mesh(g, typeof m == 'string' ? toon(m) : m); o.castShadow = true; return o; };
// the reel of red thread and the sighting tube, also used as loose props
export const reel = (s = 1) => { const G = new THREE.Group(); G.add(M(new THREE.CylinderGeometry(.02, .02, .036, 24), '#d8482c', .0018)); for (const y of [-.021, .021]) { const e = M(new THREE.CylinderGeometry(.027, .027, .007, 24), '#c88a48', .0018); e.position.y = y; G.add(e); } for (let i = 0; i < 5; i++) { const t = new THREE.Mesh(new THREE.TorusGeometry(.0205, .0012, 6, 24), toon('#8a2416')); t.rotation.x = PI / 2; t.position.y = -.014 + i * .007; G.add(t); } G.scale.setScalar(s); return G; };
export const tube = (L = .2, r = .016) => { const G = new THREE.Group(); G.add(M(new THREE.CylinderGeometry(r, r, L, 22, 1, true), dbl('#9a5e30'), .0022)); for (const y of [-.46, 0, .46]) { const e = M(new THREE.CylinderGeometry(r * 1.16, r * 1.16, L * .07, 22, 1, true), dbl('#e8b03c'), .0016); e.position.y = y * L; G.add(e); } return G; };
export async function makeHaytham() {
  const b = await loadChar('Base_Male.vrm'); b.name = 'H';
  wear(b, { vest: [[0, '#8a6a42'], [.12, '#c8a878'], [.22, '#ecd8ac'], [.34, '#faf0d4'], [1, '#ffffff']], legs: [[0, '#141a1c'], [.1, '#2c3a3c'], [.22, '#4e6062'], [.4, '#7e9290'], [1, '#d4e0da']], shoes: [[0, '#160a06'], [.12, '#46240f'], [.3, '#8a4c22'], [1, '#ecc090']], eye: [[0, '#0c0806'], [.2, '#2c1a0c'], [.4, '#5e3c18'], [.65, '#b88a48'], [1, '#fff4d4']], brow: '#1a1210' });
  b.tex(/SKIN/, (u, v, r, g, bl) => (() => [r * .95, g * .85, bl * .75])); b.shade(/SKIN/, '#c8846a');
  const hd = b.raw('head'); hd.scale.setScalar(1.14); const H = b.hair = new THREE.Group(); hd.add(H); const R = rnd(641), dk = ['#1a1210', '#3a2820', '#7c5a46'], dk2 = ['#120c0a', '#2a1c16', '#5e4234'], sv = ['#6a605a', '#b4aaa0', '#f4ece2'];
  const cap = M(new THREE.SphereGeometry(1, 28, 20), '#1c1310', 0); cap.scale.set(.1, .096, .107); cap.position.set(0, .111, .012); H.add(cap);
  // dense short curls: every curl is a small hook that leaves the scalp and rolls back on itself
  const sc = (s, ph, k) => { const w = Math.sqrt(Math.max(.01, 1 - s * s)); return V(s * .1 * k, .111 + Math.sin(ph) * .1 * w * k, .011 - Math.cos(ph) * .108 * w * k); };
  for (let r = 0; r < 10; r++) for (let i = 0; i < 11; i++) { const s = ((i + (r % 2) * .5) / 10.5 * 2 - 1) * .96, a = Math.abs(s), ph = .5 + r * .315 + .1 * (R() - .5); if (ph > 3.5) continue; const d = R() < .5 ? 1 : -1, q = .05 + .03 * R(), col = a > .8 && r > 1 && r < 4 ? sv : (i * 3 + r) % 4 ? dk : dk2;
    H.add(lock([sc(s, ph, .98), sc(s + d * q * .5, ph - .1, 1.2), sc(s + d * q * 1.5, ph + .06, 1.3), sc(s + d * q * 1.9, ph + .24, 1.2), sc(s + d * q, ph + .3, 1.08)], .0205 + .003 * R(), col, .75)); }
  // curls over the ears and down to the nape
  for (const e of [-1, 1]) for (let i = 0; i < 7; i++) { const z = -.036 + i * .021, y = .088 - .006 * i; H.add(lock([V(e * .094, y + .02, z), V(e * .118, y + .012, z - .008), V(e * .122, y - .012, z + .004), V(e * .106, y - .024, z + .01), V(e * .098, y - .012, z + .004)], .0165, i == 1 ? sv : i % 2 ? dk : dk2, .75)); }
  for (let i = 0; i < 9; i++) { const s = (i / 8 * 2 - 1) * .8, w = Math.sqrt(1 - s * s); for (const y of [.05, .015]) H.add(lock([V(s * .1, y + .02, .016 + .098 * w), V(s * .112, y + .01, .022 + .116 * w), V(s * .11, y - .014, .02 + .118 * w), V(s * .1, y - .02, .016 + .1 * w)], .0175, i % 3 ? dk : dk2, .7)); }
  // the headband, knotted over his left ear, with two short ends
  { const g = new THREE.TorusGeometry(.1085, .0098, 12, 60); const m = M(g, '#e8a03a', .0022); m.scale.set(1.02, 1.08, 2.1); m.rotation.x = PI / 2 - .2; m.position.set(0, .134, .008); H.add(m); const e = b.knot = new THREE.Group(); e.add(M(new THREE.SphereGeometry(.016, 16, 12), '#d88a28', .002)); for (const [r, l] of [[.35, .075], [-.25, .06]]) { const f = M(new THREE.CylinderGeometry(.006, .013, l, 10), '#e8a03a', .0018); f.scale.z = .4; f.geometry.translate(0, -l / 2, 0); f.rotation.z = r; e.add(f); } e.position.set(.113, .118, .03); H.add(e); }
  for (const s of [-1, 1]) {
    hd.add(lock([V(s * .016, .0905, -.1088), V(s * .039, .103, -.1038), V(s * .064, .092, -.0875)], .0066, dk2, .5));
    // moustache
    for (let i = 0; i < 2; i++) hd.add(lock([V(s * .001, .0205 - .003 * i, -.1125), V(s * .018, .018 - .004 * i, -.1108), V(s * .036, .007 - .005 * i, -.102), V(s * (.047 + .002 * i), -.008 - .004 * i, -.092)], .0068 - .001 * i, i ? dk2 : dk, .5)); }
  // the beard: three rows of short tufts along the jaw, two silver strokes beside the chin
  for (let r = 0; r < 3; r++) for (let i = 0; i < 15; i++) { const u = (i + r * .33) / 14.4 * 2 - 1, a = Math.abs(u), x = Math.sin(u * 1.32) * .083, z = -.104 + .082 * Math.pow(a, 1.9), y = -.014 + .062 * Math.pow(a, 2.2) - r * .0075; const col = a > .2 && a < .36 && r < 2 ? sv : (i + r) % 3 ? dk : dk2, o = 1 + .05 * r, dn = .03 * (1 - .5 * a);
    hd.add(lock([V(x * .97, y + .008, z), V(x * 1.05 * o, y - .003, z - .009), V(x * 1.04 * o, y - dn * .7, z - .004), V(x * .92, y - dn, z + .008)], .0108, col, .7)); }
  const ch = coat(b, '#1f6a72', '#e8a03a', { len: .66, open: .6, flare: .16, cuff: '#e8a03a' });
  // an ochre edge runs along the hem of the skirt
  { const sk = b.skirt, P = []; for (let i = 0; i <= 40; i++) { const a = lerp(.62, 2 * PI - .62, i / 40), r = .158 + .16 + .006; P.push(V(Math.sin(a) * r, .1 - .655, -Math.cos(a) * r * .9)); } const m = M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P), 90, .0095, 8), '#e8a03a', .002); sk.add(m); }
  const hp = b.raw('hips'); { const bl = M(new THREE.TorusGeometry(.142, .026, 12, 44), '#d8862c', .0024); bl.scale.set(1.05, .92, 1.5); bl.rotation.x = PI / 2; bl.position.y = .08; hp.add(bl); for (const y of [.062, .096]) { const l = new THREE.Mesh(new THREE.TorusGeometry(.166, .0024, 6, 44), toon('#a85c18')); l.scale.set(1.03, .93, 1); l.rotation.x = PI / 2; l.position.y = y; hp.add(l); }
    const T = b.tube = tube(.19, .0155); T.position.set(-.13, .03, -.12); T.rotation.set(.1, 0, .35); hp.add(T); const L = b.reel = reel(1); L.position.set(.12, .03, -.138); L.rotation.set(0, 0, 1.25); hp.add(L); }
  const ex = b.expr.bind(b); b.expr = o => ex({ ...o, happy: (o.happy || 0) * .6 }); return b;
}
