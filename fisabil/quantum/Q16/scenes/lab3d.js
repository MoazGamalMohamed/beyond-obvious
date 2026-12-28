// lab3d.js: the film set of Lecture 16, an artist's picture: one photon passes the same plate again and again.
// True to the paper (Higgins et al., Nature 450, 393, 2007): single photons, a half-wave plate with an unknown angle between two mirrors, up to 32 passes, then two single-photon detectors.
// Free: the positions of the source and the detectors, the holders, the colours, the light. The second plate with the known angle and the plates in front of the mirrors are left out.
import * as B from 'board'; import { ss, cl, lerp, TAU, PI, rng } from 'board';
import * as L from 'film/lib.js'; import { std, set, show, p2, spr } from 'film/stage.js'; const { THREE, V, C, mesh, phys, RoundedBoxGeometry } = L; export { p2 };
const XM = 1.15, Y = .62, Z0 = .50, NP = 32, DZ = 2 * Z0 / NP;
// the corners of the way of the photon: in from the left, 32 times between the mirrors, out to the left again
export const WAY = (() => { const P = [[-3.3, Y, Z0 + .06]]; for (let i = 0; i < NP; i++) P.push([i % 2 ? -XM : XM, Y, Z0 - DZ * (i + .5)]); P[NP] = [-3.0, Y, -Z0 - .12]; return P; })();
// place after s passes (s = -1: at the source, 0 ... 32: passes done)
export const place = s => { const k = cl((s + 1) / (NP + 1)) * NP, i = Math.min(NP - 1, Math.floor(k)), f = k - i, a = WAY[i], b = WAY[i + 1]; return a.map((v, j) => lerp(v, b[j], f)); };
const labB = f => {
  const s = new THREE.Scene(), r = rng(16), O = { s, c: L.cam(34, 60) }; s.background = C(0x04070c); s.environment = f.env(.6, [0x7fc4ff, 0xffbf80], 0x060a10); s.environmentIntensity = .55; s.fog = new THREE.Fog(0x04070c, 9, 22);
  const steel = new THREE.MeshPhysicalMaterial({ color: 0xaab6be, metalness: 1, roughness: .27 }), black = phys(0x14191f, { roughness: .42, clearcoat: .35 }), brass = new THREE.MeshPhysicalMaterial({ color: 0xe0ad5c, metalness: 1, roughness: .3 });
  // the table with its grid of holes
  const cv = document.createElement('canvas'); cv.width = 2048; cv.height = 1400; { const x = cv.getContext('2d'); x.fillStyle = '#1a2026'; x.fillRect(0, 0, 2048, 1400); for (let i = 0; i < 44; i++) for (let j = 0; j < 30; j++) { x.fillStyle = '#05080a'; x.beginPath(); x.arc(24 + i * 46.5, 24 + j * 46.5, 6.4, 0, TAU); x.fill(); x.strokeStyle = '#444f58'; x.lineWidth = 1.6; x.beginPath(); x.arc(24 + i * 46.5, 24 + j * 46.5, 7.8, .3, 2.6); x.stroke(); } }
  const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8; mesh(new RoundedBoxGeometry(9.4, .2, 6.4, 4, .05), black, [0, -.11, 0], { to: s }); mesh(new THREE.PlaneGeometry(9.3, 6.3).rotateX(-PI / 2), new THREE.MeshPhysicalMaterial({ map: tx, roughness: .45, metalness: .5 }), [0, .001, 0], { to: s, cast: false });
  const post = (x, z, h) => { mesh(new THREE.CylinderGeometry(.035, .035, h, 20), steel, [x, h / 2, z], { to: s }); mesh(new THREE.CylinderGeometry(.13, .14, .05, 30), black, [x, .025, z], { to: s }); mesh(new THREE.CylinderGeometry(.058, .058, h * .45, 20), black, [x, h * .225, z], { to: s }); };
  // the two mirrors: discs that face each other
  for (const e of [-1, 1]) { const g = new THREE.Group(); g.position.set(e * (XM + .05), Y, 0); g.rotation.z = PI / 2; s.add(g); mesh(new THREE.CylinderGeometry(.55, .55, .08, 72), new THREE.MeshPhysicalMaterial({ color: 0xdfeefa, metalness: 1, roughness: .035, envMapIntensity: 1.7 }), null, { to: g }); mesh(new THREE.TorusGeometry(.565, .045, 18, 80).rotateX(PI / 2), black, [0, e * -.03, 0], { to: g }); mesh(new THREE.TorusGeometry(.525, .006, 8, 80).rotateX(PI / 2), brass, [0, e * .045, 0], { to: g, cast: false }); post(e * (XM + .07), 0, Y - .56); }
  // the plate with the unknown angle, in a ring that can turn
  { const g = new THREE.Group(); g.position.set(0, Y, 0); g.rotation.z = PI / 2; s.add(g); O.gl = new THREE.MeshPhysicalMaterial({ color: 0xffa65a, transparent: true, opacity: .26, roughness: .04, metalness: .1, envMapIntensity: 2.2, side: THREE.DoubleSide, depthWrite: false, emissive: 0xff8a30, emissiveIntensity: .1 }); mesh(new THREE.CylinderGeometry(.55, .55, .022, 72), O.gl, null, { to: g, cast: false }); mesh(new THREE.TorusGeometry(.60, .055, 18, 90).rotateX(PI / 2), black, null, { to: g }); mesh(new THREE.TorusGeometry(.60, .012, 8, 90).rotateX(PI / 2), brass, [0, .054, 0], { to: g, cast: false });
    for (let i = 0; i < 36; i++) { const a = i / 36 * TAU; mesh(new THREE.BoxGeometry(.006, .004, i % 9 ? .03 : .06), brass, [.64 * Math.cos(a), .04, .64 * Math.sin(a)], { to: g, cast: false }).rotation.y = -a + PI / 2; } post(0, 0, Y - .62); }
  // the source of single photons and the two detectors
  mesh(new RoundedBoxGeometry(.9, .5, .5, 4, .04), black, [-3.75, Y, Z0 + .08], { to: s }); mesh(new THREE.CylinderGeometry(.07, .09, .18, 28).rotateZ(PI / 2), brass, [-3.24, Y, Z0 + .06], { to: s }); post(-3.75, Z0 + .08, Y - .25);
  mesh(new RoundedBoxGeometry(.26, .26, .26, 3, .015), new THREE.MeshPhysicalMaterial({ color: 0xbfe9ff, transparent: true, opacity: .42, roughness: .03, metalness: .1, envMapIntensity: 2 }), [-3.0, Y, -Z0 - .12], { to: s, cast: false }); post(-3.0, -Z0 - .12, Y - .13);
  O.d = [[-3.85, -Z0 - .02], [-3.7, -Z0 - .72]].map(([x, z], i) => { mesh(new RoundedBoxGeometry(.5, .34, .34, 4, .04), black, [x, Y, z], { to: s }); mesh(new THREE.CylinderGeometry(.09, .09, .1, 28).rotateZ(PI / 2), steel, [x + .28, Y, z], { to: s }); post(x, z, Y - .17); const q = spr(s, 0x6dffa6, 0); q.position.set(x + .1, Y + .24, z); return q; });
  mesh(new THREE.PlaneGeometry(40, 40).rotateX(-PI / 2), std(0x0c1116, { roughness: .7 }), [0, -1.6, 0], { to: s, cast: false });
  { const n = 60, cd = L.cloud(n, .5, { k: .5 }), P = cd.geometry.attributes; for (let i = 0; i < n; i++) { P.position.array.set([-8 + 17 * r(), -.6 + 4 * r(), -7.5 + 2 * r()], i * 3); const c = C([0xffb35a, 0x5fb4ff, 0xff6a4a, 0x8affc2][Math.floor(r() * 4)]); P.col.array.set([c.r, c.g, c.b], i * 3); P.sz.array[i] = .25 + .5 * r(); } s.add(cd); }
  O.rb = WAY.slice(1).map(() => { const q = new L.Ribbon(2, 0xffd45e, { k: 1, core: .5 }); s.add(q.o); return q; }); O.p = spr(s, 0xffd45e, 0); O.pw = spr(s, 0xffffff, 0); O.pl = L.point(s, 0xffd45e, 0, [0, Y, 0], 2.2, 1.6);
  const k1 = L.sun(s, 0xe2ecff, 2.1, [-3, 6, 4.5], { sh: 6 }); k1.shadow.camera.far = 20; k1.shadow.camera.updateProjectionMatrix(); s.add(new THREE.HemisphereLight(0x9fb9d8, 0x2a2018, .5)); L.point(s, 0xffb870, 20, [4.2, 2.6, 3.2], 12, 1.7); L.point(s, 0x6f8cff, 16, [-4.6, 2.2, 2.8], 11, 1.8); return O;
};
// o.s = passes done (-1 ... 32), o.trace = strength of the way behind the photon, o.all = the whole way, o.hit = [detector 0, detector 1], o.gl = light in the plate
const AM = C(0xffd45e), GR = C(0x6dffa6), WH = C(0xfffbe8);
export const lab = o => {
  const O = set('lab16', labB), cp = V(...o.cam), s = o.s ?? -1, k = cl((s + 1) / (NP + 1)) * NP, on = o.on ?? 1; O.gl.emissiveIntensity = .12 + .9 * (o.gl ?? 0);
  O.rb.forEach((q, i) => { const f = o.all ? 1 : cl(k - i), a = o.all ? o.all : (o.trace ?? 0) * (f > 0 ? 1 : 0); q.o.visible = a > .01 && f > .01; if (!q.o.visible) return; const A = WAY[i], E = WAY[i + 1].map((v, j) => lerp(A[j], v, f)); q.m.uniforms.k.value = a; q.set(u => [lerp(A[0], E[0], u), lerp(A[1], E[1], u), lerp(A[2], E[2], u), 1], .018, cp); });
  const p = V(...place(s)); [O.p, O.pw, O.pl].forEach(g => g.position.copy(p)); O.p.material.color.copy(AM).multiplyScalar(.95 * on); O.p.scale.setScalar(.42); O.pw.material.color.copy(WH).multiplyScalar(.95 * on); O.pw.scale.setScalar(.12); O.pl.intensity = 1.6 * on;
  O.d.forEach((q, i) => { const h = (o.hit || [0, 0])[i]; q.material.color.copy(GR).multiplyScalar(h); q.scale.setScalar(.5); });
  show(O, o, { bloom: .40, ex: o.ex ?? 1.15, sat: 1.08, con: .10, vg: .55, dof: o.dof });
};
