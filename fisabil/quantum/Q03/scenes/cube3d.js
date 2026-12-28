// cube3d.js: a cube tied to the six walls of a room by ribbons (Dirac's belt trick). Nothing is faked: every ribbon point at the share s of the way from the cube (0) to the wall (1) is turned by the unit quaternion q(s).
// The cube has q(0), the walls q(1) = 1, and a sphere of points turns as one piece, so two ribbons never cross each other.
import * as B from 'board'; import { ss, cl, lerp, TAU, PI } from 'board';
import * as L from 'film/lib.js'; const { THREE, V, C, mesh, phys, glow, RoundedBoxGeometry } = L;
import { set, show, std, tex } from './lab3d.js';
const Q4 = (w, x, y, z) => new THREE.Quaternion(x, y, z, w), N = 150, R0 = .56, R1 = 2.62, HW = .235, sig = s => ss(.03, .97, s);
// 1. the cube has turned by the angle th about the upright axis
export const twist = th => s => { const a = th * (1 - sig(s)) / 2; return Q4(Math.cos(a), 0, Math.sin(a), 0); };
// 2. after ONE turn: the cube stays, the ribbons are carried round it (the axis of the twist tilts by b): the twist changes its sense and never goes away
export const carry1 = b => s => { const a = PI * (1 - sig(s)); return Q4(Math.cos(a), Math.sin(a) * Math.sin(b), Math.sin(a) * Math.cos(b), 0); };
// 3. after TWO turns: the cube stays, the ribbons are carried round it: a from 0 (two full turns of twist) to pi/2 (no twist at all). q = 1 + cos a [(1 - cos 2 pi u)(-cos a + i sin a) + sin 2 pi u . j], |q| = 1 for every a and u
export const carry2 = a => s => { const u = 1 - sig(s), c = Math.cos(a), k = Math.cos(TAU * u), z = Math.sin(TAU * u); return Q4(1 - c * c * (1 - k), c * Math.sin(a) * (1 - k), c * z, 0); };
const DIR = [[[1, 0, 0], [0, 1, 0], 0xffab5e, 0x8a4f1e], [[-1, 0, 0], [0, 1, 0], 0xffab5e, 0x8a4f1e], [[0, 0, 1], [0, 1, 0], 0x86d98f, 0x2f7a45], [[0, 0, -1], [0, 1, 0], 0x86d98f, 0x2f7a45], [[0, 1, 0], [1, 0, 0], 0xff9fc6, 0x9c4672], [[0, -1, 0], [1, 0, 0], 0xff9fc6, 0x9c4672]];
const build = f => {
  const s = new THREE.Scene(), O = { s, c: L.cam(32, 60) }; s.background = C(0x070e14); s.environment = f.env(.55, [0x9fd8ff, 0xffd9a0], 0x0a141b); s.environmentIntensity = .55;
  const wall = tex(1024, 1024, (x, W, H) => { x.fillStyle = '#25404d'; x.fillRect(0, 0, W, H); x.strokeStyle = 'rgba(150,200,220,.16)'; x.lineWidth = 3; for (let i = 0; i <= 8; i++) { x.beginPath(); x.moveTo(i * W / 8, 0); x.lineTo(i * W / 8, H); x.moveTo(0, i * H / 8); x.lineTo(W, i * H / 8); x.stroke(); } }); const h = R1 + .10; mesh(new THREE.BoxGeometry(2 * h, 2 * h, 2 * h), new THREE.MeshStandardMaterial({ map: wall, side: THREE.BackSide, roughness: .85 }), [0, 0, 0], { to: s, cast: false });
  { const e = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(2 * h, 2 * h, 2 * h)), new THREE.LineBasicMaterial({ color: 0x6fa9bf, transparent: true, opacity: .55 })); s.add(e); }
  const brass = new THREE.MeshPhysicalMaterial({ color: 0xd9b56a, metalness: .85, roughness: .32 }); for (const [d, w] of DIR) { const p = mesh(new RoundedBoxGeometry(.62, .62, .10, 3, .03), brass, d.map(c => c * (R1 + .04)), { to: s }); p.lookAt(0, 0, 0); }
  const G = O.cube = new THREE.Group(); s.add(G); mesh(new RoundedBoxGeometry(1.06, 1.06, 1.06, 5, .09), phys(0x2f8fa8, { roughness: .32, clearcoat: .8 }), null, { to: G }); const face = tex(512, 512, (x, W) => { x.clearRect(0, 0, W, W); x.strokeStyle = x.fillStyle = '#ffd24a'; x.lineWidth = 34; x.lineCap = 'round'; x.beginPath(); x.moveTo(256, 410); x.lineTo(256, 190); x.stroke(); x.beginPath(); x.moveTo(256, 80); x.lineTo(338, 220); x.lineTo(174, 220); x.closePath(); x.fill(); }); const fm = new THREE.MeshBasicMaterial({ map: face, transparent: true, depthWrite: false }); for (const [p, r] of [[[.24, .16, .536], [0, 0, 0]], [[.536, .16, -.24], [0, PI / 2, 0]], [[-.24, .16, -.536], [0, PI, 0]], [[-.536, .16, .24], [0, -PI / 2, 0]]].slice(0, 1)) mesh(new THREE.PlaneGeometry(.40, .40), fm, p, { to: G, r, cast: false, rec: false });
  O.rb = DIR.map(([d, w, c1, c2]) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(N * 9), 3)); const ix = []; for (let i = 0; i < N - 1; i++) for (let j = 0; j < 2; j++) { const a = i * 3 + j; ix.push(a, a + 1, a + 3, a + 1, a + 4, a + 3); } g.setIndex(ix); const o = { roughness: .5, clearcoat: .25 }; mesh(g, phys(c1, { ...o, side: THREE.FrontSide }), null, { to: s }).frustumCulled = false; mesh(g, phys(c2, { ...o, side: THREE.BackSide }), null, { to: s }).frustumCulled = false; return { g, d: V(...d), w: V(...w) }; });
  L.sun(s, 0xfff2dd, 2.5, [3.6, 6.5, 5.2], { sh: 4.2 }); L.sun(s, 0x9fd0ff, .9, [-5, 2.5, 4]); s.add(new THREE.HemisphereLight(0x9cc4d8, 0x20303a, .7)); return O;
};
// o.q = s -> quaternion; o.cam, o.look, o.fov
export const cube3 = o => {
  const O = set('cube', build), P = V(), W2 = V(); O.cube.quaternion.copy(o.q(0)); for (const { g, d, w } of O.rb) { const p = g.attributes.position.array; for (let i = 0; i < N; i++) { const s = i / (N - 1), q = o.q(s), r = lerp(R0 - .05, R1, s); P.copy(d).multiplyScalar(r).applyQuaternion(q); W2.copy(w).multiplyScalar(HW).applyQuaternion(q); p.set([P.x - W2.x, P.y - W2.y, P.z - W2.z, P.x, P.y, P.z, P.x + W2.x, P.y + W2.y, P.z + W2.z], i * 9); } g.attributes.position.needsUpdate = true; g.computeVertexNormals(); }
  show(O, { cam: [4.3, 3.0, 8.2], look: [0, -.05, 0], fov: 40, sh: 0, ...o }, { bloom: .16, ex: 1.12, vg: .45, sat: 1.1 });
};
