// lab3d.js: the film sets of Lecture 10: a bead of glass in water, held by laser light (Lyon, 2012), an artist's picture. Sets: the optical bench with the water cell between two lenses; inside the water: the bead over the curve of its energy (two valleys, a hill, a slope).
// True to the paper (Berut et al., Nature 483, 187 (2012)): a bead of silica in water, two traps made by one laser beam, a hill between them that is lowered and raised, a force that pushes the bead to one side.
// Not to scale: the distance of the traps is about the radius of the bead; the light (1024 nm, infrared) is drawn orange-red; the molecules of the water are drawn as points of light; the energy is drawn as a surface under the bead.
import * as B from 'board'; import { ss, io, cl, lerp, TAU, PI, rng } from 'board';
import * as L from 'film/lib.js'; import { std, tex, set, show, p2, spr, rod } from 'film/stage.js'; const { THREE, V, C, mesh, phys, glow } = L;
import { A0, A1 } from './kit.js'; export { p2 };
const RED = 0xff6a2e;

// ---------- 1. the optical bench ----------
const benchB = f => {
  const s = new THREE.Scene(), O = { s, c: L.cam(36, 200) }, r = rng(5); s.background = C(0x05080d); s.environment = f.env(.55, [0x6fb4e8, 0xffb27a], 0x0a121a); s.environmentIntensity = .8;
  const holes = tex(1024, 1024, (x, w, h) => { x.fillStyle = '#23292e'; x.fillRect(0, 0, w, h); for (let i = 0; i < 9000; i++) { x.fillStyle = `rgba(255,255,255,${.02 * r()})`; x.fillRect(r() * w, r() * h, 40 * r(), 1); } for (let i = 0; i < 16; i++) for (let j = 0; j < 16; j++) { const X = 32 + 64 * i, Y = 32 + 64 * j; x.fillStyle = '#525c63'; x.beginPath(); x.arc(X, Y, 9, 0, TAU); x.fill(); x.fillStyle = '#04070a'; x.beginPath(); x.arc(X, Y, 7, 0, TAU); x.fill(); } }, { rep: [3, 3] });
  mesh(new THREE.PlaneGeometry(48, 48).rotateX(-PI / 2), new THREE.MeshStandardMaterial({ map: holes, metalness: .55, roughness: .42 }), [0, 0, 0], { to: s });
  L.sun(s, 0xbfdcff, 1.7, [-7, 12, 8], { sh: 14 }); L.point(s, 0xffa45e, 26, [6, 5, -5], 30); L.point(s, 0x4fa8ff, 30, [-8, 4, -6], 34);
  const steel = std(0xaab4bb, { metalness: .95, roughness: .24 }), dark = std(0x1b2126, { metalness: .5, roughness: .4 }), black = std(0x0d1013, { roughness: .55 }), brass = std(0xd2a04e, { metalness: .9, roughness: .3 }), cyl = (r0, r1, h, y, m, x = 0, z = 0, n = 64) => mesh(new THREE.CylinderGeometry(r1, r0, h, n), m, [x, y + h / 2, z], { to: s });
  // the lower lens, the stage, the water cell, the upper lens
  cyl(1.05, 1.05, .5, 0, black); cyl(.82, .82, 1.0, .5, dark); cyl(.86, .86, .16, .86, brass); cyl(.80, .52, .55, 1.5, steel); cyl(.50, .22, .42, 2.05, steel);
  cyl(.22, .50, .42, 3.42, steel); cyl(.52, .80, .55, 3.84, steel); cyl(.82, .82, .95, 4.39, dark); cyl(.86, .86, .14, 4.8, brass);
  for (const e of [-1, 1]) { rod([e * 2.5, 0, -1.5], [e * 2.5, 6.4, -1.5], .13, steel, s); rod([e * 2.5, 2.62, -1.5], [e * 1.55, 2.62, 0], .10, dark, s); cyl(.32, .32, .16, 0, black, e * 2.5, -1.5); } rod([-2.5, 5.0, -1.5], [0, 5.0, -.4], .10, dark, s); rod([2.5, 5.0, -1.5], [0, 5.0, -.4], .10, dark, s);
  mesh(new L.RoundedBoxGeometry(3.4, .14, 2.0, 3, .05), dark, [0, 2.55, 0], { to: s }); mesh(new THREE.CylinderGeometry(.62, .62, .16, 48), black, [0, 2.55, 0], { to: s });
  const water = new THREE.MeshPhysicalMaterial({ color: 0x5fc4ee, transparent: true, opacity: .42, roughness: .08, clearcoat: 1, emissive: 0x0c4a6a, emissiveIntensity: .6, depthWrite: false }), glass = new THREE.MeshPhysicalMaterial({ color: 0xdff4ff, transparent: true, opacity: .22, roughness: .04, clearcoat: 1, depthWrite: false });
  mesh(new L.RoundedBoxGeometry(1.7, .46, 1.1, 3, .06), water, [0, 2.88, 0], { to: s, cast: false }); mesh(new L.RoundedBoxGeometry(1.9, .60, 1.3, 3, .06), glass, [0, 2.90, 0], { to: s, cast: false });
  // the beam: along the bench, up by a mirror, through both lenses
  const bm = (a, b, w, k) => { const m = rod(a, b, w, glow(RED, k, L.ADD), s, { cast: false }); m.castShadow = m.receiveShadow = false; return m; }; O.bm = [bm([-9, .95, 3.6], [-3.2, .95, 3.6], .05, 1.6), bm([-3.2, .95, 3.6], [0, .95, .8], .05, 1.6)];
  for (const [x, z, a] of [[-3.2, 3.6, 1.0], [-9, 3.6, 0]]) { cyl(.24, .24, .7, 0, steel, x, z); mesh(new THREE.CylinderGeometry(.42, .42, .10, 40).rotateX(PI / 2), steel, [x, .95, z], { to: s, r: [0, a, 0] }); }
  mesh(new L.RoundedBoxGeometry(2.6, .95, 1.0, 4, .12), std(0x7b2b1d, { roughness: .35, metalness: .3 }), [-9.4, .62, 3.6], { to: s });
  for (const [y0, y1, w0, w1] of [[2.47, 2.88, .20, .022], [2.88, 3.42, .022, .22]]) { const g = new THREE.CylinderGeometry(w1, w0, y1 - y0, 40, 1, true), m = mesh(g, glow(RED, .9, { ...L.ADD, side: THREE.DoubleSide, opacity: .55 }), [0, (y0 + y1) / 2, 0], { to: s, cast: false, rec: false }); O.bm.push(m); }
  O.foc = spr(s, 0xffc08a, 2.2); O.foc.position.set(0, 2.88, 0); O.foc.scale.set(.5, .5, 1); O.l = L.point(s, RED, 5, [0, 2.9, .2], 6);
  // some posts, a camera, a cable for depth
  for (const [x, z, h] of [[4.4, 2.4, 1.6], [5.6, -1.0, 2.4], [-5.2, -2.6, 2.1], [6.8, 3.4, 1.2]]) { cyl(.16, .16, h, 0, steel, x, z); cyl(.36, .36, .12, 0, black, x, z); mesh(new THREE.CylinderGeometry(.42, .42, .34, 40).rotateZ(PI / 2), dark, [x, h + .3, z], { to: s, r: [0, x, 0] }); }
  mesh(new L.RoundedBoxGeometry(1.2, .9, .9, 4, .08), std(0x20282e, { roughness: .4 }), [4.4, 5.0, -1.5], { to: s }); rod([.8, 5.0, -.6], [3.8, 5.0, -1.5], .16, steel, s);
  return O;
};
export const bench = o => { const O = set('bench', benchB), k = (o.k ?? 1) * (1 + .06 * Math.sin(B.T * 9)); O.foc.material.color.copy(C(0xffc08a)).multiplyScalar(2.2 * k); O.l.intensity = 5 * k; show(O, o, { bloom: .42, ex: 1.35, vg: .5, fog: { d: .006, y: 0, k: .2, max: .5, c: 0x24384a } }); };

// ---------- 2. in the water: the bead over the curve of its energy ----------
export const D0 = 1.55, RB = .62;                                                       // place of the valleys, radius of the bead
export const land = (x, b, tl) => { const u = x / D0, w = Math.abs(u) - 1; return 1.45 * (b * (1 - u * u) ** 2 * (Math.abs(u) < 1 ? 1 : 0) + (Math.abs(u) > 1 ? 1.6 * w * w * (1 + w) : 0) + (1 - b) * 0) + tl * x * .42; };
const NX = 120, NZ = 26, WX = 6.6, WZ = 4.2;
const wellB = f => {
  const s = new THREE.Scene(), O = { s, c: L.cam(36, 200) }, r = rng(8); s.background = C(0x031320); s.environment = f.env(.8, [0x79d0ff, 0xff9a5a], 0x06283c);
  L.sun(s, 0xd4efff, 1.5, [-5, 9, 6], { sh: 7 }); L.point(s, 0x3ab4ff, 22, [-6, 3, -4], 30); O.warm = L.point(s, RED, 14, [0, 3.4, 1.2], 14);
  O.g = new THREE.PlaneGeometry(WX, WZ, NX, NZ).rotateX(-PI / 2); const n = O.g.attributes.position.count; O.g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); mesh(O.g, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .34, metalness: .25, side: THREE.DoubleSide, transparent: true, opacity: .93 }), [0, 0, 0], { to: s, cast: false });
  O.rim = [0, 1].map(() => { const q = new L.Ribbon(NX + 1, 0xffd24a, { k: 1.5 }); s.add(q.o); return q; });
  const gl = new THREE.MeshPhysicalMaterial({ color: 0xe6f7ff, roughness: .03, metalness: 0, clearcoat: 1, transparent: true, opacity: .62, envMapIntensity: 2.2, emissive: 0x1a5f7a, emissiveIntensity: .35 }); O.bead = mesh(new THREE.SphereGeometry(RB, 64, 48), gl, [0, 0, 0], { to: s }); O.core = spr(s, 0xffb070, .8); O.shine = mesh(new THREE.SphereGeometry(RB * .99, 48, 32), new THREE.MeshPhysicalMaterial({ color: 0x9fe2ff, roughness: .1, transparent: true, opacity: .25, side: THREE.BackSide }), [0, 0, 0], { to: s, cast: false });
  O.cone = [-1, 1].map(e => { const G = []; for (const k of [0, 1]) { const g = new THREE.CylinderGeometry(k ? 1.25 : .16, k ? .16 : 1.0, 4.2, 48, 1, true), m = mesh(g, glow(RED, .20, { ...L.ADD, side: THREE.DoubleSide }), [e * D0, 0, 0], { to: s, cast: false, rec: false }); m.renderOrder = 4; G.push(m); } return G; });
  O.n = 1500; O.cl = L.cloud(O.n, .055, { k: 1.0 }); s.add(O.cl); O.p0 = Array.from({ length: O.n }, () => [(r() - .5) * 15, -2.2 + 7.4 * r(), -5 + 9 * r(), r() * 99, .4 + 1.1 * r()]); return O;
};
// o.x = place of the bead, o.b = height of the hill (0..1), o.tl = slope (> 0: down to the left), o.heat = how warm the water round the bead is, o.lab = names of the valleys, o.las = light, o.none = no bead
export const well = o => {
  const O = set('well', wellB), t = B.T, b = o.b ?? 1, tl = o.tl ?? 0, x = o.x ?? -D0, h = o.heat ?? 0, P = O.g.attributes.position, K = O.g.attributes.color, q = C(0), lo = C(0x0b4f7a), hi = C(0xffb04a), mid = C(0x1f9fc4), cp = V(...o.cam);
  for (let i = 0; i < P.count; i++) { const y = land(P.getX(i), b, tl); P.setY(i, y); q.copy(lo).lerp(mid, ss(0, .7, y + .3)).lerp(hi, ss(.7, 2.2, y)); K.setXYZ(i, q.r, q.g, q.b); } P.needsUpdate = K.needsUpdate = true; O.g.computeVertexNormals();
  O.rim.forEach((e, k) => e.set(u => { const X = (u - .5) * WX; return [X, land(X, b, tl) + .02, (k - .5) * WZ, k ? 1 : .35]; }, .05, cp));
  const wob = .05 * L.n1(t * 3.1, 7), y = land(x, b, tl) + RB * 1.02 + .05 + wob; O.bead.visible = O.shine.visible = O.core.visible = !o.none; O.bead.position.set(x, y, 0); O.shine.position.copy(O.bead.position); O.core.position.copy(O.bead.position); O.core.scale.set(1.5, 1.5, 1); O.core.material.color.copy(C(0xff9a50)).multiplyScalar(.25 + .5 * h);
  const las = o.las ?? 1; O.cone.forEach((G, i) => { const yf = land((i ? 1 : -1) * D0, b, tl) + RB; G[0].position.y = yf - 2.1; G[1].position.y = yf + 2.1; G.forEach(m => { m.visible = las > 0; m.material.opacity = las * (.8 + .1 * Math.sin(t * 7 + i)); }); }); O.warm.intensity = 8 * las + 16 * h; O.warm.position.x = x * .4;
  const A = O.cl.geometry.attributes, p = A.position.array, c = A.col.array; O.p0.forEach(([a, d, e, f, z], i) => { const m = .16 + .30 * h, w = 1.6 + 3.2 * h, X = a + m * L.n1(t * w * z, f), Y = d + m * L.n1(t * w * z, f + 31), Z = e + m * L.n1(t * w * z, f + 67), dd = Math.hypot(X - x, Y - y, Z), k = h * Math.exp(-dd * dd / 7), in_ = dd < RB * 1.05; p[3 * i] = X; p[3 * i + 1] = Y; p[3 * i + 2] = Z; const s = in_ ? 0 : .30 + .25 * Math.sin(f); c[3 * i] = s * lerp(.35, 3.2, k); c[3 * i + 1] = s * lerp(.8, 1.3, k); c[3 * i + 2] = s * lerp(1.15, .5, k); }); A.position.needsUpdate = A.col.needsUpdate = true;
  show(O, { cam: o.cam, look: o.look, fov: o.fov, sh: .006 }, { bloom: .38, ex: 1.25, vg: .6, fog: { d: .035, y: 3, k: .05, max: .8, c: 0x0a3a55 }, ...(o.fx || {}) }); return [x, y, 0];
};
