// Characters of the series: anime (VRM, CC0 VRoid samples) restyled in code, plus Tayf the chameleon (built here).
import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { VRMLoaderPlugin, VRMUtils } from '@pixiv/three-vrm';
import { VRMAnimationLoaderPlugin, createVRMAnimationClip } from '@pixiv/three-vrm-animation';
const loader = new GLTFLoader();
loader.register(p => new VRMLoaderPlugin(p)); loader.register(p => new VRMAnimationLoaderPlugin(p));
const C = h => new THREE.Color(h);
const lerp = (a, b, t) => a + (b - a) * t, clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export { loader, C, lerp, clamp };

// gradient map: luminance -> colour ramp. pick(u,v,r,g,b) can return another ramp (or null = keep the pixel)
function ramp(stops) { const cs = stops.map(([p, h]) => { const c = new THREE.Color().setStyle(h, THREE.SRGBColorSpace); const s = c.getHexString(); return [p, parseInt(s.slice(0, 2), 16), parseInt(s.slice(2, 4), 16), parseInt(s.slice(4, 6), 16)]; });
  return l => { let i = 1; while (i < cs.length - 1 && l > cs[i][0]) i++; const a = cs[i - 1], b = cs[i], t = clamp((l - a[0]) / (b[0] - a[0])); return [lerp(a[1], b[1], t), lerp(a[2], b[2], t), lerp(a[3], b[3], t)]; }; }
export function recolor(tex, pick, max = 2048, paint) {
  const im = tex.image, s = Math.min(1, max / Math.max(im.width, im.height)), w = im.width * s | 0, h = im.height * s | 0;
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const g = cv.getContext('2d', { willReadFrequently: true }); g.drawImage(im, 0, 0, w, h);
  const d = g.getImageData(0, 0, w, h), p = d.data;
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const k = (y * w + x) * 4; if (!p[k + 3]) continue; const r = p[k], gg = p[k + 1], b = p[k + 2], l = (.3 * r + .59 * gg + .11 * b) / 255; const f = pick(x / w, y / h, r, gg, b, l); if (!f) continue; const c = f(l); p[k] = c[0]; p[k + 1] = c[1]; p[k + 2] = c[2]; }
  g.putImageData(d, 0, 0); paint && paint(g, w, h); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.flipY = tex.flipY; t.wrapS = tex.wrapS; t.wrapT = tex.wrapT; t.anisotropy = 4; return t;
}
export const RAMP = ramp;

export class Char {
  constructor(vrm) { this.vrm = vrm; this.root = new THREE.Group(); this.root.add(vrm.scene); this.h = vrm.humanoid; this.mixer = new THREE.AnimationMixer(vrm.scene); this.clips = {}; this.add = {}; this.v0 = vrm.meta.metaVersion === '0'; vrm.scene.traverse(o => { o.frustumCulled = false; if (o.isMesh) { o.castShadow = true; o.receiveShadow = false; } }); this.mats = {}; vrm.scene.traverse(o => { if (o.isMesh) for (const m of [].concat(o.material)) (this.mats[m.name.replace(' (Instance)', '')] ||= []).push(m); }); this.look = null; this.pre = null; }
  mat(re, f) { for (const k in this.mats) if (re.test(k)) this.mats[k].forEach(m => f(m, k)); }
  tex(re, pick, paint, size) { const done = new Map(); this.mat(re, m => { if (!m.map) return; if (!done.has(m.map)) done.set(m.map, recolor(m.map, pick, size, paint)); m.map = done.get(m.map); if (m.shadeMultiplyTexture !== undefined) m.shadeMultiplyTexture = m.map; m.needsUpdate = true; }); }
  shade(re, col) { this.mat(re, m => { if (m.shadeColorFactor) m.shadeColorFactor.copy(C(col)); }); }
  bone(n) { return this.h.getNormalizedBoneNode(n); }
  raw(n) { return this.h.getRawBoneNode(n); }
  async clip(name) { if (!this.clips[name]) { const g = await loader.loadAsync('/mo/' + name + '.vrma'); this.clips[name] = createVRMAnimationClip(g.userData.vrmAnimations[0], this.vrm); } return this.clips[name]; }
  // layers: [[clip, time, weight], ...] absolute times -> fully deterministic
  play(layers) { this.mixer.stopAllAction(); for (const [n, t, w = 1] of layers) { const c = this.clips[n]; const a = this.mixer.clipAction(c); a.play(); a.time = ((t % c.duration) + c.duration) % c.duration; a.setEffectiveWeight(w); } this.mixer.update(0); }
  rot(b, x = 0, y = 0, z = 0) { const n = this.bone(b); if (n) { const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(x, y, z)); n.quaternion.multiply(q); } }
  set(b, x = 0, y = 0, z = 0, w = 1) { const n = this.bone(b); if (n) n.quaternion.slerp(new THREE.Quaternion().setFromEuler(new THREE.Euler(x, y, z)), w); }
  expr(o) { const m = this.vrm.expressionManager; for (const k of ['aa', 'ih', 'ou', 'ee', 'oh', 'blink', 'blinkLeft', 'blinkRight', 'happy', 'angry', 'sad', 'relaxed', 'surprised', 'neutral', 'Surprised']) if (m.getExpression(k)) m.setValue(k, 0); for (const k in o) if (m.getExpression(k)) m.setValue(k, o[k]); }
  settle(n = 30, dt = 1 / 30) { this.vrm.springBoneManager?.reset(); for (let i = 0; i < n; i++) this.vrm.update(dt); }
  update(dt) { this.vrm.update(dt); this.pre && this.pre(); this.root.updateMatrixWorld(true); this.post && this.post(); }
}
export async function loadChar(file) { const g = await loader.loadAsync('/vrm/' + file); const v = g.userData.vrm; VRMUtils.rotateVRM0(v); return new Char(v); }

const toon = (() => { const d = new Uint8Array([110, 110, 185, 255, 255]); const t = new THREE.DataTexture(d, 5, 1, THREE.RedFormat); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t; })();
export const toonGrad = toon;
export const T = (col, o = {}) => new THREE.MeshToonMaterial({ color: C(col), gradientMap: toon, ...o });
export function outline(mesh, w = .004, col = '#2a1530') { const m = new THREE.ShaderMaterial({ side: THREE.BackSide, uniforms: { w: { value: w }, c: { value: C(col) } }, vertexShader: 'uniform float w;void main(){vec4 p=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);p.xyz+=n*w*clamp(-p.z*.6,.35,3.);gl_Position=projectionMatrix*p;}', fragmentShader: 'uniform vec3 c;void main(){gl_FragColor=vec4(c,1.);}' }); const o = new THREE.Mesh(mesh.geometry, m); o.userData.ol = 1; mesh.add(o); return mesh; }

// ---------- Yaqzan
export async function makeYaqzan() {
  const y = await loadChar('HairSample_Male.vrm'); y.name = 'Y';
  const hood = ramp([[0, '#8a3a05'], [.45, '#d97f08'], [.72, '#ffb917'], [.9, '#ffd23c'], [1, '#fff0a0']]);
  y.tex(/Tops/, (u, v, r, g, b, l) => hood); y.shade(/Tops/, '#ff9a5c');
  const jean = ramp([[0, '#0c1d4a'], [.16, '#1b3f8f'], [.4, '#3f74d6'], [1, '#bfe0ff']]);
  y.tex(/Bottoms/, () => jean); y.shade(/Bottoms/, '#8a86e8');
  const shoe = ramp([[0, '#0b8f8a'], [.12, '#19c9bd'], [.3, '#7ff2e4'], [1, '#ffffff']]); y.tex(/Shoes/, () => shoe);
  const hair = ramp([[0, '#120a20'], [.12, '#2a1430'], [.22, '#4a2038'], [.36, '#8a3b34'], [.55, '#f08a3c'], [1, '#ffd28a']]); y.tex(/Hair/, () => hair); y.shade(/HAIR/, '#8d5a9c');
  const eye = ramp([[0, '#2a0f08'], [.2, '#7a3307'], [.4, '#e58a12'], [.62, '#ffd24a'], [1, '#fffbe0']]); y.tex(/EyeIris/, () => eye);
  // skin a little warmer
  const warm = (u, v, r, g, b, l) => (() => [r * .955, g * .865, b * .775]); y.tex(/SKIN/, warm); y.shade(/SKIN/, '#e79a8a');
  y.mat(/FaceBrow|Eyeline|Eyelash/, m => m.color && m.color.set('#3a1420'));
  // proportions: a fourteen-year-old hero, slightly larger head
  y.raw('head').scale.setScalar(1.2); y.raw('leftUpperLeg').scale.set(1, .9, 1); y.raw('rightUpperLeg').scale.set(1, .9, 1); y.legs = .9;
  y.vrm.scene.scale.setScalar(.92);
  // brass goggles on the forehead
  const head = y.raw('head'), G = new THREE.Group(); head.add(G); y.goggles = G; G.position.set(0, .155, -.112); G.rotation.set(-.42, Math.PI, 0);
  const brass = T('#e8a531'), dark = T('#5a2b1c'), glass = new THREE.MeshToonMaterial({ color: '#3fe0e8', gradientMap: toon, emissive: '#1496b8', emissiveIntensity: .55 });
  for (const s of [-1, 1]) { const e = new THREE.Group(); const r = outline(new THREE.Mesh(new THREE.TorusGeometry(.034, .009, 10, 28), brass), .0022); const c = outline(new THREE.Mesh(new THREE.CylinderGeometry(.034, .037, .02, 28), dark), .002); c.rotation.x = Math.PI / 2; c.position.z = -.009; const gl = new THREE.Mesh(new THREE.SphereGeometry(.033, 24, 12, 0, 6.3, 0, 1.0), glass); gl.rotation.x = Math.PI / 2; gl.position.z = -.013; const hi = new THREE.Mesh(new THREE.CircleGeometry(.007, 12), new THREE.MeshBasicMaterial({ color: '#ffffff' })); hi.position.set(-.01, .012, .0185); e.add(r, c, gl, hi); e.position.set(s * .043, 0, 0); e.rotation.y = s * .32; G.add(e); }
  const br = outline(new THREE.Mesh(new THREE.CapsuleGeometry(.006, .012, 4, 8), brass), .0018); br.rotation.z = Math.PI / 2; br.position.z = .004; G.add(br);
const strap = outline(new THREE.Mesh(new THREE.TorusGeometry(1, .07, 6, 56), dark), .0018); strap.scale.set(.113, .128, .16); strap.rotation.x = Math.PI / 2 + .3; strap.position.set(0, .135, .012); head.add(strap); y.strap = strap;
  return y;
}

// carry only the head (face + hair) of `part` on the head of `body`
function graftHead(body, part, sc = 1, off = [0, 0, 0]) {
  const root = part.vrm.scene; part.h.resetNormalizedPose(); part.vrm.update(0); root.updateMatrixWorld(true);
  const M0 = new THREE.Matrix4().copy(root.matrixWorld).invert().multiply(part.raw('head').matrixWorld), inv = M0.clone().invert(); const base = root.matrix.clone();
  const S = new THREE.Matrix4().makeScale(sc, sc, sc), O = new THREE.Matrix4().makeTranslation(...off); root.matrixAutoUpdate = false; body.root.add(root);
  return () => { body.root.updateMatrixWorld(true); const hw = body.raw('head').matrixWorld; root.matrix.copy(body.root.matrixWorld).invert().multiply(hw).multiply(O).multiply(S).multiply(inv); root.updateMatrixWorld(true); };
}
const showOnly = (c, re) => c.vrm.scene.traverse(o => { if (o.isMesh) { const n = [].concat(o.material).map(m => m.name).join(); if (!re.test(n)) o.visible = false; } });

// long wavy seventeenth-century hair, built lock by lock on the head bone (front of the head = -z)
export function makeLongHair(head, { cols = ['#6b4a5c', '#c9a27a', '#f3d9a6'], len = .3, wave = .012, n = 15, y0 = .182, c = [0, .1, .004], r = [.098, .094, .106], face = .62, scale = 1 } = {}) {
  const G = new THREE.Group(); head.add(G); const geos = [], mat = new THREE.MeshToonMaterial({ vertexColors: true, gradientMap: toon }); const rnd = (k => () => (k = (k * 16807) % 2147483647) / 2147483647)(77);
  const A = cols.map(C);
  const lock = (pts, w, th, tint) => { const cv = new THREE.CatmullRomCurve3(pts), N = 22, S = 8, P = [], I = [], col = [], K = [];
    for (let i = 0; i <= N; i++) { const t = i / N, p = cv.getPoint(t), tg = cv.getTangent(t); const out = new THREE.Vector3(p.x - c[0], (p.y - c[1]) * .4, p.z - c[2]).normalize(); const side = new THREE.Vector3().crossVectors(tg, out).normalize(); out.crossVectors(side, tg).normalize(); const f = Math.pow(Math.sin(Math.PI * Math.min(1, (t * .93 + .13))), .55) * (t > .82 ? Math.pow((1 - t) / .18, .7) : 1);
      const k = clamp((t - .35) / .65); const cc = A[0].clone().lerp(A[1], clamp(t * 1.8)).lerp(A[2], clamp((t - .5) * 1.5)).multiplyScalar(tint);
      const shine = Math.exp(-Math.pow((t - .3) / .055, 2)); cc.lerp(A[2].clone().lerp(C('#fff6dc'), .3), shine * .42);
      for (let j = 0; j < S; j++) { const a = j / S * Math.PI * 2; P.push(p.x + side.x * Math.cos(a) * w * f + out.x * Math.sin(a) * th * f, p.y + side.y * Math.cos(a) * w * f + out.y * Math.sin(a) * th * f, p.z + side.z * Math.cos(a) * w * f + out.z * Math.sin(a) * th * f); col.push(cc.r, cc.g, cc.b); K.push(k); }
      if (i) for (let j = 0; j < S; j++) { const a = (i - 1) * S + j, b = (i - 1) * S + (j + 1) % S; I.push(a, a + S, b, b, a + S, b + S); } }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setIndex(I); g.computeVertexNormals(); g.userData = { base: Float32Array.from(P), k: K }; const m = outline(new THREE.Mesh(g, mat), .0011, '#5a2a30'); m.frustumCulled = false; m.castShadow = true; G.add(m); geos.push(g); };
  const V = (x, y, z) => new THREE.Vector3(x, y, z);
  for (const s of [-1, 1]) {
    for (let layer = 0; layer < 3; layer++) { const nn = n - layer * 3; for (let i = 0; i < nn; i++) { const q = (i + layer * .33) / (nn - 1 + layer * .33), ph = lerp(face + layer * .12, Math.PI, q), L = len * (1 - layer * .12) * (.82 + .3 * rnd()), g = 1.03 + (layer == 1 ? -.05 : layer == 2 ? .055 : 0) + .02 * rnd(); const sx = Math.sin(ph) * s, cz = -Math.cos(ph), z0 = lerp(-.075, .06, q), f0 = rnd() * 6.28, A1 = wave * (.7 + .8 * rnd());
      const pts = [V(.003 * s, y0 + .012 * Math.sin(q * Math.PI) + layer * .003, z0 + c[2]), V(c[0] + sx * r[0] * .6 * g + .016 * s, y0 + .004, c[2] + lerp(z0, cz * r[2], .5)), V(c[0] + sx * r[0] * g * 1.02, c[1] + .048, c[2] + cz * r[2] * g), V(c[0] + sx * r[0] * g * 1.07, c[1] - .02, c[2] + cz * r[2] * g * 1.03)];
      for (let k = 1; k <= 7; k++) { const u = k / 7, y = c[1] - .02 - (L + .05) * u, amp = A1 * (.4 + 1.1 * u), o = 1.08 + .1 * Math.sin(u * 7.5 + f0 * .25) + .1 * u; const tx = Math.cos(ph) * s, tz = Math.sin(ph); const w1 = Math.sin(u * 9.5 + f0) * amp; pts.push(V(c[0] + sx * r[0] * g * o + tx * w1, y, c[2] + cz * r[2] * g * o + tz * w1)); }
      lock(pts, (.0185 + .008 * rnd()) * (layer == 2 ? .72 : 1), .0095, (.8 + .3 * rnd()) * (layer == 1 ? .78 : 1)); } }
    // curtain fringe: rises from the parting, sweeps over the temple and flicks outwards
    for (let i = 0; i < 4; i++) { const o = i * .017, d = i * .011; lock([V(.002 * s, y0 - .002 - o * .25, -.08 + o * .7), V(.02 * s, y0 - .006 - o * .2, -.112 + o * .8), V((.043 + d * .35) * s, .138 - o * .1, -.116 + o * .9), V((.07 + d * .6) * s, .1, -.098 + o), V((.094 + d * .7) * s, .062, -.082 + o), V((.095 + d) * s, .018 - o * .6, -.088 + o), V((.112 + d) * s, -.012 - o, -.086 + o)], .021 - i * .0012, .008, 1.05 + .1 * rnd()); }
  }
  for (const s of [-1, 1]) for (const [w, d] of [[.03, 0], [.026, .022]]) lock([V(.002 * s, y0 - .002, -.06 + d), V(.04 * s, y0 + .002, -.088 + d), V(.078 * s, .148, -.082 + d), V(.098 * s, .092, -.066 + d), V(.103 * s, .03, -.05 + d), V(.108 * s, -.03, -.045 + d)], w, .008, .84);
  for (const [x, z, h, b] of [[.012, -.05, .03, .035], [-.014, -.02, .034, -.04], [.02, .02, .026, .05]]) lock([V(0, y0, z), V(x, y0 + h * .8, z - .01), V(x + b * .6, y0 + h, z - .015), V(x + b * 1.3, y0 + h * .55, z - .02)], .006, .004, 1.1);
  const cap = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 16), T(cols[0])); cap.scale.set(r[0] * 1.02, r[1] * .95, r[2] * .98); cap.position.set(c[0], c[1] + .0165, c[2] + .008); G.add(cap);
  return { G, sway: (x, z) => { for (const g of geos) { const p = g.attributes.position.array, b = g.userData.base, k = g.userData.k; for (let i = 0; i < k.length; i++) { const q = k[i] * k[i]; p[i * 3] = b[i * 3] + x * q; p[i * 3 + 2] = b[i * 3 + 2] + z * q; } g.attributes.position.needsUpdate = true; } } };
}
export async function makeNewton() {
  const b = await loadChar('Base_Male.vrm'); b.name = 'N'; b.mat(/Hair/i, m => m.visible = false);
  const wool = ramp([[0, '#4a0828'], [.12, '#8a1238'], [.22, '#c9264c'], [.34, '#ff5a6e'], [1, '#ffd0b0']]), lin = ramp([[0, '#5a3a78'], [.35, '#b79ad0'], [.6, '#f0dce8'], [.85, '#fff8ec'], [1, '#ffffff']]);
  b.tex(/Tops/, (u, v) => v > .362 && !(u > .43 && u < .57 && v < .49 && Math.abs(u - .5) < (.49 - v) * .62) ? wool : lin, (g, w, h) => { const X = q => q * w, Y = q => q * h; g.strokeStyle = '#ffc64a'; g.lineWidth = w * .007; g.beginPath(); g.moveTo(X(.5), Y(.52)); g.lineTo(X(.5), Y(.9)); g.stroke();
    g.lineWidth = w * .006; for (const s of [-1, 1]) { g.beginPath(); g.moveTo(X(.5), Y(.515)); g.lineTo(X(.5 + s * .078), Y(.45)); g.lineTo(X(.5 + s * .08), Y(.37)); g.stroke(); }
    g.fillStyle = '#ffb52e'; g.fillRect(X(.068), Y(.905), X(.864), Y(.018)); for (let i = 0; i < 6; i++) { const yy = Y(.56 + i * .062); g.fillStyle = '#8a4a12'; g.beginPath(); g.arc(X(.524), yy + 3, w * .0105, 0, 7); g.fill(); g.fillStyle = '#ffd65a'; g.beginPath(); g.arc(X(.524), yy, w * .0095, 0, 7); g.fill(); g.fillStyle = '#fff8d0'; g.beginPath(); g.arc(X(.5215), yy - w * .003, w * .003, 0, 7); g.fill(); } });
  b.shade(/Tops/, '#b08ad8'); b.tex(/Tie/, () => ramp([[0, '#9a86b8'], [.4, '#e6dcee'], [.6, '#ffffff'], [1, '#ffffff']])); b.shade(/Tie/, '#b8a8e0');
  const br = ramp([[0, '#1d1238'], [.1, '#35246a'], [.2, '#5a45a8'], [.4, '#8f7be0'], [1, '#d8c8ff']]), st = ramp([[0, '#b8a0b0'], [.12, '#f4e6d8'], [.3, '#fffaf0'], [1, '#ffffff']]);
  b.tex(/Bottoms/, (u, v) => v < .6 ? br : st, (g, w, h) => { g.fillStyle = '#ffb52e'; g.fillRect(0, h * .585, w, h * .02); }); b.shade(/Bottoms/, '#9a88d8');
  b.tex(/Shoes/, () => ramp([[0, '#3a160c'], [.12, '#7a3a18'], [.3, '#d88a3a'], [1, '#ffe0a0']]));
  const eye = ramp([[0, '#06223a'], [.2, '#0f6f9a'], [.4, '#35c6e6'], [.65, '#b8fff6'], [1, '#ffffff']]); b.tex(/EyeIris/, () => eye);
  b.mat(/FaceBrow|Eyeline|Eyelash/, m => m.color && m.color.set('#5a3440')); b.shade(/SKIN/, '#e8a0a0');
  b.raw('head').scale.setScalar(1.13); b.vrm.scene.scale.setScalar(1.0);
  b.mat(/Tie/, m => m.visible = false);
  // puffed linen sleeves with a lace cuff
  const linen = T('#fff6ee', { emissive: '#6a4a90', emissiveIntensity: .12, side: THREE.DoubleSide }), lace = T('#ffffff', { emissive: '#9a80c0', emissiveIntensity: .15, side: THREE.DoubleSide });
  const tube = (from, prof, mat, wob = .06, k = 9) => { const g = new THREE.CylinderGeometry(1, 1, 1, 40, prof.length - 1, true), p = g.attributes.position, d = from.length(); for (let i = 0; i < p.count; i++) { const u = .5 - p.getY(i), j = Math.round(u * (prof.length - 1)), a = Math.atan2(p.getZ(i), p.getX(i)), R = prof[j][1] * (1 + wob * Math.sin(a * k + j * .7)); p.setXYZ(i, Math.cos(a) * R, prof[j][0] * d, Math.sin(a) * R); } g.computeVertexNormals(); const m = outline(new THREE.Mesh(g, mat), .0022, '#5a3a6a'); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), from.clone().normalize()); m.castShadow = true; m.frustumCulled = false; return m; };
  for (const s of ['left', 'right']) { const el = b.raw(s + 'LowerArm').position, ha = b.raw(s + 'Hand').position;
    b.raw(s + 'UpperArm').add(tube(el, [[.02, .05], [.15, .064], [.35, .072], [.6, .076], [.8, .078], [.95, .07], [1.06, .05]], linen));
    b.raw(s + 'LowerArm').add(tube(ha, [[-.1, .045], [.05, .066], [.2, .075], [.4, .08], [.6, .078], [.75, .064], [.84, .04], [.88, .036]], linen, .07, 8), tube(ha, [[.84, .036], [.9, .05], [.97, .062], [1.02, .066]], lace, .16, 11)); }
  // lace cravat
  const ck = b.raw('neck'), J = new THREE.Group(); ck.add(J); b.cravat = J; const fr = (y, w, h, z, k) => { const g = new THREE.PlaneGeometry(1, 1, 36, 6), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const u = p.getX(i), v = .5 - p.getY(i); const ww = w * (.35 + .75 * v), f = Math.sin(u * k) * .012 * v; p.setXYZ(i, u * ww, y - v * h - Math.cos(u * k * 2) * .004 * v, -(z + f + .02 * (1 - 4 * u * u) + .014 * v)); } g.computeVertexNormals(); const m = outline(new THREE.Mesh(g, lace), .0018, '#6a4a7a'); m.frustumCulled = false; J.add(m); };
  fr(.0, .13, .15, .07, 19); fr(.004, .11, .11, .083, 16); fr(.008, .09, .07, .095, 13); const kn = outline(new THREE.Mesh(new THREE.SphereGeometry(.022, 18, 12), lace), .002, '#6a4a7a'); kn.scale.set(1.25, .8, .8); kn.position.set(0, .012, -.092); J.add(kn);
  // waistcoat skirt, open at the front
  const sk = b.raw('hips'), P0 = 20, gk = new THREE.CylinderGeometry(1, 1, 1, 60, 5, true, .16, Math.PI * 2 - .32), pk = gk.attributes.position; for (let i = 0; i < pk.count; i++) { const v = .5 - pk.getY(i), a = Math.atan2(pk.getX(i), pk.getZ(i)); const R = 1 + v * .42 + Math.sin(a * 7) * .05 * v; pk.setXYZ(i, Math.sin(a) * .142 * R, .055 - v * .2, -Math.cos(a) * .108 * R + .004); } gk.computeVertexNormals();
  const wc = outline(new THREE.Mesh(gk, T('#c4234a', { side: THREE.DoubleSide, emissive: '#5a0a3a', emissiveIntensity: .25 })), .0022, '#3a0820'); wc.frustumCulled = false; wc.castShadow = true; sk.add(wc); b.skirt = wc;
  const hem = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([...Array(61)].map((_, i) => { const a = .16 + i / 60 * (Math.PI * 2 - .32), R = 1.42 + Math.sin((a > Math.PI ? a - 2 * Math.PI : a) * 7) * .05; return new THREE.Vector3(Math.sin(a) * .142 * R, -.145, -Math.cos(a) * .108 * R + .004); })), 90, .005, 6), T('#ffc64a')); hem.frustumCulled = false; sk.add(hem);
  b.hair = makeLongHair(b.raw('head'), { face: 1.02, len: .24, n: 13, wave: .013, cols: ['#7a4a3a', '#c98a4a', '#ffd98a'] }); return b;
}
