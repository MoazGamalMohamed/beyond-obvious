// goat3d.js: lines 102-111, a film scene: the goat, the pole and the elastic rope in an evening meadow; at the end the camera looks from above and the meadow becomes the board
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, alpha, num, back, n1, TAU, PI } from 'board';
import * as L from 'film/lib.js'; import { goat } from 'film/goat.js'; import { meadow } from 'film/meadow.js'; import { Tube, ropeMat, wound, log } from 'film/rope.js'; import { electron } from 'film/chars.js'; import { walk, plane, cross, tick } from './kit.js';
const { THREE, V, C } = L, SC = 1.55, RP = .074, N = 3000;                       // metres in one unit of the board, radius of the pole
const X0 = 500, Y0 = 620, S = 172;                                                 // where the next page draws the same path (s1.js, define)
// ---- the way: length and direction along the closed path of kit.walk ----
const W3 = u => { const p = walk(u); return [p[0] * SC, -p[1] * SC, p[2] * SC, p[3]]; }, LEN = [0], DIR = []; { let a = W3(0), h = null; for (let i = 1; i <= N; i++) { const b = W3(i / N); LEN.push(LEN[i - 1] + Math.hypot(b[0] - a[0], b[1] - a[1])); let d = Math.atan2(b[0] - a[0], b[1] - a[1]); if (h != null) d += TAU * Math.round((h - d) / TAU); DIR.push(h = d); a = b; } DIR.push(h); }
const tab = (Q, u) => { const x = cl(u) * N, i = Math.min(N - 1, x | 0); return lerp(Q[i], Q[i + 1], x - i); }, dirS = u => { let s = 0, w = 0; for (let k = -6; k <= 6; k++) { const c = Math.exp(-k * k / 14); s += c * tab(DIR, u + k * .0035); w += c; } return s / w; };
let Z = null;
function build() {
  const sc = B.g.getTransform().a, f = new L.Film(sc), D = meadow(f), { s } = D, g = goat(), po = log(RP, 1.22), ro = new Tube(170, 8, ropeMat()), el = electron(), tr = new L.Ribbon(900, 0x35bdf0, { k: 1.5, core: .7 }), c = L.cam(35, 2500); s.add(g, po, ro.o, el, tr.o); el.visible = false;
  // the start: a little white flag beside the path
  const p0 = W3(0), fg = new THREE.Group(), fx = p0[0] * (1 + .95 / p0[2]), fz = p0[1] * (1 + .95 / p0[2]); L.mesh(new THREE.CylinderGeometry(.009, .012, .62, 10), new THREE.MeshStandardMaterial({ color: 0x8a5a30 }), [0, .31, 0], { to: fg }); const cl0 = new THREE.PlaneGeometry(.25, .16, 14, 6), cm = new THREE.Mesh(cl0, new THREE.MeshLambertMaterial({ color: 0xffffff, side: THREE.DoubleSide, emissive: 0xffe2b8, emissiveIntensity: .25 })); cm.position.set(.13, .52, 0); fg.add(cm); fg.position.set(fx, D.h(fx, fz) - .02, fz); fg.rotation.y = .5; s.add(fg); const cp = cl0.attributes.position, c0 = cp.array.slice();
  const flag = t => { for (let i = 0; i < cp.count; i++) { const x = c0[i * 3] + .125; cp.setZ(i, Math.sin(x * 24 - t * 7) * .022 * x / .25 * 2); } cp.needsUpdate = true; };
  Z = { f, D, s, g, po, ro, el, tr, c, fg, flag, sc, p0 };
}
const head = (R, w, k, p) => { const m = R.matrixWorld; return V(...p).applyMatrix4(m); };
// put the goat at share u of the path; o: way walked, speed, pose, height of the rope, other path
function place(t, o) {
  const { D, g, po, ro, tr, c, flag } = Z, p = o.p ?? W3(o.u), s = o.s ?? tab(LEN, o.u ?? 0), h = o.h ?? dirS(o.u ?? 0); D.wind(t); flag(t); D.noRods(0); g.position.set(p[0], D.h(p[0], p[1]) - .012, p[1]); g.rotation.set(0, h, 0); g.pose(t, { s, run: ss(1.5, 3.4, Math.abs(o.v ?? 0)), ...(o.pose || {}) }); g.updateMatrixWorld(true);
  const e = V().setFromMatrixPosition(g.ring.matrixWorld), De = Math.hypot(e.x, e.z), rel = Math.atan2(-e.z, e.x), a = rel + TAU * Math.round((p[3] - rel) / TAU), y0 = o.y0 ?? .58, W = wound(170, { R: RP + .011, a0: Z.a0 ?? W3(0)[3], a, D: De, y0, y1: e.y, pitch: .034, sag: o.sag ?? 0, wave: o.wave ?? 0, T: t }), th = .0125 * Math.sqrt(cl(2.0 / W.len, .45, 1.25)); ro.set(W.P, i => i < W.nw - 4 ? .0125 : lerp(.0125, th, cl((i - W.nw + 4) / 6)), i => i < W.nw ? 26 : 26 * 1.6 / Math.max(1, W.len)); Z.turns = W.turns;
  const bp = (x, y, z) => g.body.localToWorld(V(x, y, z)).toArray(), hp = (x, y, z) => g.head.localToWorld(V(x, y, z)).toArray(), H = po.scale.y * 1.22; D.rods([[[0, 0, 0], [0, H, 0], RP * po.scale.x], [bp(0, 0, -.27), bp(0, 0, .24), .205], [bp(0, .1, .36), hp(0, .02, .02), .105], ...[[-.115, .26], [.115, .26], [-.118, -.27], [.118, -.27]].map(([x, z], i) => { const l = [0, 1, 2, 3][i], hf = g.root ? Z.g.legs?.[l] : null; return [bp(x, -.1, z), [bp(x, 0, z)[0], g.position.y, bp(x, 0, z)[2]], .055, .034]; })]);
  D.sunAt([p[0] * .5, 0, p[1] * .5]); tr.o.visible = !!o.trail; if (o.trail) { const [ua, ub] = o.trail, F = o.shape || W3, G = o.glow ?? 1; tr.set(i => { const w = F(lerp(ua, ub, i)), y = D.h(w[0], w[1]) + .13; return [w[0], y, w[1], G * cl(i * 60) * cl((1 - i) * 90), 1]; }, o.tw ?? .034, c.position); }
}
const LOOK = () => ({ fog: Z.D.FOG, bloom: .16, vg: .42, sat: 1.12, con: .20, ex: .92, gr: .012 });
const show = (opt = {}) => { const { f, s, c, D } = Z, o = { ...LOOK(), ...opt }, sd = V(...D.dir).normalize(), sp = c.position.clone().addScaledVector(sd, 900); if (o.rays) o.rays = { p: sp.toArray(), k: .35, c: 0xffc68a, rad: 2.2, far: 300, ...o.rays }; f.hasP = false; const v = f.render(s, c, o); B.g.drawImage(v, 0, 0, 1920, 1080); };
const px = v => { const p = V(...v).project(Z.c); return [(p.x * .5 + .5) * 1920, (.5 - p.y * .5) * 1080]; };
const gnd = (x, y, h = .05) => [x * SC, Z.D.h(x * SC, -y * SC) + h, -y * SC];       // board point -> ground
// writing over the picture: soft dark edge so that it reads on a bright sky
const veil = (x, y, rx, ry, a) => { if (a <= 0) return; const g = B.g; g.save(); g.translate(x, y); g.scale(rx, ry); const G = g.createRadialGradient(0, 0, 0, 0, 0, 1); for (let i = 0; i <= 8; i++) G.addColorStop(i / 8, `rgba(10,22,30,${a * Math.pow(1 - (i / 8) ** 2, 2)})`); g.fillStyle = G; g.fillRect(-1, -1, 2, 2); g.restore(); };
const over = f => { const g = B.g; g.save(); g.shadowColor = 'rgba(6,14,20,.9)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };   // the last time without shadow: no letter darkens its neighbour
const w = (id, n) => at(id, 'w' + n), T = () => B.T;

// ---- 102: pole, goat, rope ----
function s102() {
  const t = T(), a = at('102') - .45, e = at('102', 'e'), wp = w('102', 5), wg = w('102', 6), wr = w('102', 8), k = io(lin(a, wg + .4, t)), k2 = io(lin(wr - .5, e + .3, t)), { c } = Z, st = ss(wr, wr + .7, t) - ss(wr + 1.0, wr + 1.25, t) * 1.0, tug = .34 * st, p = W3(0), r = p[2] + tug, P = [p[0] * r / p[2], p[1] * r / p[2], r, p[3]];   // it faces the pole, then steps back and stretches the rope
  const lk = ss(wg - .15, wg + .35, t); place(t, { p: P, h: .95, s: tug, wave: .03 * bumpD(t, wr + 1.05, .9), pose: { graze: 1 - lk, chew: .6 + .4 * lk, yaw: lerp(0, -.80, lk), pitch: -.05 * lk, gx: -.3 * lk, ear: lk * .6, open: lerp(.8, 1, lk) } });
  L.aim(c, [lerp(-3.0, 1.15, k) + .5 * k2, lerp(.34, .92, k) + .1 * k2, lerp(3.1, 6.1, k) - .7 * k2], [lerp(-.1, 1.55, k), lerp(.72, .60, k), lerp(-.2, .1, k)], 0, .012, t); c.fov = lerp(40, 36, k); show({ rays: { k: .5 }, dof: { f: lerp(3.3, 5.1, k) - .5 * k2, a: 5, m: 8 } });
  over(() => { put(A`عمود`, ...lab([0, 1.30, 0], 0, -30), 76, { al: 'c', p: q('102', 'w5', .5) }); });
}
const lab = (v, dx, dy) => { const p = px(v); return [p[0] + dx, p[1] + dy]; }, bumpD = (t, a, d) => t < a ? 0 : Math.exp(-(t - a) / d * 4);
// ---- 103: free walk: fast, slow, back ----
const U103 = t => { const a = at('103') - .2, f1 = w('103', 6), f2 = w('103', 7), f3 = w('103', 8), e = at('103', 'e') + .3; return .03 + .10 * lin(a, f1, t) + .30 * io(lin(f1 - .1, f2 + .1, t)) + .05 * lin(f2 + .1, f3 + .1, t) - .085 * io(lin(f3 + .15, e, t)); };
function s103() {
  const t = T(), u = U103(t), du = (U103(t + .02) - U103(t - .02)) / .04, v = du * (tab(LEN, u + .002) - tab(LEN, u - .002)) / .004, { c } = Z, p = W3(u), a = at('103') - .2, k = lin(a, at('103', 'e'), t); place(t, { u, v, trail: [0, Math.max(.031, U103max(t))], glow: .8, pose: { yaw: v < -.05 ? .5 : 0, gx: v < -.05 ? .6 : 0, chew: 0, ear: ss(1, 4, v), sq: ss(1.5, 4, v) * .4 } });
  const an = p[3] + .62 - .35 * k, R = p[2] + 2.9; Z.cs = [R * Math.cos(an), 1.15 + .5 * k, -R * Math.sin(an)]; L.aim(c, Z.cs, [p[0] * .72, .55, p[1] * .72], 0, .02, t); c.fov = 38; show({ rays: { k: .4 }, dof: { f: V(...Z.cs).distanceTo(V(p[0], .6, p[1])), a: 6, m: 8 } });
}
const U103max = t => { let m = 0; const a = at('103') - .2; for (let x = a; x <= t; x += .06) m = Math.max(m, U103(x)); return Math.max(m, U103(t)); };
// ---- 104: back at the start while the sun goes down ----
const U104 = t => lerp(.70, 1, 1 - Math.pow(1 - lin(at('104') - .2, at('104', 'e') - .1, t), 1.7));
function s104() {
  const t = T(), u = U104(t), du = (U104(t + .02) - U104(t - .02)) / .04, v = du * (tab(LEN, Math.min(1, u + .002)) - tab(LEN, u - .002)) / .004, { c } = Z, k = io(lin(at('104') - .4, at('104', 'e') + .3, t)); place(t, { u, v, trail: [0, u], glow: 1.1 });
  L.aim(c, [lerp(4.9, 4.2, k), lerp(1.9, 1.35, k), lerp(5.6, 4.6, k)], [lerp(-.3, .5, k), lerp(1.0, .75, k), lerp(-1.4, -.6, k)], 0, .02, t); c.fov = 42; show({ rays: { k: .7 }, dof: { f: 6, a: 3, m: 6 } });
  over(() => put(A`البداية`, ...lab([Z.fg.position.x, Z.fg.position.y, Z.fg.position.z], 30, 76), 84, { al: 'c', p: q('104', 'w5', .6) }));
}
// ---- 105: how many times round the pole? ----
function s105() {
  const t = T(), { c } = Z, k = lin(at('105') - .8, at('105', 'e') + .3, t), an = .43 + PI + 1.15 - .85 * io(k), R = lerp(1.75, 1.15, io(k)); place(t, { u: 1, pose: { chew: 1, yaw: .4 } }); L.aim(c, [R * Math.cos(an), lerp(1.05, .86, k), R * Math.sin(an)], [.10, .66, .05], 0, .006, t); c.fov = 38; show({ dof: { f: R - RP, a: 5, m: 9 }, rays: { k: .3 } });
  over(() => { put(A`كم مرّة؟`, 1820, 230, 120, { c: K.y, p: q('105', 'w3', .8) }); });
}
// ---- 106: 0, 1, 3, but never one and a half ----
function s106() {
  const t = T(), { c } = Z, w0 = w('106', 4), w1 = w('106', 6), w3 = w('106', 8), wh = w('106', 13), a0 = W3(0)[3], n = 1 * io(lin(w1 - .75, w1 + .1, t)) + 2 * io(lin(w3 - .8, w3 + .35, t)) - 1.5 * io(lin(wh - 1.5, wh - .1, t)), f0 = x => a0 + TAU * x, r = 2.35, N1 = tt => 1 * io(lin(w1 - .75, w1 + .1, tt)) + 2 * io(lin(w3 - .8, w3 + .35, tt)) - 1.5 * io(lin(wh - 1.5, wh - .1, tt)), v = (N1(t + .02) - N1(t - .02)) / .04 * TAU * r, an = f0(n), stop = Math.abs(v) < .4;
  place(t, { p: [r * Math.cos(an), -r * Math.sin(an), r, an], h: Math.atan2(-Math.sin(an), -Math.cos(an)), s: n * TAU * r, v: cl(v, -5, 5), pose: { yaw: stop ? .55 : 0, chew: stop ? 1 : 0, open: 1, sq: stop ? 0 : .5 } });
  const k = lin(at('106') - .3, at('106', 'e'), t); L.aim(c, [-.35 + .5 * k, 2.9, 5.0 - .2 * k], [0, .62, 0], 0, .008, t); c.fov = 42; show({ dof: null });
  over(() => { const XX = [400, 760, 1120]; const cur = t >= wh - .15 ? 3 : t >= w3 - .1 ? 2 : t >= w1 - .1 ? 1 : t >= w0 - .1 ? 0 : -1; [['0', w0], ['1', w1], ['3', w3]].forEach(([s, tm], i) => { const p = back(lin(tm - .1, tm + .4, t)); if (p > 0) num(s, XX[i], 250, 210 * p, { al: 'c', c: cur === i ? K.y : K.w, a: 1 }); }); const p = ss(wh - .1, wh + .5, t); if (p > 0) { put(M`1\tfrac{1}{2}`, 1500, 250, 190, { al: 'c', p }); } });
  { const p = lin(at('106', 'w14') + .1, at('106', 'w14') + .6, t); if (p > 0) line([[1370, 300], [1630, 120]], { c: K.r, w: 14, p }); }
}
// ---- 107: the rope ends where it began ----
const U107 = t => lerp(.80, 1, io(lin(at('107'), at('107', 'w8'), t)));
function s107() {
  const t = T(), u = U107(t), du = (U107(t + .02) - U107(t - .02)) / .04, v = du * (tab(LEN, Math.min(1, u + .002)) - tab(LEN, u - .002)) / .004, { c } = Z, k = io(lin(at('107') - .3, at('107', 'e'), t)); place(t, { u, v, trail: [0, u], glow: .55 }); L.aim(c, [lerp(1.2, .55, k), lerp(6.6, 7.2, k), lerp(4.6, 3.2, k)], [.35, 0, lerp(-.1, .05, k)], 0, .01, t); c.fov = 42; show({ dof: null });
  const p = walk(0), e = [p[0] * .97, p[1] * .97], a = px([0, .1, 0]), b = px(gnd(...e)), pa = q('107', .06, .8); over(() => arrow(...a, ...b, { c: K.y, w: 9, h: 34, p: pa, a: .95 })); const m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; over(() => { put(A`اتّجاه البداية`, b[0] + 60, b[1] + 150, 84, { al: 'c', c: K.y, p: q('107', .12, .7) }); put(A`واتّجاه النهاية`, b[0] + 60, b[1] + 262, 84, { al: 'c', p: q('107', 'w8', .7) }); }); const g = lin(at('107', 'w8') + .2, at('107', 'w8') + 1.1, t); if (g > 0 && g < 1) ring(b[0], b[1], 30 + 120 * g, { c: K.y, w: 7, a: 1 - g });
}
// ---- 108: what was not asked ----
function s108() {
  const t = T(), { c, g } = Z, a = w('108', 6), b = w('108', 8), d = w('108', 10), e = at('108', 'e');
  if (t < b - .12) { const k = lin(at('108') - .3, b, t), an = 1.9 - .5 * k; place(t, { u: 1, trail: [0, 1], glow: .5 + 1.2 * ss(a - .1, a + .4, t), tw: .034 + .02 * ss(a - .1, a + .4, t), pose: { chew: 1, yaw: .3 } }); L.aim(c, [6.4 * Math.cos(an), 3.6, 6.4 * Math.sin(an)], [0, .1, 0], 0, .02, t); c.fov = 42; show({ rays: { k: .4 } }); word3(A`طول الطريق`, a, 1000, 960); }
  else if (t < d - .12) { const x = t - (b - .12), v = 5.2, s = x * v, r = 3.0, an = 2.0 + s / r, k = lin(b - .12, d - .12, t); place(t, { p: [r * Math.cos(an), -r * Math.sin(an), r, an + TAU], h: Math.atan2(-Math.sin(an), -Math.cos(an)), s, v, pose: { ear: 1, sq: .5 } }); const ca = an - .10 + .16 * k, R = r + 2.0; L.aim(c, [R * Math.cos(ca), .55, -R * Math.sin(ca)], [r * Math.cos(an + .05), .62, -r * Math.sin(an + .05)], .05, .03, t); c.fov = 44; show({ mb: 0 }); word3(A`السرعة`, b, 1560, 930); }
  else { const k = lin(d - .12, e + .3, t), p = W3(1), h = dirS(1), gl = ss(d + 1.0, d + 1.25, t) * (1 - ss(d + 2.0, d + 2.2, t)); place(t, { u: 1, pose: { chew: 1 - .7 * gl, yaw: .35 * gl, pitch: .05, gx: -.9 * gl, gy: .1, sq: .25, ear: -.5 * gl, open: 1 } }); mouthful(1); g.updateMatrixWorld(true); const f = g.head.localToWorld(V(.0, -.02, .1)), q0 = g.head.localToWorld(V(.62 - .1 * k, .04, 1.25 - .15 * k)); q0.y = f.y + .06; L.aim(c, q0.toArray(), [f.x, f.y - .02, f.z], 0, .004, t); c.fov = 30; show({ dof: { f: q0.distanceTo(f) - .06, a: 8, m: 9 } }); mouthful(0); word3(A`العشاء`, d + .25, 1560, 960); }
}
const word3 = (m, tm, x, y) => { const p = ss(tm - .05, tm + .55, T()); if (p > 0) { veil(x, y - 30, 420, 170, .62 * p); over(() => put(m, x, y, 118, { al: 'c', p })); const wd = B.wd(m, 118) / 2 + 26, s = lin(tm + .55, tm + .95, T()); if (s > 0) line([[x - wd, y - 16], [x + wd, y - 56]], { c: K.r, w: 9, p: s }); } };
let mf = null; const mouthful = k => { if (!mf) { mf = new THREE.Group(); const r = L.rng(3), gm = new THREE.MeshLambertMaterial({ color: 0x86b83c, side: THREE.DoubleSide }), wm = new THREE.MeshLambertMaterial({ color: 0xffffff, side: THREE.DoubleSide, emissive: 0xffe8c8, emissiveIntensity: .2 }), ym = new THREE.MeshLambertMaterial({ color: 0xffb81c }); for (let i = 0; i < 15; i++) { const s = i % 2 ? 1 : -1, a = r(), stem = new THREE.Mesh(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(V(s * .02, 0, 0), V(s * (.06 + .03 * a), .006 - .01 * r(), .02 * r()), V(s * (.09 + .07 * r()), -.05 - .06 * r() + (i < 4 ? .06 : 0), .05 * r() - .02)), 8, .0024, 5), gm); mf.add(stem); if (i < 4) { const h = new THREE.Group(), e = stem.geometry.parameters.path.v2; h.position.copy(e); for (let j = 0; j < 9; j++) { const pt = new THREE.Mesh(new THREE.CircleGeometry(.010, 10).scale(.62, 1, 1).translate(0, .014, 0), wm); pt.rotation.z = j / 9 * TAU; h.add(pt); } h.add(new THREE.Mesh(new THREE.SphereGeometry(.0065, 12, 8).scale(1, 1, .5), ym)); h.rotation.set(-.3, s * .5, 0); mf.add(h); } } mf.position.set(0, -.082, .255); Z.g.head.add(mf); } mf.visible = !!k; };
// ---- 109: everything changes, one number stays ----
function s109() {
  const t = T(), { c, po } = Z, a = at('109') - .3, e = at('9109', 'e') + .3, x = t - a, m = ss(w('109', 7) - .2, w('109', 7) + .8, t), F = u => { const p = W3(u), k = 1 + m * (.26 * Math.sin(3 * TAU * u + 1.7 * x) + .20 * Math.sin(5 * TAU * u - 2.3 * x)), y = p[2] * Math.max(.42, k); return [p[0] / p[2] * y, p[1] / p[2] * y, y, p[3]]; }, u = (x * .11) % 1, p = F(u), p2 = F(Math.min(1, u + .004)), h = Math.atan2(p2[0] - p[0], p2[1] - p[1]); po.scale.set(1 + m * .9 * Math.sin(x * 1.9) ** 2, 1 + m * .35 * Math.sin(x * 1.3), 1 + m * .9 * Math.sin(x * 1.9) ** 2);
  place(t, { p, h, s: x * 1.9, v: 2.0, trail: [0, 1], shape: F, glow: 1.25, tw: .05 }); Z.g.scale.setScalar(1 + m * .28 * Math.sin(x * 2.2)); Z.g.updateMatrixWorld(true); const k = lin(a, e, t), an = 1.15 - .45 * io(k); L.aim(c, [9.3 * Math.cos(an), 3.7 - .9 * k, 9.3 * Math.sin(an)], [0, 1.15 + .55 * k, 0], 0, .02, t); c.fov = 44; const dk = ss(a, a + 3.5, t), U = Z.D.sky.u, day = Z.day ??= ['kT', 'kM', 'kS', 'kCL', 'kCD'].map(n => U[n].value.clone()), dusk = [0x0b2444, 0xc4673a, 0xff8a4a, 0xe09a7a, 0x4a4a6a]; ['kT', 'kM', 'kS', 'kCL', 'kCD'].forEach((n, i) => U[n].value.copy(day[i]).lerp(C(dusk[i]), dk)); U.kSp.value = lerp(7, 22, dk); const lt = Z.D.grass.map(m => m.u.sk.value); Z.D.grass.forEach((m, i) => { m.u.sk.value = lt[i] * (1 - .45 * dk); }); show({ rays: { k: .5 * (1 - dk) }, fog: { ...Z.D.FOG, c: C(0xd9b48e).lerp(C(0x5a5470), dk), s: C(0xffcf90).lerp(C(0xf08a50), dk) }, ex: lerp(.92, .86, dk) }); ['kT', 'kM', 'kS', 'kCL', 'kCD'].forEach((n, i) => U[n].value.copy(day[i])); U.kSp.value = 7; Z.D.grass.forEach((m, i) => { m.u.sk.value = lt[i]; }); Z.g.scale.setScalar(1); po.scale.set(1, 1, 1);
   over(() => { const p1 = back(lin(w('109', 6) - .2, w('109', 6) + .4, t)); if (p1 > 0) num('2', 330, 330, 260 * p1, { al: 'c', c: K.y }); put(A`يبقى`, 330, 440, 66, { al: 'c', c: K.y, p: q('109', 'w6', .6) }); put(A`الطوبولوجيا`, 1800, 300, 150, { p: q('109', 'w4', .9) }); put(A`topology`, 1800, 420, 92, { c: K.c, p: ss(at('9109') - .1, at('9109') + .6, t) }); });
}
// ---- 110: an electron does not eat grass ----
function s110() {
  const t = T(), { c, el, D } = Z, a = at('110') - .3, we = w('110', 6), e = at('110', 'e'), p = W3(0), P = [2.05, -.15], hop = ss(we - .7, we, t), y = .26 + .55 * Math.sin(PI * lin(we - .7, we - .05, t)), sn = ss(we + .15, we + .7, t) - ss(e - .75, e - .5, t), dis = ss(e - .7, e - .35, t), gh = .85; place(t, { p: [2.95, .55, 3.0, 0], h: -1.95, s: 0, pose: { chew: t < we ? 1 : lerp(1, 0, sn), yaw: lerp(.55, .15, hop), pitch: .12 * hop, gx: lerp(.4, -.2, hop), gy: -.3 * hop, ear: .6 * hop, open: 1, tilt: .16 * dis } }); el.visible = t > we - .75; el.position.set(lerp(-1.2, P[0], hop), D.h(...P) + y - .10 * sn, lerp(1.4, P[1], hop)); el.scale.setScalar(.40);
  el.act(t, { turn: lerp(lerp(.3, .55, hop), -.30, dis) - .1 * sn + (dis ? .28 * Math.sin(t * 26) * (1 - ss(e - .1, e + .3, t)) : 0), nod: .42 * sn - .1 * dis, open: lerp(1, .35, dis), sq: .7 * dis, gx: .1, gy: -.5 * sn + .1 * dis, m: dis > .3 ? { open: .03, sm: -.75, tg: .75 } : sn > .5 ? { open: .10, sm: .1 } : { open: .3, sm: .9 }, st: .16 * Math.sin(PI * lin(we - .1, we + .25, t)), tilt: -.2 * dis }); const k = lin(a, e, t); L.aim(c, [1.35 + .25 * k, .72, 2.45 - .25 * k], [2.35, .50, .1], 0, .006, t); c.fov = 38; show({ dof: { f: 2.7, a: 5, m: 8 }, rays: { k: .3 } }); el.visible = false;
}
// ---- 111: seen from above, the pole at the origin ----
function s111() {
  const t = T(), { c } = Z, a = at('111') - .3, e = at('111', 'e'), k = io(lin(a + .2, lerp(a, e, .62), t)), u = 0, f = 30, H = SC / S * 540 / Math.tan(f * PI / 360), cx = 460 / S * SC, cz = -80 / S * SC; place(t, { u, trail: [0, 1], glow: .6 * k, pose: { chew: 1 } }); const P0 = V(3.6, 1.3, 4.3), P1 = V(cx, H, cz), q0 = P0.clone().lerp(P1, k), up = V(0, 1, 0).lerp(V(0, 0, -1), ss(.15, .9, k)).normalize(); c.position.copy(q0); c.up.copy(up); c.lookAt(lerp(.4, cx, k), lerp(.6, 0, k), lerp(0, cz - .0001, k)); c.fov = lerp(40, f, k); show({ dof: null, vg: .42 + .3 * k });
  const d = ss(lerp(a, e, .50), e + .1, t); B.g.save(); B.g.globalAlpha = .82 * d; B.g.fillStyle = K.bg; B.g.fillRect(0, 0, 1920, 1080); B.g.restore(); const p = q('111', .62, 1); if (p > 0) { plane(X0, Y0, 420, 400, { p, c: '#a9bcc6' }); over(() => put(M`0`, X0 - 34, Y0 + 52, 52, { al: 'c', p: q('111', .8, .4) })); }
}
// ---- the cover of the video (engine/poster.js) ----
export function poster(o = {}) {
  if (!Z || Z.sc !== B.g.getTransform().a) build(); const { c } = Z, q = { p: [2.5, .85, 2.64, 12.9], h: -1.75, cam: [1.02, .72, 3.35], to: [1.06, .90, 0], fov: 41, yaw: 1.0, gx: .2, pitch: .02, ...o }; Z.c.up.set(0, 1, 0);
  place(2.0, { p: q.p, h: q.h, s: 0, trail: [0, 1], glow: 1.15, tw: .045, pose: { chew: 0, yaw: q.yaw, pitch: q.pitch, gx: q.gx, gy: .05, ear: .7, open: 1.08 } }); L.aim(c, q.cam, q.to, 0, 0, 2); c.fov = q.fov; show({ rays: { k: .35 }, dof: { f: V(...q.cam).distanceTo(V(q.p[0], .7, q.p[1])), a: 4, m: 8 }, gr: 0, ex: .98 });
  { const g = B.g, G = g.createLinearGradient(0, 0, 0, 660); for (let i = 0; i <= 10; i++) G.addColorStop(i / 10, `rgba(14,26,38,${.86 * Math.pow(1 - i / 10, 1.35)})`); g.fillStyle = G; g.fillRect(0, 0, 1920, 660); }
  over(() => { put(A`عنزة، وحبل،`, 1352, 235, 182, { p: 1 }); put(A`وجائزة نوبل`, 1352, 455, 222, { c: K.y, p: 1 }); });
}
const SHOTS = [['102', s102, .45], ['103', s103, .2], ['104', s104, .2], ['105', s105, .3], ['106', s106, .3], ['107', s107, .25], ['108', s108, .25], ['109', s109, .25], ['110', s110, .3], ['111', s111, .3]];
function run() { if (!Z || Z.sc !== B.g.getTransform().a) build(); const t = B.T; let k = 0; SHOTS.forEach((x, i) => { if (t >= at(x[0]) - x[2]) k = i; }); Z.c.up.set(0, 1, 0); SHOTS[k][1](); }
export const scenes = [{ n: 'goat3d', from: '102', f: run }];
