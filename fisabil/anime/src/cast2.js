// Case 2 cast: Arno Penzias (lively, thick glasses, brick vest) and Robert Wilson (tall, calm, teal vest, headphones round his neck).
import * as THREE from 'three';
import { loadChar, RAMP as ramp, T as toon, outline, C, toonGrad } from './cast.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const shirt = ramp([[0, '#5a4a88'], [.35, '#a8a0d8'], [.6, '#e4ecfa'], [.85, '#fffdf2'], [1, '#ffffff']]);
export function glasses(head, { col = '#1c1230', y = .062, z = -.112, w = .036, h = .027, gap = .041, r = .0052, lens = '#d8f6ff', sq = 3.2 } = {}) {
  const G = new THREE.Group(); head.add(G); const m = toon(col); const oval = (a, b) => new THREE.CatmullRomCurve3([...Array(28)].map((_, i) => { const t = i / 28 * 6.2832, c = Math.cos(t), s = Math.sin(t); return V(Math.sign(c) * Math.pow(Math.abs(c), 2 / sq) * a, Math.sign(s) * Math.pow(Math.abs(s), 2 / sq) * b, 0); }), true);
  for (const s of [-1, 1]) { const e = new THREE.Group(); e.add(new THREE.Mesh(new THREE.TubeGeometry(oval(w, h), 60, r, 8, true), m)); const g = new THREE.Mesh(new THREE.ShapeGeometry(new THREE.Shape(oval(w, h).getPoints(40).map(p => new THREE.Vector2(p.x, p.y)))), new THREE.MeshBasicMaterial({ color: lens, transparent: true, opacity: .16, depthWrite: false, side: THREE.DoubleSide })); e.add(g); const gl = new THREE.Mesh(new THREE.PlaneGeometry(.008, .034), new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: .55, depthWrite: false, side: THREE.DoubleSide })); gl.rotation.z = -.6; gl.position.set(-.012 * 1, .006, -.002); e.add(gl); e.position.set(s * gap, y, z + .004); e.rotation.y = -s * .2; G.add(e);
    const arm = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(s * (gap + w * .96), y + .006, z + .012), V(s * .088, y + .008, z + .06), V(s * .09, y + .002, z + .11), V(s * .088, y - .018, z + .13)]), 24, r * .8, 6), m); G.add(arm); }
  const br = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(-(gap - w) - .003, y + .008, z + .002), V(0, y + .013, z - .003), V(gap - w + .003, y + .008, z + .002)]), 12, r, 6), m); G.add(br); return G;
}
// a combed-over wave of short hair on top of the head (front of the head = -z)
function quiff(head) { const G = new THREE.Group(); head.add(G); const R = (k => () => (k = (k * 16807) % 2147483647) / 2147483647)(31); const m = new THREE.MeshToonMaterial({ vertexColors: true, gradientMap: toonGrad }), a = C('#2c1722'), b = C('#7a4526'), c = C('#d89a5a');
  const lock = (P, w) => { const cv = new THREE.CatmullRomCurve3(P), N = 14, S = 7, p = [], I = [], col = []; for (let i = 0; i <= N; i++) { const t = i / N, q = cv.getPoint(t), tg = cv.getTangent(t), out = V(q.x, (q.y - .1) * 1.2, q.z).normalize(), sd = new THREE.Vector3().crossVectors(tg, out).normalize(); out.crossVectors(sd, tg).normalize(); const f = Math.pow(Math.sin(Math.PI * Math.min(1, t * .86 + .14)), .6), cc = a.clone().lerp(b, t).lerp(c, Math.exp(-Math.pow((t - .42) / .1, 2)) * .75); for (let j = 0; j < S; j++) { const an = j / S * 6.2832; p.push(q.x + (sd.x * Math.cos(an) * w + out.x * Math.sin(an) * w * .5) * f, q.y + (sd.y * Math.cos(an) * w + out.y * Math.sin(an) * w * .5) * f, q.z + (sd.z * Math.cos(an) * w + out.z * Math.sin(an) * w * .5) * f); col.push(cc.r, cc.g, cc.b); } if (i) for (let j = 0; j < S; j++) { const u = (i - 1) * S + j, v = (i - 1) * S + (j + 1) % S; I.push(u, u + S, v, v, u + S, v + S); } } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setIndex(I); g.computeVertexNormals(); const o = outline(new THREE.Mesh(g, m), .0012, '#1c0c16'); o.frustumCulled = false; G.add(o); };
  for (let i = 0; i < 17; i++) { const q = i / 16, x = -.066 + .125 * q, h = .026 + .012 * Math.sin(q * 3.1) + .008 * R(); lock([V(x - .008, .155 + .02 * Math.sin(q * 3.1), -.078), V(x + .004, .188 + h * .5 * Math.sin(.4 + q * 2.4), -.082 - .01 * R()), V(x + .024, .2 + h * .55, -.045), V(x + .042, .2 + h * .35, .0), V(x * .8 + .045, .178, .045 + .02 * R())], .0165 + .004 * R()); } return G; }
export async function makeArno() {
  const b = await loadChar('Base_Male.vrm'); b.name = 'A';
  const wool = ramp([[0, '#4a1020'], [.12, '#8f2c22'], [.22, '#cf4e26'], [.34, '#ff8438'], [1, '#ffd9a0']]);
  // same torso picture as Newton's: vest = dark pixels, shirt = light ones, tie is its own mesh
  b.tex(/Tops/, (u, v, r, g, bl, l) => l < .42 ? wool : shirt); b.shade(/Tops/, '#b08ad8');
  b.tex(/Tie/, () => ramp([[0, '#0a1c4a'], [.4, '#1c4690'], [.7, '#3a7ad8'], [1, '#a8d4ff']])); b.shade(/Tie/, '#7a80d8');
  b.tex(/Bottoms/, () => ramp([[0, '#1a1238'], [.1, '#2c2456'], [.22, '#4a4284'], [.4, '#7a74bc'], [1, '#d0ccf0']])); b.shade(/Bottoms/, '#8a80c8');
  b.tex(/Shoes/, () => ramp([[0, '#2a100c'], [.12, '#5a2a18'], [.3, '#b0683a'], [1, '#ffd8a0']]));
  const hair = ramp([[0, '#140a18'], [.15, '#2c1722'], [.35, '#53301f'], [.6, '#9a6234'], [1, '#e0aa6a']]); b.tex(/Hair/i, () => hair); b.mat(/Hair/i, m => m.color && m.color.set('#ffffff')); b.shade(/HAIR/i, '#7a4a6a');
  const eye = ramp([[0, '#1c0c06'], [.2, '#5a2c0e'], [.4, '#a8621e'], [.65, '#f0b45a'], [1, '#fff4d0']]); b.tex(/EyeIris/, () => eye);
  b.mat(/FaceBrow|Eyeline|Eyelash/, m => m.color && m.color.set('#2c1420')); b.shade(/SKIN/, '#e8a090');
  b.raw('head').scale.setScalar(1.16); b.vrm.scene.scale.setScalar(.98); b.specs = glasses(b.raw('head'), {}); b.quiff = quiff(b.raw('head')); return b;
}
export async function makeRobert() {
  const b = await loadChar('Sakurada_Fumiriya.vrm'); b.name = 'R';
  const wool = ramp([[0, '#06263a'], [.12, '#0c4c5a'], [.22, '#12807e'], [.34, '#34bfa8'], [1, '#c8fbe0']]);
  b.tex(/Tops/, (u, v, r, g, bl, l) => l < .42 ? wool : shirt); b.shade(/Tops/, '#9a90d8');
  b.tex(/Tie/, () => ramp([[0, '#6a2a08'], [.4, '#c8781a'], [.7, '#ffbe3c'], [1, '#fff0a8']])); b.shade(/Tie/, '#e8a070');
  b.tex(/Bottoms/, () => ramp([[0, '#2a1a18'], [.1, '#4c342a'], [.22, '#7c5c44'], [.4, '#b8946c'], [1, '#f4e0c0']])); b.shade(/Bottoms/, '#b08a9a');
  b.tex(/Shoes/, () => ramp([[0, '#1a0c14'], [.12, '#3c2028'], [.3, '#8a5248'], [1, '#f0c8a8']]));
  const hair = ramp([[0, '#241018'], [.25, '#5a2c1c'], [.5, '#a05a2a'], [.75, '#d8924a'], [1, '#ffd890']]); b.tex(/Hair/i, () => hair); b.shade(/HAIR/i, '#a86a7a');
  const eye = ramp([[0, '#06222a'], [.2, '#0c5a5e'], [.4, '#24a49a'], [.65, '#8af0d0'], [1, '#ffffff']]); b.tex(/EyeIris/, () => eye);
  b.mat(/FaceBrow|Eyeline|Eyelash/, m => m.color && m.color.set('#4a2420')); b.shade(/SKIN/, '#e8a090');
  b.raw('head').scale.setScalar(1.08); b.vrm.scene.scale.setScalar(1.0);
  // headphones resting round the neck
  const H = new THREE.Group(); b.raw('neck').add(H); b.phones = H; const dk = toon('#2a1c4a'), br = toon('#ffb52e'); const band = outline(new THREE.Mesh(new THREE.TorusGeometry(.088, .0085, 10, 36, Math.PI * 1.35), dk), .0018); band.rotation.set(Math.PI / 2 + .25, 0, Math.PI / 2 - Math.PI * .675); band.position.set(0, .012, .0); H.add(band);
  for (const s of [-1, 1]) { const c = new THREE.Group(); const a = outline(new THREE.Mesh(new THREE.CylinderGeometry(.034, .034, .024, 24), br), .0018), d = outline(new THREE.Mesh(new THREE.CylinderGeometry(.03, .036, .016, 24), dk), .0016); d.position.y = -.018; c.add(a, d); c.rotation.set(Math.PI / 2 - .35, 0, s * .35); c.position.set(s * .06, -.02, -.085); H.add(c); }
  return b;
}
