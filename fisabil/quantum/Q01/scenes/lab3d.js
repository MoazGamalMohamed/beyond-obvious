// lab3d.js: the film scenes of Lecture 1. A dark optics laboratory (an artist's picture, not a copy of the room in Orsay): one photon at a time, a splitter with two detectors
// (lines 001-008), then the interferometer (009-014). All plates and mirrors stand at 45 degrees and are parallel, as the law of reflection asks.
// Names as on the board: path 0 = along the front, path 1 = along the back, exit 0 = far side of the second splitter, exit 1 = its right side.
import * as B from 'board'; import { K, M, A, put, at, on, ss, lin, io, cl, lerp, TAU, PI, rng, num, rrect, line, alpha } from 'board';
import * as L from 'film/lib.js'; const { THREE, V, C, mesh, phys, glow, RoundedBoxGeometry } = L;
import { A0, A1, PH } from './kit.js';
let Z = null; const Y = .30, w = (id, n) => at(id, 'w' + n), std = (c, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: .6, ...o });
export const over = f => { const g = B.g; g.save(); g.shadowColor = 'rgba(2,6,10,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
const tex = (wd, h, f) => { const c = document.createElement('canvas'); c.width = wd; c.height = h; f(c.getContext('2d')); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
// places on the table [x, z]
export const P = { S: [-1.78, .62], B1: [-.92, .62], M1: [.92, .62], M2: [-.92, -.62], B2: [.92, -.62], D0: [.92, -1.28], D1: [1.70, -.62], E1: [.05, .62], E0: [-.92, -.12] };
const seg = (a, b) => Math.hypot(b[0] - a[0], b[1] - a[1]);
export const way = (pts, u) => { const Q = pts.map(k => P[k]); let T = 0; const d = Q.slice(1).map((q, i) => { const l = seg(Q[i], q); T += l; return l; }); let e = cl(u) * T; for (let i = 0; i < d.length; i++) { if (e <= d[i] || i === d.length - 1) { const k = cl(e / d[i]); return [lerp(Q[i][0], Q[i + 1][0], k), lerp(Q[i][1], Q[i + 1][1], k)]; } e -= d[i]; } };
const N45 = PI / 4;

function build() {
  const sc = B.g.getTransform().a, f = new L.Film(sc), s = new THREE.Scene(), O = { sc, f, s, c: L.cam(36, 60) }; s.background = C(0x03060a); s.environment = f.env(.55, [0x7fc4ff, 0xffc48a], 0x04080d); s.environmentIntensity = .42;
  const steel = new THREE.MeshPhysicalMaterial({ color: 0xa9b6bf, metalness: 1, roughness: .28 }), black = phys(0x14191e, { roughness: .42, clearcoat: .35 }), brass = new THREE.MeshPhysicalMaterial({ color: 0xd9a95a, metalness: 1, roughness: .3 });
  // the table with its grid of threaded holes
  const top = tex(2048, 1365, x => { x.fillStyle = '#1b2127'; x.fillRect(0, 0, 2048, 1365); for (let i = 0; i < 48; i++) for (let j = 0; j < 32; j++) { const X = 21 + i * 42.7, Yy = 21 + j * 42.7; x.fillStyle = '#05080a'; x.beginPath(); x.arc(X, Yy, 6.2, 0, TAU); x.fill(); x.strokeStyle = '#46525b'; x.lineWidth = 1.6; x.beginPath(); x.arc(X, Yy, 7.4, .3, 2.6); x.stroke(); } });
  mesh(new RoundedBoxGeometry(4.8, .12, 3.2, 4, .03), black, [0, -.061, 0], { to: s }); mesh(new THREE.PlaneGeometry(4.74, 3.14).rotateX(-PI / 2), new THREE.MeshPhysicalMaterial({ map: top, roughness: .46, metalness: .55, clearcoat: .15 }), [0, .001, 0], { to: s, cast: false });
  mesh(new THREE.PlaneGeometry(30, 30).rotateX(-PI / 2), std(0x0b1014, { roughness: .75 }), [0, -1.0, 0], { to: s, cast: false });
  // the back of the room: racks with small lamps, a green trace
  const r = rng(11), rack = (x, z, h) => { mesh(new RoundedBoxGeometry(.95, h, .6, 3, .02), std(0x141b21, { roughness: .5 }), [x, h / 2 - 1, z], { to: s }); for (let i = 0; i < Math.floor(h / .24) - 1; i++) { mesh(new THREE.BoxGeometry(.86, .19, .02), std(0x222c34, { roughness: .45, metalness: .3 }), [x, -.78 + i * .24, z + .31], { to: s, cast: false }); for (let j = 0; j < 7; j++) if (r() < .55) mesh(new THREE.SphereGeometry(.009, 8, 6), glow([0x59e08a, 0xffb347, 0x5cc8ea, 0xff5a4a][Math.floor(r() * 4)], 2.6), [x - .36 + j * .1 + r() * .02, -.78 + i * .24 + (r() - .5) * .08, z + .325], { to: s, cast: false, rec: false }); } };
  rack(-3.1, -3.3, 2.9); rack(-2.05, -3.45, 2.6); rack(1.9, -3.4, 2.9); rack(2.95, -3.2, 2.4); mesh(new THREE.PlaneGeometry(24, 9), std(0x0d151b, { roughness: .95 }), [0, 2, -4.3], { to: s, cast: false });
  const scope = tex(512, 340, x => { x.fillStyle = '#03130c'; x.fillRect(0, 0, 512, 340); x.strokeStyle = 'rgba(90,230,150,.22)'; x.lineWidth = 1.5; for (let i = 0; i <= 10; i++) { x.beginPath(); x.moveTo(i * 51, 0); x.lineTo(i * 51, 340); x.moveTo(0, i * 42); x.lineTo(512, i * 42); x.stroke(); } x.strokeStyle = '#8dffb8'; x.lineWidth = 5; x.beginPath(); for (let i = 0; i <= 256; i++) { const p = [40, 118, 190, 231].reduce((a, q) => a + Math.exp(-((i - q) ** 2) / 7), 0); x.lineTo(i * 2, 280 - 200 * p); } x.stroke(); }); mesh(new RoundedBoxGeometry(.8, .56, .4, 3, .02), std(0x2a343c), [.1, .16, -3.1], { to: s }); mesh(new THREE.PlaneGeometry(.62, .41), new THREE.MeshBasicMaterial({ map: scope, color: new THREE.Color(1.5, 1.5, 1.5) }), [.1, .16, -2.895], { to: s, cast: false }); mesh(new RoundedBoxGeometry(2.2, .06, .8, 2, .01), std(0x1a2228), [.1, -.15, -3.2], { to: s });
  // posts and holders
  const post = (g, h = Y) => { mesh(new THREE.CylinderGeometry(.021, .021, h, 20), steel, [0, h / 2 - Y, 0], { to: g }); mesh(new THREE.CylinderGeometry(.062, .068, .035, 28), black, [0, .018 - Y, 0], { to: g }); mesh(new THREE.CylinderGeometry(.033, .033, .11, 20), black, [0, .09 - Y, 0], { to: g }); };
  const plate = (k, glass) => { const g = new THREE.Group(); s.add(g); g.position.set(P[k][0], Y, P[k][1]); const h = new THREE.Group(); g.add(h); h.rotation.y = N45; post(g, Y - .13); mesh(new THREE.TorusGeometry(.140, .020, 16, 56), black, null, { to: h });
    if (glass) { mesh(new THREE.CylinderGeometry(.134, .134, .012, 56).rotateX(PI / 2), new THREE.MeshPhysicalMaterial({ color: 0x8fdcf2, transparent: true, opacity: .30, roughness: .03, metalness: .25, envMapIntensity: 2.4, side: THREE.DoubleSide, depthWrite: false }), null, { to: h, cast: false }); mesh(new THREE.TorusGeometry(.128, .0045, 10, 64), glow(0x6fd6f2, 1.5), [0, 0, .006], { to: h, cast: false }); }
    else { mesh(new THREE.CylinderGeometry(.134, .134, .03, 56).rotateX(PI / 2), black, [0, 0, 0], { to: h }); mesh(new THREE.CircleGeometry(.13, 56), new THREE.MeshPhysicalMaterial({ color: 0xe9f1f6, metalness: 1, roughness: .05, envMapIntensity: 1.7, side: THREE.DoubleSide }), [0, 0, -.0165], { to: h, cast: false }); h.children[h.children.length - 1].rotation.y = PI; mesh(new THREE.CylinderGeometry(.013, .013, .09, 14).rotateX(PI / 2), brass, [.09, .09, .05], { to: h }); mesh(new THREE.CylinderGeometry(.013, .013, .09, 14).rotateX(PI / 2), brass, [-.09, -.09, .05], { to: h }); }
    return g; };
  O.B1 = plate('B1', 1); O.B2 = plate('B2', 1); O.M1 = plate('M1', 0); O.M2 = plate('M2', 0); O.M2.children[0].rotation.y += PI;   // its silver side looks to the front
  // the mirror of path 1 sits on a stage that a crystal pushes
  mesh(new RoundedBoxGeometry(.30, .045, .30, 3, .01), steel, [0, .03 - Y, 0], { to: O.M2 }); O.pz = mesh(new RoundedBoxGeometry(.10, .07, .12, 2, .008), phys(0xd8a53a, { roughness: .4 }), [-.21, .05 - Y, 0], { to: O.M2 });
  // detectors: a tube with a dark window; a ring of light shows a click
  const det = (dir) => { const g = new THREE.Group(); s.add(g); post(g, Y - .09); const h = new THREE.Group(); g.add(h); h.rotation.y = dir; mesh(new THREE.CylinderGeometry(.092, .092, .332, 44).rotateX(PI / 2), black, [0, 0, .17], { to: h }); mesh(new THREE.CylinderGeometry(.099, .099, .04, 44).rotateX(PI / 2), steel, [0, 0, .02], { to: h }); mesh(new THREE.CylinderGeometry(.099, .099, .03, 44).rotateX(PI / 2), steel, [0, 0, .325], { to: h }); mesh(new THREE.CircleGeometry(.066, 40).rotateY(PI), phys(0x20104a, { roughness: .08, clearcoat: 1 }), [0, 0, -.002], { to: h, cast: false });
    const m = glow(0x7dff9c, .12), rg = mesh(new THREE.TorusGeometry(.080, .0095, 14, 56), m, [0, 0, -.006], { to: h, cast: false, rec: false }), lp = L.point(s, 0x86ffa2, 0, [0, 0, 0], 1.4, 1.8); g.lp = lp; g.m = m; g.hh = h; g.dir = dir; return g; };
  O.Dx = det(PI / 2); O.Dz = det(PI);                                             // Dx looks back along +x, Dz along -z
  // the source: a small vacuum chamber with a glowing cloud
  const src = new THREE.Group(); s.add(src); src.position.set(P.S[0] - .18, Y, P.S[1]); mesh(new RoundedBoxGeometry(.42, .42, .42, 4, .03), new THREE.MeshPhysicalMaterial({ color: 0x8a97a1, metalness: 1, roughness: .34 }), null, { to: src }); mesh(new RoundedBoxGeometry(.3, Y - .2, .3, 3, .02), black, [0, -Y + (Y - .2) / 2, 0], { to: src }); for (const [x, z, ry] of [[0, .212, 0], [.212, 0, PI / 2]]) { const q = mesh(new THREE.TorusGeometry(.105, .024, 14, 44), steel, [x, 0, z], { to: src }); q.rotation.y = ry; const wn = mesh(new THREE.CircleGeometry(.096, 40), glow(0xff9a3c, 1.0), [x * 1.004, 0, z * 1.004], { to: src, cast: false, rec: false }); wn.rotation.y = ry; O['win' + (x ? 1 : 0)] = wn; } O.sl = L.point(s, 0xffa04a, .55, [P.S[0] + .1, Y + .1, P.S[1] + .35], 1.8, 1.8);
  // the screen that shuts a path
  const bl = O.block = new THREE.Group(); s.add(bl); mesh(new RoundedBoxGeometry(.30, .30, .022, 3, .008), phys(0xc4402f, { roughness: .5 }), null, { to: bl }); post(bl, Y - .14); 
  // thin light of dust along the paths
  const strip = (a, b, c, k) => { const p = P[a], q = P[b], l = seg(p, q), m = new THREE.MeshBasicMaterial({ color: C(c), transparent: true, opacity: k, blending: THREE.AdditiveBlending, depthWrite: false }), o = mesh(new THREE.CylinderGeometry(.0034, .0034, l, 10), m, [(p[0] + q[0]) / 2, Y, (p[1] + q[1]) / 2], { to: s, cast: false, rec: false }); if (p[1] === q[1]) o.rotation.z = PI / 2; else o.rotation.x = PI / 2; return m; };
  O.st = { in: [strip('S', 'B1', PH, 0)], a0: [strip('B1', 'M1', A0, 0), strip('M1', 'B2', A0, 0)], a1: [strip('B1', 'M2', A1, 0), strip('M2', 'B2', A1, 0)], o0: [strip('B2', 'D0', PH, 0)], o1: [strip('B2', 'D1', PH, 0)], e1: [strip('B1', 'E1', PH, 0)], e0: [strip('B1', 'E0', PH, 0)] };
  // photons: bright grains with a short tail
  O.ph = Array.from({ length: 8 }, () => { const g = new THREE.Group(); s.add(g); g.sp = Array.from({ length: 12 }, (_, i) => { const m = new THREE.SpriteMaterial({ map: L.dotTex(), color: C(i ? 0xffc63a : 0xfff3c4).multiplyScalar(i ? 1.1 : 3.2), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }), q = new THREE.Sprite(m); g.add(q); return q; }); return g; }); O.pl = [0, 1].map(() => L.point(s, 0xffc85a, 0, [0, Y, 0], 1.6, 1.7));
  // room light: a cold window high behind, a weak warm one in front
  const k1 = L.sun(s, 0x86b4e6, 1.05, [-3.2, 4.6, -3.4], { sh: 3.2, t: [0, 0, 0] }); k1.shadow.camera.far = 16; k1.shadow.camera.updateProjectionMatrix(); s.add(new THREE.HemisphereLight(0x5a86ac, 0x1a1510, .55)); L.point(s, 0xffb67a, 1.4, [2.6, 1.9, 2.4], 7, 1.7);
  const du = L.cloud(260, .0032, { k: .40 }), dp = du.geometry.attributes.position.array; for (let i = 0; i < 260; i++) dp.set([(r() - .5) * 4.4, .05 + r() * 1.0, (r() - .5) * 3.2], i * 3); s.add(du); O.du = du;
  Z = O;
}
// o: two (0..1: the second splitter and the mirrors are there), block (0..1), push (shift of the mirror of path 1), photons [{w, u, a, k, d, from}] (from = where the tail may begin), c0 c1 = click light of exit 0 / 1 (first experiment: back / front detector), arms = light of dust, cam, look, fov
export function shot(o) {
  if (!Z || Z.sc !== B.g.getTransform().a) build(); const { s, c, f } = Z, t = B.T, m = io(o.two ?? 0), lift = (1 - m) * 1.7;
  for (const k of ['B2', 'M1', 'M2']) { Z[k].position.y = Y + lift; Z[k].visible = m > .002; } Z.M2.position.x = P.M2[0] - (o.push ?? 0); Z.M2.position.z = P.M2[1];
  const hop = Math.sin(PI * m) * .35, dx = [lerp(P.E1[0], P.D1[0], m), lerp(P.E1[1], P.D1[1], m)], dz = [lerp(P.E0[0], P.D0[0], m), lerp(P.E0[1], P.D0[1], m)];
  [[Z.Dx, dx, o.c1 ?? 0], [Z.Dz, dz, o.c0 ?? 0]].forEach(([g, p, l]) => { g.position.set(p[0], Y + hop, p[1]); g.m.color.copy(C(0x7dff9c)).multiplyScalar(.10 + 3.6 * l); g.lp.position.set(p[0] + (g === Z.Dx ? -.12 : 0), Y + hop, p[1] + (g === Z.Dz ? .12 : 0)); g.lp.intensity = .9 * l; });
  const b = o.block ?? 0; Z.block.visible = b > 0; Z.block.position.set(-.92, Y + (1 - io(b)) * 1.3, -.02);
  const a = o.arms ?? .35, S = (k, v) => Z.st[k].forEach(q => { q.opacity = v; }); S('in', a); S('a0', a * m * .9); S('a1', a * m * .9 * (b > .9 ? .12 : 1)); S('o0', a * m * (o.o0 ?? 1)); S('o1', a * m * (o.o1 ?? 0)); S('e1', a * (1 - m)); S('e0', a * (1 - m));
  const lit = []; Z.ph.forEach((g, i) => { const p = (o.photons || [])[i]; g.visible = !!p && p.u > 0 && p.u < 1; if (!g.visible) return; const k = p.k ?? 1, al = p.a ?? 1; g.sp.forEach((q, j) => { const u = p.u - j * (p.d ?? .008); q.visible = u > (p.from ?? 0); if (!q.visible) return; const [x, z] = way(p.w, u); q.position.set(x, Y, z); q.scale.setScalar(k * (j ? .15 * (1 - j / 13) : .085)); q.material.opacity = al * (j ? .30 * (1 - j / 12) : 1); }); if (al > .2 && lit.length < 2) lit.push([...way(p.w, p.u), al]); });
  Z.pl.forEach((l, i) => { const q = lit[i]; l.intensity = q ? .75 * Math.min(1, 1.3 * q[2]) : 0; if (q) l.position.set(q[0], Y + .05, q[1]); }); const br = 1 + .12 * Math.sin(t * 7.3) + .08 * Math.sin(t * 11.9); Z.win0.material.color.copy(C(0xff8a2c)).multiplyScalar(1.25 * br); Z.win1.material.color.copy(C(0xff8a2c)).multiplyScalar(1.25 * br); Z.sl.intensity = .55 * br; Z.du.position.x = .05 * Math.sin(t * .13);
  L.aim(c, o.cam, o.look, 0, o.sh ?? .004, t); c.fov = o.fov ?? 38; f.hasP = false; const im = f.render(s, c, { bloom: .42, ex: o.ex ?? 1.75, gr: .012, sat: 1.08, con: .14, vg: .55, dof: o.dof }); B.g.drawImage(im, 0, 0, 1920, 1080);
}
export const mix3 = (a, b, k) => a.map((v, i) => lerp(v, b[i], k));
export const cap = (a, m, x, y, z, o = {}) => { if (a > 0) over(() => put(m, x, y, z, { ...o, p: 1, a })); };
export const f1 = (id, n, d = .6, off = 0) => ss(0, d, B.T - (n === 'e' ? at(id, 'e') : w(id, n)) - off);
export const veil = (a, y0 = 640) => { if (a <= 0) return; const g = B.g, d = g.createLinearGradient(0, y0, 0, 1080); d.addColorStop(0, 'rgba(4,8,12,0)'); d.addColorStop(.6, `rgba(4,8,12,${.62 * a})`); d.addColorStop(1, `rgba(4,8,12,${.88 * a})`); g.fillStyle = d; g.fillRect(0, y0, 1920, 1080 - y0); };
export const dim = a => { if (a > 0) { B.g.fillStyle = `rgba(4,9,13,${a})`; B.g.fillRect(0, 0, 1920, 1080); } };
const click = (t0, d = .55) => { const u = (B.T - t0) / d; return u < 0 || u > 1 ? 0 : 1 - u; };
const EN = { al: 'r', c: K.c };

// ---- 001-003: the room, then one photon beside the camera ----
// In every scene only ONE photon is on its way: the next one starts after the last one was caught (per > dur), as in the experiment.
const flow1 = (T0, per, dur, seed = 3) => { const t = B.T, r = rng(seed), side = Array.from({ length: 90 }, () => r() < .5), out = []; let c0 = 0, c1 = 0; for (let k = 0; k < 90; k++) { const s = T0 + k * per; if (s > t) break; const u = (t - s) / dur, z = side[k]; if (u < 1) out.push({ w: ['S', 'B1', z ? 'E0' : 'E1'], u }); else { const e = Math.max(0, 1 - (t - s - dur) / .45); if (z) c0 = Math.max(c0, e); else c1 = Math.max(c1, e); } } return { photons: out, c0, c1 }; };
const room = () => {
  const t = B.T, k = io(lin(-.5, at('002') - .4, t)); shot({ two: 0, ...flow1(1.2, 1.25, 1.15), cam: mix3([1.5, 1.25, 3.7], [-.1, .74, 2.25], k), look: mix3([-.1, .25, -.6], [-.75, .28, .1], k), fov: lerp(42, 36, k), ex: 1.75 * ss(-.2, 1.4, t), sh: .008 });
  veil(f1('001', 1)); cap(f1('001', 2) * (1 - f1('001', 10, .4)), A`أورسيه، قرب باريس`, 1810, 930, 104); cap(f1('001', 5) * (1 - f1('001', 10, .4)), A`منتصف الثمانينيّات`, 1810, 1025, 66, { c: K.s }); cap(f1('001', 12), A`الضوء، حبّةً حبّة`, 1810, 985, 104, { c: K.y });
};
const one = () => {
  const t = B.T, a = at('002') - .5, b = at('004') - .5, u = lerp(.10, .86, lin(a, b, t)), [x, z] = way(['S', 'B1'], u), k = lin(a, b, t); shot({ two: 0, photons: [{ w: ['S', 'B1'], u, d: .012, k: 1.25 }], cam: [x + lerp(.42, .62, k), Y + .16, z + lerp(.78, .92, k)], look: [x + .13, Y - .01, z], fov: 34, dof: { f: .85, a: 5, m: 9 }, arms: .5 });
  veil(1); cap(f1('002', 3), A`الفوتون`, 1500, 900, 120, { c: K.y }); cap(f1('9002', 1, .5), M`\mathrm{photon}`, 1080, 900, 104, EN); cap(f1('003', 2), A`أصغر مقدار نلتقطه من هذا الضوء`, 1500, 1010, 70);
};
// ---- 004: the detector and its click ----
const detector = () => {
  const t = B.T, h = w('004', 6), k = lin(at('004') - .5, at('005') - .3, t), H = [h, h + 1.5, h + 3.0, h + 4.2]; shot({ two: 0, photons: H.map(q => ({ w: ['S', 'B1', 'E1'], u: 1 - (q - t) / 1.15 })), c1: Math.max(...H.map(q => click(q, .7))), cam: mix3([-.62, .62, 1.42], [-.42, .50, 1.22], k), look: [.06, .28, .58], fov: 33, dof: { f: .95, a: 3, m: 7 } });
  veil(1); cap(f1('004', 3), A`الكاشف`, 1810, 905, 116, { c: K.g }); cap(f1('9004', 1, .5), M`\mathrm{detector}`, 1400, 905, 100, EN); cap(f1('004', 6), A`نقرة واحدة لكلّ فوتون`, 1810, 1010, 72);
};
// ---- 005: the splitter ----
const splitter = () => {
  const t = B.T, k = lin(at('005') - .5, at('006') - .5, t), a = w('005', 10) + .2, b = w('005', 13) + .2, d = 1.3; shot({ two: 0, photons: [{ w: ['S', 'B1', 'E1'], u: (t - a + .6) / d }, { w: ['S', 'B1', 'E0'], u: (t - b + .65) / d }, { w: ['S', 'B1', 'E1'], u: (t - at('9005') + .1) / d }], cam: mix3([-1.75, .72, 1.62], [-1.28, .66, 1.72], k), look: [-.86, .29, .50], fov: 32, dof: { f: 1.35, a: 3, m: 7 }, arms: .6 });
  veil(1); const o = 1 - f1('005', 15, .4); cap(f1('005', 10) * o, A`نصفٌ يمرّ`, 1810, 900, 84); cap(f1('005', 13) * o, A`ونصفٌ ينعكس`, 1810, 1010, 84); cap(f1('005', 16), A`شاطرة الحزمة`, 1810, 905, 112, { c: K.y }); cap(f1('9005', 1, .5), M`\mathrm{beam\ splitter}`, 1130, 905, 98, EN);
};
// ---- 006-008: what a wave would do, what was counted ----
const CAM6 = [[.55, 1.02, 2.05], [-.42, .22, .16]];
const both = () => {
  const t = B.T, T0 = w('006', 6), H = [0, 1, 2, 3].map(i => w('006', 9) + i * 1.25), ph = []; let c = 0; H.forEach(h => { const u = 1 - (h - t) / 1.15; if (u > 0 && u < 1) { ph.push({ w: ['S', 'B1', 'E1'], u, a: u > .52 ? .45 : 1, k: u > .52 ? .72 : 1 }); if (u > .52) ph.push({ w: ['S', 'B1', 'E0'], u, a: .45, k: .72 }); } c = Math.max(c, click(h)); }); shot({ two: 0, photons: ph, c0: c, c1: c, cam: CAM6[0], look: CAM6[1], fov: 36 });
  veil(1); cap(f1('006', 4), A`لو كان موجةً تنقسم`, 1810, 910, 92); cap(f1('006', 11), A`ينقران معًا، مرّةً بعد مرّة`, 1810, 1015, 74, { c: K.g });
};
const counted = () => {
  const t = B.T; shot({ two: 0, ...flow1(at('007') - 1.2, .95, .9, 5), cam: CAM6[0], look: CAM6[1], fov: 36 }); const a = f1('007', 1, .7), out = f1('008', 14, .6); dim(.68 * a * (1 - out)); const v = a * (1 - out); if (v > 0) alpha(v, () => {
    cap(1, A`النقرات المشتركة في {m|5} ساعات`, 1800, 190, 86); const bar = (y, n, m, id, i, c, big) => { const p = io(lin(0, 1.1, t - w(id, i))); if (p <= 0) return; rrect(1290 - 19 * n * p, y, 19 * n * p, 92, 8, c); cap(p, m, 1800, y + 74, 68, { c }); over(() => num(Math.round(n * p), 1290 - 19 * n * p - 28, y + 80, 104, { al: 'r', c: K.w })); if (big) cap(p, A`على الأقلّ`, 1290 - 19 * n, y - 24, 54, { al: 'l', c: K.s }); };
    bar(360, 50, A`لو انقسم`, '007', 5, '#7f97a4', 1); bar(560, 9, A`ما وُجد`, '007', 13, K.y); cap(f1('008', 6), A`مصادفات: فوتونات وصلت في اللحظة نفسها`, 1800, 800, 66, { c: K.s }); cap(f1('007', 14), M`\text{Grangier, Roger, Aspect, Europhys. Lett. 1, 173 (1986)}`, 960, 985, 46, { al: 'c', c: K.s }); });
  if (out > 0) { veil(out); cap(out, A`يُلتقط كلّه هنا، أو كلّه هناك`, 1810, 985, 98, { c: K.y }); }
};
// ---- 009-013: the interferometer. phase(t): the shift of the mirror; share of exit 0 = cos^2(phi/2) ----
const HI = [[1.15, 2.05, 2.55], [.02, .12, -.16]], T1 = () => [w('011', 1) - .6, w('011', 12)], phase = () => { const [a, b] = T1(); return 6 * PI * io(lin(a, b, B.T)); };
// fate(k, time at the second splitter, sh) = '0' or '1', the exit that clicks, or 'x', caught by the screen; sh = shut(time at the screen): the screen stands in path 1; until: every photon has arrived by this time.
// Between the splitters nobody knows the path: a pale cloud on both. If the screen is there and did not catch the photon, it is on path 0.
export const flow2 = (T0, per, dur, fate, { shut = () => false, until = 1e9 } = {}) => {
  const t = B.T, n = Math.floor((t - T0) / per), a = seg(P.S, P.B1), b = seg(P.B1, P.M1) + seg(P.M1, P.B2), out = []; let c0 = 0, c1 = 0;
  for (const k of [n - 1, n]) {
    const s = T0 + k * per; if (k < 0 || s + dur > until) continue;
    const sh = shut(s + dur * .32), e = fate(k, s + dur * .85, sh), E = e === '1' ? 'D1' : 'D0', T = a + b + seg(P.B2, P[E]), u = (t - s) / dur, u1 = a / T, us = (a + .62) / T, u2 = (a + b) / T;
    if (e === 'x' && u > us) { const q = 1 - (u - us) * dur / .5; if (q > 0) out.push({ w: ['S', 'B1', 'M2'], u: (a + .62) / (a + seg(P.B1, P.M2)), a: q, k: 1 + 1.6 * (1 - q), d: .0004 }); continue; }
    if (u < u1 || u > (sh ? us : u2)) out.push({ w: ['S', 'B1', 'M1', 'B2', E], u, from: u > u2 ? u2 : sh ? u1 : 0 }); else for (const m of ['M1', 'M2']) out.push({ w: ['S', 'B1', m, 'B2', E], u, a: .36, k: 1.35, d: .011 });
    const q = 1 - (u - 1) * dur / .6; if (u >= 1 && q > 0) { if (e === '1') c1 = Math.max(c1, q); else c0 = Math.max(c0, q); }
  }
  return { photons: out, c0, c1 }; };
export const F0 = () => '0'; const calm = () => [w('009', 10) + .5, 1.6, 1.5, F0, { until: at('011') - .5 }];
const setup = () => {
  const t = B.T, a = at('009') - .4, m = lin(w('009', 3) - .2, w('009', 10) + .3, t), k = io(lin(a, at('9009') + .6, t)); shot({ two: m, ...flow2(...calm()), cam: mix3(CAM6[0], HI[0], k), look: mix3(CAM6[1], HI[1], k), fov: lerp(36, 38, k) });
  veil(1); cap(f1('009', 12), A`مقياس التداخل`, 1810, 905, 108, { c: K.y }); cap(f1('9009', 1, .5), M`\mathrm{Mach}\text{–}\mathrm{Zehnder\ interferometer}`, 1810, 1010, 80, EN);
};
const PUSH = .033;                                                                 // the crystal pushes the mirror in small steps (drawn far too large: in the experiment one step is λ/50)
const longer = () => {
  const t = B.T, k = io(lin(at('010') - .5, at('010') + 1.2, t)), n = Math.max(0, (t - w('010', 5)) * 2.2), e = .003 * (Math.floor(n) + io((n % 1) * 2)); shot({ two: 1, ...flow2(...calm()), push: Math.min(PUSH, e), cam: mix3(HI[0], [-1.75, .78, .28], k), look: mix3(HI[1], [-.95, .26, -.62], k), fov: 36, dof: { f: 1.2, a: 3 * k, m: 7 } });
  veil(1); cap(f1('010', 2), A`نُطيل طريقًا واحدًا`, 1810, 905, 96); cap(f1('010', 7), A`كلّ خطوة {m|< 10^{-5}\ \mathrm{mm}}`, 1810, 1015, 84, { c: K.o });
};
const gauge = (x, m, v, c, a) => { if (a > 0) alpha(a, () => { rrect(x, 250, 92, 520, 12, 'rgba(6,14,19,.72)', { s: '#9fb4bf', w: 4 }); const h = 508 * cl(v); rrect(x + 6, 764 - h, 80, h, 8, c); cap(1, m, x + 46, 852, 58, { al: 'c' }); }); };
const sway = () => {
  const t = B.T, [a, b] = T1(), P0 = s => Math.cos(3 * PI * io(lin(a, b, s))) ** 2, k = io(lin(at('011') - .5, at('011') + 1.1, t)), v = P0(t), shut = lin(w('012', 6) - .3, w('012', 6) + .7, t), cut = w('012', 6) + .6, lk = io(lin(at('013') - .3, w('013', 4) + .4, t)), s = shut >= 1 ? 1 : 0, T0 = at('011') - .5, r = rng(21), X = Array.from({ length: 60 }, () => r()), kb = Math.ceil((cut - T0) / .6 - .3), F = flow2(T0, .6, .56, (k, q, sh) => sh ? 'x0xx0x0xx1x01xx1x0x1x0'[(k - kb) % 22] : X[k] < P0(q) ? '0' : '1', { shut: q => q > cut, until: at('014') - .5 });
  const g0 = lerp(v, .25, io(lin(cut + .8, cut + 2.4, t))), g1 = lerp(1 - v, .25, io(lin(w('013', 3) - .1, w('013', 4) + .5, t))); shot({ two: 1, ...F, c0: Math.max(F.c0, .0), push: PUSH + .02 * io(lin(a, b, t)), block: shut, o1: s ? .7 : 1 - v, o0: s ? .7 : v, cam: mix3(mix3([-1.75, .78, .28], HI[0], k), [2.55, 1.05, .62], lk), look: mix3(mix3([-.95, .26, -.62], HI[1], k), [1.12, .24, -.62], lk), fov: 38 });
  const q = f1('011', 2, .6); gauge(60, A`المخرج {m|0}`, g0, K.y, q); gauge(260, A`المخرج {m|1}`, g1, g1 < .02 ? K.r : K.y, q);
  veil(1); const e1 = 1 - f1('012', 1, .4), e2 = 1 - f1('013', 1, .4); cap(f1('011', 1) * (1 - f1('011', 12, .3)), A`العدد يزيد ثمّ ينقص`, 1810, 985, 108, { c: K.y }); cap(f1('011', 17) * e1, A`كلّها تقريبًا من مخرج واحد`, 1810, 915, 84, { c: K.g }); cap(f1('011', 20) * e1, A`والآخر مظلم`, 1810, 1015, 84, { c: K.r }); cap(f1('012', 6) * e2, A`نسدّ أحد الطريقين`, 1810, 985, 104, { c: K.r }); cap(f1('013', 3), A`المخرج المظلم ينير!`, 1810, 915, 108, { c: K.y }); cap(f1('013', 6), A`سددنا طريقًا، فوصل الضوء`, 1810, 1015, 74);
};
const riddle = () => {
  const t = B.T, k = lin(at('014') - .5, at('015') - .5, t); const bl = q => .5 + .5 * Math.cos((q - at('014')) * 1.1); shot({ two: 1, block: bl(t), ...flow2(at('014') - .5, 1.3, 1.2, (k, q, sh) => sh ? 'x10x'[k % 4] : '0', { shut: q => bl(q) > .8 }), cam: mix3([.4, 2.9, 3.1], [-.3, 2.7, 3.0], k), look: [0, 0, -.3], fov: 38, dof: { f: 1.2, a: 9, m: 12 } }); dim(.50 * f1('014', 1, .8));
  cap(f1('014', 2), A`لغز اليوم`, 960, 230, 96, { al: 'c', c: K.y }); cap(f1('014', 5), A`الفوتون لا ينقسم`, 960, 450, 116, { al: 'c' }); cap(f1('014', 8), A`فكيف يختلف مصيره`, 960, 660, 108, { al: 'c' }); cap(f1('014', 12), A`إذا فتحنا طريقًا آخر أو سددناه؟`, 960, 830, 108, { al: 'c', c: K.c });
};
export const scenes = [{ n: 'room', from: '001', f: room }, { n: 'one', from: '002', f: one }, { n: 'detector', from: '004', f: detector }, { n: 'splitter', from: '005', f: splitter }, { n: 'both', from: '006', f: both }, { n: 'counted', from: '007', f: counted }, { n: 'setup', from: '009', f: setup }, { n: 'longer', from: '010', f: longer }, { n: 'sway', from: '011', f: sway }, { n: 'riddle', from: '014', f: riddle }];
