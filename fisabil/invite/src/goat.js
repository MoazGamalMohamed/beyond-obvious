// Invitation Short 1 (topology, Lecture 1): a current without a battery, and why a whole number protects it. Every frame is a function of the time alone.
import * as L from '../film/lib.js'; import { goat } from '../film/goat.js'; import { meadow } from '../film/meadow.js'; import { Tube, ropeMat, wound, log } from '../film/rope.js';
import { caption, word, pill, fonts, clamp, lerp, ss, lin, back , breaks} from './cap.js';
breaks({ '11تدور': [7], '9وعلى': [4], '9فكيف': [2] }); import TL from 'timeline';
const { THREE, V, C, PI, TAU, io, n1 } = L, RP = .074; let f, g, cv, Z, R;
const at = (i, q = 0) => { const l = TL.lines[i]; return typeof q === 'string' ? (q === 'e' ? l.e : l.w[+q.slice(1) - 1][0]) : lerp(l.s, l.e, q); };
// ================= meadow =================
function buildMeadow() {
  const D = meadow(f), s = D.s, go = goat(), po = log(RP, 1.22), ro = new Tube(170, 8, ropeMat()), tr = new L.Ribbon(600, 0x35bdf0, { k: 1.5, core: .7 }), c = L.cam(40, 2500); s.add(go, po, ro.o, tr.o); tr.o.visible = false; Z = { D, s, go, po, ro, tr, c };
}
const A0 = -.55;
function place(t, o) {
  const { D, go, po, ro, tr, c } = Z, r = o.r, an = o.an, P = [r * Math.cos(an), -r * Math.sin(an)]; D.wind(t); D.noRods(0); go.position.set(P[0], D.h(...P) - .012, P[1]); go.rotation.set(0, o.h ?? Math.atan2(-Math.sin(an), -Math.cos(an)), 0); go.pose(t, { s: o.s ?? 0, run: ss(1.5, 3.4, Math.abs(o.v ?? 0)), ...(o.pose || {}) }); go.updateMatrixWorld(true);
  const e = V().setFromMatrixPosition(go.ring.matrixWorld), De = Math.hypot(e.x, e.z), rel = Math.atan2(-e.z, e.x), a = rel + TAU * Math.round((an - rel) / TAU), W = wound(170, { R: RP + .016, a0: A0, a, D: De, y0: .58, y1: e.y, pitch: .05, sag: 0, wave: 0, T: t }), th = .0125 * Math.sqrt(clamp(2 / W.len, .45, 1.25)) * 1.5; ro.set(W.P, i => i < W.nw - 4 ? .019 : lerp(.019, th, clamp((i - W.nw + 4) / 6)), i => i < W.nw ? 26 : 26 * 1.6 / Math.max(1, W.len));
  const bp = (x, y, z) => go.body.localToWorld(V(x, y, z)).toArray(), hp = (x, y, z) => go.head.localToWorld(V(x, y, z)).toArray(); D.rods([[[0, 0, 0], [0, 1.22, 0], RP], [bp(0, 0, -.27), bp(0, 0, .24), .205], [bp(0, .1, .36), hp(0, .02, .02), .105], ...[[-.115, .26], [.115, .26], [-.118, -.27], [.118, -.27]].map(([x, z]) => [bp(x, -.1, z), [bp(x, 0, z)[0], go.position.y, bp(x, 0, z)[2]], .055, .034])]); D.sunAt([P[0] * .5, 0, P[1] * .5]);
  tr.o.visible = !!o.trail; if (o.trail) { const [a1, a2] = o.trail; tr.set(i => { const q = lerp(a1, a2, i), x = r * Math.cos(q), z = -r * Math.sin(q); return [x, D.h(x, z) + .13, z, 1.3 * clamp(i * 60) * clamp((1 - i) * 90), 1]; }, .05, c.position); }
}
const mshow = (o = {}) => { const { s, c, D } = Z, sd = V(...D.dir).normalize(), sp = c.position.clone().addScaledVector(sd, 900); f.hasP = false; g.drawImage(f.render(s, c, { fog: D.FOG, bloom: .16, vg: .36, sat: 1.14, con: .2, ex: .95, gr: .01, rays: { p: sp.toArray(), k: .4, c: 0xffc68a, rad: 2.2, far: 300 }, ...o }), 0, 0, 1080, 1920); };
// ================= the cold ring =================
const RR = 1.5, rt = .17, SE = -.95;
function buildRing() {
  const s = new THREE.Scene(), c = L.cam(38, 200); s.background = C(0x07131d); s.fog = new THREE.Fog(0x07131d, 11, 24); s.environment = f.env(1); s.environmentIntensity = .9;
  const met = L.phys(0x9fc4d6, { metalness: .9, roughness: .24, clearcoat: .8 }), ring = new THREE.Mesh(new THREE.TorusGeometry(RR, rt, 40, 200).rotateX(PI / 2), met); s.add(ring);
  const floor = new THREE.Mesh(new THREE.CircleGeometry(30, 80).rotateX(-PI / 2), new THREE.MeshStandardMaterial({ color: 0x12283a, roughness: .5, metalness: .2 })); floor.position.y = -.75; s.add(floor); L.sun(s, 0xcfeaff, 2.2, [3, 8, 4], { sh: 4, ms: 1024 }); L.point(s, 0x35bdf0, 14, [-3, 2, -3]); L.point(s, 0xffb060, 10, [4, 2.5, 2]);
  const el = Array.from({ length: 16 }, () => { const m = new THREE.Mesh(new THREE.SphereGeometry(.075, 20, 14), L.glow(0x6fdcff, 2.4)); s.add(m); return m; });
  const mist = Array.from({ length: 46 }, (_, i) => { const r = L.rng(i + 3), m = new THREE.Sprite(new THREE.SpriteMaterial({ map: L.dotTex(), color: 0xbfe6f5, opacity: .05, transparent: true, depthWrite: false, depthTest: false })); m.userData = { a: r() * TAU, r: 1.1 + r() * 1.5, q: r(), s: .7 + r() * .9 }; s.add(m); return m; });
  const wave = new L.Ribbon(700, 0xffd24a, { k: 1.7, core: .8 }); s.add(wave.o); wave.o.visible = false; wave.o.frustumCulled = false; const gapm = new THREE.Mesh(new THREE.SphereGeometry(.1, 20, 14), L.glow(0xff4a3a, 3)); s.add(gapm); const hot = new THREE.Mesh(new THREE.SphereGeometry(rt * 1.07, 30, 20), L.glow(0xff7a2a, 2.2, { opacity: .8 })); hot.scale.set(1, 1, 1.7); s.add(hot);
  // the battery that is not needed
  const bat = new THREE.Group(); L.mesh(new THREE.CylinderGeometry(.24, .24, .8, 40), L.phys(0x2f8f4e, { roughness: .35 }), [0, 0, 0], { to: bat }); L.mesh(new THREE.CylinderGeometry(.245, .245, .2, 40), L.phys(0xf0b83a, { metalness: .6, roughness: .3 }), [0, .31, 0], { to: bat }); L.mesh(new THREE.CylinderGeometry(.09, .09, .09, 30), L.phys(0xd8dee2, { metalness: 1, roughness: .2 }), [0, .445, 0], { to: bat }); s.add(bat);
  // the magnet of a scanner around the ring
  const mri = new THREE.Group(), wh = L.phys(0xeef4f7, { roughness: .32 }), prof = [[.98, -.75], [1.06, -.9], [1.9, -.95], [2.06, -.8], [2.06, .8], [1.9, .95], [1.06, .9], [.98, .75], [.98, -.75]].map(p => new THREE.Vector2(...p)); L.mesh(new THREE.LatheGeometry(prof, 90).rotateX(PI / 2), wh, null, { to: mri }); L.mesh(new L.RoundedBoxGeometry(.8, .14, 3.2, 5, .06), L.phys(0x3f6f86), [0, -.45, 1.5], { to: mri }); L.mesh(new L.RoundedBoxGeometry(.74, .1, 3.0, 5, .05), L.phys(0xf6fafc), [0, -.34, 1.5], { to: mri }); L.mesh(new L.RoundedBoxGeometry(.5, 1.5, .5, 5, .06), wh, [0, -1.25, 2.6], { to: mri }); L.mesh(new L.RoundedBoxGeometry(3, .5, 1.5, 5, .1), wh, [0, -2.0, 0], { to: mri }); const coil = new L.Ribbon(300, 0x6fdcff, { k: 1.8, core: .8 }); mri.add(coil.o); coil.o.frustumCulled = false; mri.visible = false; s.add(mri);
  R = { s, c, ring, el, mist, wave, gapm, hot, bat, mri, coil, floor };
}
// o: cam, to, sp = speed of the current, wv = {n, u}: wave with n turns drawn over the share u, hot, bat, mri
function ringShow(t, o) {
  const { s, c, el, mist, wave, gapm, hot, bat, mri, floor, ring, coil } = R, I = o.I ?? 1, to = o.to ?? [0, 0, 0], zk = o.mri ? 1.28 : 1.62 * (o.zk ?? 1); L.aim(c, o.cam.map((v, i) => to[i] + (v - to[i]) * zk), to, 0, .012, t); c.fov = o.fov ?? 38;
  const M = !!o.mri; ring.visible = floor.visible = !M; mri.visible = M; s.background = C(M ? 0x123244 : 0x07131d);
  el.forEach((m, i) => { const a = i / 16 * TAU + t * 1.5; m.visible = !M; m.position.set(RR * Math.cos(a), rt + .07, -RR * Math.sin(a)); m.scale.setScalar(I * (o.el ?? 1)); });
  mist.forEach(m => { const d = m.userData, u = (d.q + t * .09) % 1, a = d.a + t * .05; m.visible = !M; m.position.set(d.r * Math.cos(a), -.05 - .6 * u, d.r * Math.sin(a)); m.scale.setScalar(d.s * (1 + u)); m.material.opacity = .09 * Math.sin(PI * u); });
  const wv = o.wv; wave.o.visible = !!wv && !M; gapm.visible = false; if (wv) { const H = .40, y = a => .62 + H * Math.cos(wv.n * a), q = i => { const a = i * TAU * wv.u, b = a + SE; return [RR * Math.cos(b), y(a), -RR * Math.sin(b), 1.25 * clamp(i * 200), 1]; }; wave.o.material.uniforms.c && wave.o.material.uniforms.c.value.copy(C(wv.c ?? 0xffd24a)); wave.set(q, .055, c.position); if (wv.u > 0 && wv.u < 1) { const e = q(1); gapm.visible = true; gapm.position.set(e[0], e[1], e[2]); gapm.material.color.copy(C(0xffe9a0)).multiplyScalar(2); } }
  hot.visible = (o.hot ?? 0) > 0 && !M; if (hot.visible) { const a = -1.15; hot.position.set(RR * Math.cos(a), 0, -RR * Math.sin(a)); hot.rotation.y = a; hot.material.opacity = .85 * o.hot; hot.material.color.copy(C(0xff6a1a)).multiplyScalar(1 + 1.6 * o.hot * (1 + .15 * Math.sin(t * 13))); }
  bat.visible = (o.bat ?? 0) > 0; if (bat.visible) { bat.position.set(...(o.bp ?? [0, 0, 0])); bat.rotation.set(.25, t * .8, .35); bat.scale.setScalar(o.bat); }
  if (M) { coil.set(i => { const a = i * TAU; return [1.5 * Math.cos(a), 1.5 * Math.sin(a), 1.0, .8 + .8 * Math.max(0, Math.sin(a * 3 - t * 7)), 1]; }, .06, mri.worldToLocal(c.position.clone())); }
  f.hasP = false; g.drawImage(f.render(s, c, { bloom: .34, vg: .5, sat: 1.1, con: .16, ex: 1.05, gr: .01 }), 0, 0, 1080, 1920);
  const p = V(0, 0, 0); return v => { p.set(...v).project(c); return [(p.x * .5 + .5) * 1080, (.5 - p.y * .5) * 1920]; };
}
const shade = (y0, y1, a = .55) => { const G = g.createLinearGradient(0, y0, 0, y1); G.addColorStop(0, `rgba(5,14,24,${a})`); G.addColorStop(1, 'rgba(5,14,24,0)'); g.fillStyle = G; g.fillRect(0, Math.min(y0, y1), 1080, Math.abs(y1 - y0)); };
const cross = (x, y, r, k) => { if (k <= 0) return; g.save(); g.strokeStyle = '#ff4d3d'; g.lineCap = 'round'; g.lineWidth = 30; g.beginPath(); const a = clamp(k * 2), b = clamp(k * 2 - 1); g.moveTo(x - r, y - r); g.lineTo(x - r + 2 * r * a, y - r + 2 * r * a); if (b > 0) { g.moveTo(x + r, y - r); g.lineTo(x + r - 2 * r * b, y - r + 2 * r * b); } g.stroke(); g.restore(); };
// ================= shots =================
const S = [];
const shot = (a, fn) => S.push([a, fn]);
shot(() => 0, t => {                                                     // 101 the current without a battery: first picture = ring, battery crossed out, big words
  const e = at(102) - .1, k = lin(0, e, t), q = ss(at(101, 'w6') - .1, at(101, 'w6') + .5, t); const p = ringShow(t, { cam: [1.5 - 2.6 * k, 2.9 - .5 * k, 5.9 - .9 * k], to: [0, .15, 0], bat: 1.5, bp: [5 * q * q, .15 - .6 * q, 1.5 * q] });
  if (q < .05) cross(...p([0, .15, 0]), 130, 1); shade(0, 640); word(g, 'تيار بلا بطارية', 540, 330, 168, { c: '#ffd24a' }); word(g, 'لا يتوقف!', 540, 540, 150, { k: back(lin(at(101, 'w6') - .1, at(101, 'w6') + .3, t)) });
});
shot(() => at(102) - .1, t => {                                          // 102 more than a hundred thousand years
  const a = at(102), e = at(103), k = lin(a, e, t), u = io(lin(a + .2, at(102, 'w8') + .35, t)); ringShow(t, { cam: [.6 * Math.sin(k), 4.2 - 1.3 * k, 3.9 + .8 * k], to: [0, .2, 0] }); shade(0, 640); word(g, Math.round(100000 * Math.pow(u, 3)).toLocaleString('en-US'), 540, 330, 220, { c: '#ffd24a', font: '"BL"', w: 800, ltr: 1, k: u >= 1 ? 1 + .1 * Math.exp(-(t - at(102, 'w8') - .35) * 6) : 1 }); word(g, 'سنة', 540, 530, 140);
});
shot(() => at(103) - .12, t => {                                         // 103 what protects it? the goat knows
  const a = at(103), e = at(104), k = lin(a, e, t), m = at(103, 'w5'); if (t < m - .1) { ringShow(t, { cam: [-1.9 + .6 * k, 1.7, 4.9 - .5 * k], to: [0, .25, 0] }); shade(0, 600); word(g, 'ما الذي يحميه؟', 540, 360, 160, { k: back(lin(a - .05, a + .3, t)) }); return; }
  const q = lin(m - .1, e, t); place(t, { r: 1.7, an: A0, h: .15, pose: { chew: 1, yaw: -.1 + .15 * Math.sin(t), pitch: .02, open: 1.1, ear: .6, sq: .2 } }); const P = Z.go.position; L.aim(Z.c, [P.x + .28 + .1 * q, 1.02, P.z + 2.25 - .55 * q], [P.x + .05, .86, P.z], 0, .008, t); Z.c.fov = 36; mshow({ dof: { f: 1.9, a: 7, m: 10 } });
});
const AN = t => { const a = at(104) + .1, b = at(104, 'w7') + .25; return A0 + TAU * io(lin(a, b, t)) + 0; };
shot(() => at(104) - .12, t => {                                         // 104 once round the pole and home
  const r = 1.7, an = AN(t), v = (AN(t + .02) - AN(t - .02)) / .04 * r, a = at(104), e = at(105), k = io(lin(a, at(104, 'w8'), t)), st = Math.abs(v) < .35; place(t, { r, an, s: (an - A0) * r, v, trail: [A0, Math.max(A0 + .02, an)], pose: { yaw: st ? .5 : 0, chew: st ? 1 : 0, sq: .4 } }); L.aim(Z.c, [1.6 - 1.3 * k, 3.1 + .5 * k, 9.9 - .6 * k], [0, 1.0, 0], 0, .01, t); Z.c.fov = 46; mshow();
  const q = back(lin(at(104, 'w8') - .1, at(104, 'w8') + .3, t)); shade(0, 620, .6 * clamp(q)); word(g, 'كم مرة التف الحبل؟', 540, 350, 138, { c: '#ffd24a', k: q });
});
const N5 = t => { const w2 = at(105, 'w3'), w3 = at(105, 'w5'), wh = at(105, 'w8'); return 1 + io(lin(w2 - .75, w2 + .1, t)) + io(lin(w3 - .75, w3 + .15, t)) - 1.5 * io(lin(wh - 1.3, wh + .05, t)); };
shot(() => at(105) - .1, t => {                                          // 105 one, two, three, never one and a half
  const r = 1.7, n = N5(t), an = A0 + TAU * n, v = (N5(t + .02) - N5(t - .02)) / .04 * TAU * r, st = Math.abs(v) < .4, w = [at(105), at(105, 'w3'), at(105, 'w5')], wh = at(105, 'w8'), k = lin(at(105), at(106), t); place(t, { r, an, s: (an - A0) * r, v: clamp(v, -5, 5), pose: { yaw: st ? .5 : 0, chew: st ? 1 : 0, sq: .5 } }); L.aim(Z.c, [.3 - .9 * k, 3.6 - .5 * k, 9.3 - .5 * k], [0, 1.0, 0], 0, .008, t); Z.c.fov = 46; mshow();
  shade(0, 640, .6); const h = t > wh - .25; ['1', '2', '3'].forEach((s, i) => { const q = back(lin(w[i] - .05, w[i] + .25, t)), on = !h && (i === 2 || t < w[i + 1] - .05); word(g, s, 800 - 260 * i, 330, 230, { font: '"BL"', w: 800, ltr: 1, k: q * (h ? .0 : 1), c: on ? '#ffd24a' : '#fff' }); }); if (h) { word(g, '1.5', 540, 340, 270, { font: '"BL"', w: 800, ltr: 1, k: back(lin(wh - .25, wh + .1, t)) }); cross(540, 335, 150, lin(wh + .35, wh + .85, t)); }
});
shot(() => at(106) - .12, t => {                                         // 106 one wave in the cold metal
  const a = at(106), e = at(107), k = lin(a, e, t), w = at(106, 'w5'); ringShow(t, { cam: [-1.2 + 1.0 * k, 2.5 + .3 * k, 5.6 - .5 * k], to: [0, .35, 0], el: 1 - .55 * ss(w, w + 1, t), wv: t > w ? { n: 2, u: io(lin(w, w + 1.5, t)) } : null }); shade(0, 620); word(g, 'موصل فائق', 540, 320, 150, { k: back(lin(a + .1, a + .5, t)) }); word(g, 'superconductor', 540, 470, 76, { font: '"BL"', w: 700, ltr: 1, c: '#9fe3ff', a: ss(a + .3, a + .7, t) });
});
shot(() => at(107) - .1, t => {                                          // 107 a wave of one and a half turns does not fit itself
  const a = at(107), w = at(107, 'w7'), b = at(107, 'w9'), e = at(108), u = io(lin(a, w + .5, t)), n = 1.5 + .5 * io(lin(b - .1, b + .6, t)), ok = t > b + .5, br = u >= 1 && !ok, p = ringShow(t, { cam: [1.0 - .1 * u, 2.7, 5.0], to: [0, .4, 0], el: .45, wv: { n, u: Math.max(.002, u), c: ok ? 0x7fe89a : 0xffd24a } }), x = RR * Math.cos(SE), z = -RR * Math.sin(SE), q = p([x, .62, z]);
  if (u >= 1 && !ok) { g.save(); g.strokeStyle = '#ff4d3d'; g.lineWidth = 14; g.beginPath(); g.ellipse(q[0], q[1], 74, 150, 0, 0, TAU * lin(w + .5, w + .8, t)); g.stroke(); g.restore(); } shade(0, 600); const s = ok ? 'تطابقت!' : br ? 'لا تطابق نفسها' : 'كم لفة؟'; word(g, s, 540, 350, 150, { c: ok ? '#8ff0a8' : br ? '#ff7a68' : '#fff', k: ok ? back(lin(b + .5, b + .8, t)) : 1 });
});
shot(() => at(108) - .08, t => {                                         // 108 so the number of turns is whole
  const a = at(108), w = at(108, 'w8'), k = lin(a, at(109), t), n = t < lerp(a, w, .5) ? 2 : t < w ? 3 : 2; ringShow(t, { cam: [.9 - 1.3 * k, 2.7 + .3 * k, 5.0], to: [0, .4, 0], el: .45, wv: { n, u: 1, c: 0x7fe89a } }); shade(0, 660); word(g, String(n), 540, 300, 300, { font: '"BL"', w: 800, ltr: 1, c: '#ffd24a' }); word(g, 'عدد صحيح', 540, 530, 140, { k: back(lin(w - .1, w + .3, t)) });
});
shot(() => at(109) - .1, t => {                                          // 109 it cannot go down a little
  const a = at(109), w = at(109, 'w9'), e = at(110), d = w => .30 * Math.exp(-(((t - w) / .28) ** 2)), nn = 2 - d(w + .25) - d(w + .95) - .25 * d(at(109, 'w6')), br = nn < 1.985, k = lin(a, e, t); ringShow(t, { cam: [-.4 - .8 * k, 2.4, 4.9 - .4 * k], to: [0, .4, 0], el: .45, wv: { n: nn, u: 1, c: br ? 0xff6a55 : 0x7fe89a } }); shade(0, 660); const sh = br ? 10 * Math.sin(t * 70) : 0; word(g, br ? nn.toFixed(1) : '2', 540 + sh, 300, 280, { font: '"BL"', w: 800, ltr: 1, c: br ? '#ff7a68' : '#ffd24a' }); word(g, 'لا ينقص قليلًا', 540, 530, 140, { k: back(lin(w + .5, w + .9, t)) });
});
shot(() => at(110) - .1, t => {                                          // 110 jump or stay: it stays
  const a = at(110), j = at(110, 'w3'), s = at(110, 'w5'), w = at(110, 'w7'), k = lin(a, at(111), t), n = t > j && t < s - .1 ? 1 : 2; ringShow(t, { cam: [.9 * k, 3.1 - .9 * k, 4.7 + .3 * k], to: [0, .3, 0], el: .5 + .6 * ss(w - .2, w + .3, t), wv: t < w ? { n, u: 1, c: n === 1 ? 0xffab5e : 0x7fe89a } : null }); shade(0, 660);
  const y = 300 - (t > j ? 90 * Math.sin(PI * lin(j, j + .35, t)) : 0); word(g, String(n), 540, y, 290, { font: '"BL"', w: 800, ltr: 1, c: n === 1 ? '#ffab5e' : '#ffd24a' }); word(g, 'يبقى التيار', 540, 530, 150, { c: '#9fe3ff', k: back(lin(w - .1, w + .3, t)) });
});
shot(() => at(111) - .12, t => {                                         // 111 the scanner in the hospital
  const k = lin(at(111), at(112), t); ringShow(t, { mri: 1, cam: [3.9 - 1.3 * k, 1.5 - .2 * k, 8.3 - .7 * k], to: [0, -.35, .3], fov: 40 }); shade(0, 600, .5); word(g, 'في المستشفى', 540, 340, 160, { k: back(lin(at(111, 'w5') - .1, at(111, 'w5') + .3, t)) });
});
shot(() => at(112) - .1, t => {                                          // 112 the invitation: the trick is in the lecture; the last picture leads back to the first
  const a = at(112), w = at(112, 'w4'), k = lin(a, TL.dur, t); ringShow(t, { cam: [1.9 - .4 * k, 2.3 + .6 * k, 4.9 + 1.0 * k], to: [0, .1, 0], hot: ss(a + .1, a + .9, t) * (.75 + .25 * Math.sin(t * 5)) }); shade(0, 700, .75); word(g, 'كيف نوقفه؟', 540, 300, 170, { c: '#ffb36a', k: back(lin(a, a + .35, t)) * (1) }); pill(g, 'المحاضرة 1: المادة الطوبولوجية', 540, 500, 62, { k: back(lin(w, w + .4, t)) });
});
export async function init(sc = 1, fb) { await fonts(fb); cv = document.getElementById('c'); cv.width = 1080 * sc; cv.height = 1920 * sc; g = cv.getContext('2d'); g.setTransform(sc, 0, 0, sc, 0, 0); f = new L.Film(sc); buildRing(); buildMeadow(); return TL.dur; }
export function frame(t, ql = .93) { let k = 0; S.forEach((x, i) => { if (t >= x[0]()) k = i; }); g.globalAlpha = 1; S[k][1](t); const ls = Object.values(TL.lines), l = ls.find((l, i) => t >= l.s - .08 && t < (ls[i + 1] ? Math.min(ls[i + 1].s - .08, l.e + .5) : TL.dur)); if (l) { const G = g.createLinearGradient(0, 1180, 0, 1920); G.addColorStop(0, 'rgba(5,14,24,0)'); G.addColorStop(.35, 'rgba(5,14,24,.5)'); G.addColorStop(1, 'rgba(5,14,24,.6)'); g.fillStyle = G; g.fillRect(0, 1180, 1080, 740); caption(g, l, t); } return cv.toDataURL('image/jpeg', ql); }
