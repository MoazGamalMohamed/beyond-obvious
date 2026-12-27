// Case 8 cast: Dmitri Mendeleev (hair he cuts once a year, a beard like a storm, forest coat, chain of a watch) and Paul-Émile Lecoq de Boisbaudran (combed back hair, curled moustache, cream coat with navy lapels, orange silk tie).
import * as THREE from 'three';
import { loadChar, T as toon, outline, makeLongHair } from './cast.js'; import { lock } from './cast3.js'; import { wear, coat } from './cast5.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z), PI = Math.PI; const rnd = k => () => (k = (k * 16807) % 2147483647) / 2147483647; const lerp = (a, b, t) => a + (b - a) * t;
const dbl = (c, o = {}) => { const m = toon(c, o); m.side = THREE.DoubleSide; return m; };
const HD = ['#4a3a30', '#8c745c', '#d8c09a'], HL = ['#6e5a48', '#b8a080', '#f4e4c4'], HK = ['#33261f', '#5e4a3a', '#9c8464'];
export async function makeMendeleev() {
  const b = await loadChar('Base_Male.vrm'); b.name = 'D';
  wear(b, { vest: [[0, '#3a1c0c'], [.12, '#6a3616'], [.22, '#9a5624'], [.34, '#d08a3c'], [1, '#ffe4b0']], legs: [[0, '#181410'], [.1, '#342c24'], [.22, '#5e5244'], [.4, '#8e806c'], [1, '#e4dac8']], shoes: [[0, '#140c08'], [.12, '#2e1e14'], [.3, '#5c4030'], [1, '#d8bca4']], eye: [[0, '#0a1c30'], [.2, '#1a4a78'], [.4, '#3a8ac0'], [.65, '#a0dcf4'], [1, '#ffffff']], brow: '#4a3a30' });
  const hd = b.raw('head'); hd.scale.setScalar(1.17); const H = new THREE.Group(); hd.add(H); const R = rnd(91);
  b.hair = makeLongHair(hd, { face: 1.12, len: .2, n: 17, wave: .03, y0: .196, r: [.112, .108, .118], c: [0, .104, .006], cols: HD });
  // the mane: locks that stand off on every side and fall to the shoulders
  for (let r = 0; r < 4; r++) for (let i = 0; i < 17; i++) { const a = lerp(-1.72, 1.72, (i + r * .37) / 17.2), sx = Math.sin(a), cz = Math.cos(a), y0 = .19 - .034 * r, o = .118 + .012 * r + .012 * R(), l = .15 + .06 * R(); H.add(lock([V(sx * .07, y0 + .018, .006 + cz * .07), V(sx * o, y0 - .01, .008 + cz * o), V(sx * (o + .022), y0 - l * .45, .012 + cz * (o + .02)), V(sx * (o + .004 + .03 * R()), y0 - l, .014 + cz * (o + .01 + .03 * R()))], .0165 + .003 * R(), [HD, HL, HK, HD][(i + r) % 4], .5)); }
  // a middle parting: two waves sweep from the crown past the temples
  for (const s of [-1, 1]) for (let i = 0; i < 6; i++) { const u = i / 5; H.add(lock([V(s * .006, .212 - .012 * u, -.05 + .05 * u), V(s * (.05 + .006 * u), .214 - .006 * u, -.09 + .05 * u), V(s * .108, .176, -.07 + .045 * u), V(s * .136, .115, -.044 + .04 * u), V(s * (.142 + .012 * R()), .04 - .03 * u, -.026 + .04 * u)], .0155, [HD, HL, HD, HK, HL, HD][i], .5)); }
  // brows like two small storms
  for (const s of [-1, 1]) for (let i = 0; i < 4; i++) { const u = i / 3; hd.add(lock([V(s * (.012 + .012 * u), .088 + .004 * u, -.1095 + .002 * u), V(s * (.03 + .012 * u), .1 + .002 * u, -.108), V(s * (.05 + .014 * u), .1 - .006 * u, -.1 + .004 * u), V(s * (.064 + .012 * u), .093 + .006 * R(), -.092 + .006 * u)], .0062, i % 2 ? HD : HK, .55)); }
  // the beard: three rows, long, forked, to the middle of the chest; it hangs on its own group so that it can swing
  const B = b.beard = new THREE.Group(); B.position.set(0, .02, -.05); hd.add(B); const jaw = a => V(Math.sin(a) * .08, -.02 + .036 * Math.pow(Math.abs(Math.sin(a)), 2.4), .046 - Math.cos(a) * .088);
  for (let r = 0; r < 4; r++) for (let i = 0; i < 17; i++) { const a = ((i + r * .4) / 16.8 - .5) * 2.7, q = jaw(a), k = Math.cos(a * .6), l = (.06 + .15 * k * k) * (1 - r * .15) * (.9 + .2 * R()); const up = r * .007; if (Math.abs(a) < .62) { q.y -= .022 * (1 - Math.abs(a) / .62); if (r > 2) continue; } const o = V(q.x, 0, q.z - .046).normalize(), fk = .02 * Math.sign(a || 1) * k; B.add(lock([V(q.x * .97, q.y + .014 + up, q.z), V(q.x + o.x * .014, q.y - l * .3 + up, q.z + o.z * .02), V(q.x * .86 + fk + .008 * R(), q.y - l * .68 + up, q.z + o.z * .03 + .004), V(q.x * .55 + fk * 1.5 + .012 * (R() - .5), q.y - l + up, q.z + o.z * .02 + .014)], .0155 - .0012 * r, [HD, HL, HD, HK][(i * 3 + r) % 4], .5)); }
  for (const s of [-1, 1]) for (let i = 0; i < 4; i++) B.add(lock([V(s * .002, .006 - i * .002, -.0605), V(s * .02, .008 - i * .003, -.06), V(s * (.044 + i * .002), -.012 - i * .007, -.05), V(s * (.052 + i * .003), -.042 - i * .012, -.045)], .0092 - i * .0008, [HL, HD, HD, HK][i], .65));
  const ch = coat(b, '#2c5a4c', '#17362e', { len: .58, open: .8, flare: .1, cuff: '#fff0d8' });
  const nk = b.raw('neck'); for (let i = 0; i < 2; i++) { const t = outline(new THREE.Mesh(new THREE.TorusGeometry(.057, .013, 10, 28), toon('#fff6e4')), .0018); t.rotation.x = PI / 2 + .12; t.position.set(0, i * .016, -.012); nk.add(t); }
  // watch chain
  const cc = new THREE.CatmullRomCurve3([V(-.05, -.07, -.146), V(-.02, -.1, -.156), V(.02, -.105, -.156), V(.055, -.075, -.146)]); const cm = new THREE.Mesh(new THREE.TubeGeometry(cc, 24, .0035, 6), toon('#ffcf5a')); ch.add(cm); for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { const u = outline(new THREE.Mesh(new THREE.SphereGeometry(.0085, 12, 10), toon('#e8b85a')), .0014); u.position.set(s * (.112 + .004 * i), -.06 - .046 * i, -.128 + .004 * i); ch.add(u); }
  return b;
}
export async function makeLecoq() {
  const b = await loadChar('Base_Male.vrm'); b.name = 'Q';
  wear(b, { vest: [[0, '#0a1a2c'], [.12, '#163452'], [.22, '#24547c'], [.34, '#3a7aa8'], [1, '#cfe8f4']], legs: [[0, '#0e1824'], [.1, '#1c2e42'], [.22, '#38506a'], [.4, '#647e98'], [1, '#d4dfe8']], shoes: [[0, '#1a0e08'], [.12, '#3a2214'], [.3, '#74482a'], [1, '#e8c8a8']], eye: [[0, '#1a1004'], [.2, '#553410'], [.4, '#9a6624'], [.65, '#e8b860'], [1, '#fff6dc']], brow: '#241812' });
  const hd = b.raw('head'); hd.scale.setScalar(1.13); const H = new THREE.Group(); hd.add(H); const R = rnd(29), dk = ['#1c120e', '#3c2820', '#7a5a44'], md = ['#2a1c16', '#50382c', '#94745a'];
  const cap = new THREE.Mesh(new THREE.SphereGeometry(1, 28, 20), toon('#30201a')); cap.scale.set(.102, .098, .11); cap.position.set(0, .108, .01); H.add(cap);
  // combed straight back, shining, a small wave above the forehead
  for (let r = 0; r < 2; r++) for (let i = 0; i < 15; i++) { const u = (i + r * .5) / 14.5 * 2 - 1, x = u * .094, h = Math.sqrt(1 - Math.min(.96, u * u * .94)); H.add(lock([V(x * .84, .13 + .056 * h, -.092 + .03 * u * u), V(x * .98, .148 + .072 * h + .006 * r, -.066 + .03 * u * u), V(x * 1.04, .13 + .088 * h + .004 * r, .0), V(x * 1.06, .1 + .07 * h, .072), V(x * .9, .05 + .012 * R(), .1 - .02 * u * u)], .0155, (i + r) % 4 == 1 ? md : dk, .5)); }
  for (let r = 0; r < 3; r++) for (let i = 0; i < 13; i++) { const a = lerp(-1.6, 1.6, (i + r * .33) / 12.6), sx = Math.sin(a), cz = Math.cos(a); H.add(lock([V(sx * .1, .14 - .024 * r, .01 + cz * .1), V(sx * .107, .1 - .024 * r, .012 + cz * .106), V(sx * .092, .054 - .016 * r, .01 + cz * .09)], .0145, (i + r) % 3 ? dk : md, .5)); }
  for (const s of [-1, 1]) { hd.add(lock([V(s * .017, .09, -.1085), V(s * .038, .1025, -.1035), V(s * .062, .091, -.0875)], .0054, dk, .5)); for (let i = 0; i < 4; i++) H.add(lock([V(s * .098, .11 - .012 * i, -.034 + .008 * i), V(s * .1025, .085 - .012 * i, -.038 + .009 * i), V(s * .095, .056 - .01 * i, -.04 + .01 * i)], .0092, i % 2 ? md : dk, .5));
    // moustache with curled ends
    hd.add(lock([V(s * .002, .02, -.1125), V(s * .02, .0145, -.111), V(s * .04, .015, -.1035), V(s * .057, .026, -.096), V(s * .062, .04, -.095), V(s * .054, .046, -.099)], .0062, dk, .6)); }
  for (let i = 0; i < 3; i++) hd.add(lock([V((i - 1) * .008, -.012, -.1), V((i - 1) * .006, -.03, -.103), V((i - 1) * .001, -.052 - .006 * (i == 1), -.099)], .0072, i == 1 ? md : dk, .5));
  const ch = coat(b, '#efdfc0', '#1c3f62', { len: .56, open: .74, flare: .09, cuff: '#1c3f62' });
  const nk = b.raw('neck'); for (let i = 0; i < 2; i++) { const t = outline(new THREE.Mesh(new THREE.TorusGeometry(.055, .0135, 10, 28), toon('#fffaf0')), .0018); t.rotation.x = PI / 2 + .12; t.position.set(0, i * .017, -.012); nk.add(t); }
  const J = new THREE.Group(); nk.add(J); const kn = outline(new THREE.Mesh(new THREE.SphereGeometry(.018, 16, 12), toon('#e8742a')), .002); kn.position.set(0, .002, -.088); J.add(kn); for (const s of [-1, 1]) { const g = new THREE.Shape(); g.moveTo(0, 0); g.quadraticCurveTo(s * .04, .034, s * .066, .024); g.quadraticCurveTo(s * .054, 0, s * .064, -.026); g.quadraticCurveTo(s * .036, -.03, 0, 0); const w = outline(new THREE.Mesh(new THREE.ExtrudeGeometry(g, { depth: .012, bevelEnabled: true, bevelSize: .003, bevelThickness: .003, bevelSegments: 2 }), dbl('#ff9440')), .002); w.position.set(0, .002, -.094); w.rotation.y = s * .25; J.add(w); }
  for (const s of [-1, 1]) for (let i = 0; i < 4; i++) { const u = outline(new THREE.Mesh(new THREE.SphereGeometry(.0085, 12, 10), toon('#ffd24a')), .0014); u.position.set(s * (.108 + .003 * i), .0 - .046 * i, -.138 + .005 * i); ch.add(u); }
  return b;
}
