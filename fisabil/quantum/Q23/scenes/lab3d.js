// lab3d.js: the film set of Lecture 23, an artist's picture: one calcium ion held above a chip (Oxford 2025).
// True to the paper: a surface trap, metal electrodes on a chip, the ion 40 micrometres above them, gates made by microwaves from a line inside the chip (no laser for the gates), reading by light. Not to scale: the ion (a single atom). Free: the form of the electrodes, the colours, the light.
import * as B from 'board'; import { ss, cl, lerp, TAU, PI, rng } from 'board';
import * as L from 'film/lib.js'; import { set, show, p2, spr } from 'film/stage.js'; const { THREE, V, C, mesh, RoundedBoxGeometry } = L; export { p2 }; export { chip2 } from '../../Q21/scenes/lab3d.js';
const box = (x, y, z, r = .03) => new RoundedBoxGeometry(x, y, z, 4, r), HY = .95;
const chipB = f => {
  const s = new THREE.Scene(), O = { s, c: L.cam(36, 60) }; s.background = C(0x05060c); s.environment = f.env(.75, [0x86b4ea, 0xffc07a], 0x070a12); s.environmentIntensity = .7; s.fog = new THREE.Fog(0x05060c, 11, 28);
  const gold = new THREE.MeshPhysicalMaterial({ color: 0xffc26a, metalness: 1, roughness: .30, clearcoat: .3 }), sub = new THREE.MeshPhysicalMaterial({ color: 0x141b26, metalness: .3, roughness: .35, clearcoat: .8 });
  mesh(box(11, .35, 7.4, .08), sub, [0, -.30, 0], { to: s }); mesh(new THREE.PlaneGeometry(60, 60).rotateX(-PI / 2), new THREE.MeshPhysicalMaterial({ color: 0x0d1219, metalness: .6, roughness: .42 }), [0, -.5, 0], { to: s, cast: false });
  // long rails along x, and short control electrodes on both sides
  for (const [z, d] of [[-.98, .52], [.98, .52], [0, .34]]) mesh(box(10.4, .13, d), gold, [0, -.06, z], { to: s });
  for (const e of [1, -1]) for (let i = 0; i < 9; i++) mesh(box(1.06, .13, 1.75), gold, [-4.64 + 1.16 * i, -.06, e * 2.26], { to: s });
  // the microwave line inside the chip: a bright strip on each side of the middle rail
  O.mw = new THREE.MeshPhysicalMaterial({ color: 0xffb27a, metalness: .8, roughness: .3, emissive: 0xff7a2c, emissiveIntensity: 0 }); for (const e of [1, -1]) mesh(box(10.4, .11, .16), O.mw, [0, -.05, e * .46], { to: s }); O.mg = spr(s, 0xff8a3c, 0, { depthTest: false }); O.mg.position.set(0, .1, 0); O.mg.scale.set(5.6, 1.9, 1);
  O.rings = [0, 1, 2].map(() => { const m = new THREE.MeshBasicMaterial({ color: 0xff9c4a, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false }), g = mesh(new THREE.TorusGeometry(1, .012, 10, 90).rotateX(PI / 2), m, [0, .1, 0], { to: s, cast: false, rec: false }); g.mm = m; return g; });
  O.im = new THREE.MeshPhysicalMaterial({ color: 0x31424f, emissive: 0x8fd0ff, emissiveIntensity: 1 }); O.ion = mesh(new THREE.SphereGeometry(.075, 48, 32), O.im, [0, HY, 0], { to: s, cast: false }); O.h = spr(s, 0x7fb8ff, .9); O.w = spr(s, 0xffffff, .8); O.pl = L.point(s, 0x7fb8ff, 1.2, [0, HY, 0], 3.2, 1.4);
  O.lb = new L.Ribbon(3, 0x9a6bff, { k: 1, core: .5 }); s.add(O.lb.o); const k = L.sun(s, 0xe4edff, 2.1, [-4, 6.5, 4.5], { sh: 7 }); k.shadow.camera.far = 24; k.shadow.camera.updateProjectionMatrix(); s.add(new THREE.HemisphereLight(0x9fb9e0, 0x2a2018, .55)); L.point(s, 0xffb070, 30, [5, 3, 4], 15, 1.7); L.point(s, 0x6f8cff, 24, [-6, 2, 3], 14, 1.7); return O;
};
// o.v = brightness of the ion, o.p = 0..1 colour from level 0 to level 1, o.drive = microwaves, o.beam = light for the reading
const c0 = C(0x5cc8f0), c1 = C(0xff9fc6), cc = new THREE.Color(), W0 = C(0xffffff), LD = V(.86, 0, .52).normalize();
export const ion = o => { const O = set('ion23', chipB), t = B.T, v = o.v ?? .8, d = o.drive ?? 0, x = .012 * Math.sin(t * 2.3), y = HY + .012 * Math.sin(t * 3.1); cc.copy(c0).lerp(c1, cl(o.p ?? 0)); O.ion.position.set(x, y, 0); O.im.emissive.copy(cc); O.im.emissiveIntensity = .2 + 1.8 * v; O.h.position.set(x, y, 0); O.w.position.set(x, y, 0); O.h.material.color.copy(cc).multiplyScalar(.8 * v); O.h.scale.setScalar(.85); O.w.material.color.copy(W0).multiplyScalar(.75 * v); O.w.scale.setScalar(.24); O.pl.color.copy(cc); O.pl.position.set(x, y, 0); O.pl.intensity = 1.6 * v;
  O.mw.emissiveIntensity = 1.5 * d; O.mg.material.color.set(0xff8a3c).multiplyScalar(.45 * d); O.rings.forEach((g, i) => { const u = (t * .55 + i / 3) % 1; g.scale.set(.25 + 1.1 * u, 1, .25 + 1.1 * u); g.position.y = .12 + .8 * u; g.mm.opacity = .5 * d * Math.sin(PI * u); });
  const b = o.beam ?? 0; O.lb.o.visible = b > .01; O.lb.m.uniforms.k.value = b; O.lb.set(u => { const q = lerp(-8, 8, u); return [x - LD.x * q, y, -LD.z * q, 1]; }, .05, V(...o.cam)); show(O, o, { bloom: .42, ex: o.ex ?? 1.15, sat: 1.08, con: .10, vg: .55 }); };
