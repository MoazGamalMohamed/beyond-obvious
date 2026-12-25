// tu1.js (film 17): a ball and a wall, the small world, the proud wall, "I am behind you", the title, how particles do it, no hole anywhere, the particle is a wave, the wave inside the wall, what is left behind it, there it is!, ask the Sun
import * as L from './lib.js'; import * as N from './nat.js'; import * as P from './props.js'; import { father } from './a1.js'; import { hold } from './hand.js'; import { meadow } from './u1.js'; import { arm } from './z2.js'; import { sol } from './sol.js';
import { AMB, GOLD, TEAL, talk, spin, tiny, wallB, sheet, glassWall, swarm, splat, stage, vista, dust, dark, X } from './tu0.js';
const { THREE, V, C, PI, TAU, cl, lerp, ss, lin, io, out, back, bump, n1, n3, rng, mesh, phys, glow, Ribbon } = L; const HOTENV = [0xfff2cc, 0xffa030];
export const UO = { ex: 1.02, bloom: .28, vg: .55, sat: 1.12, con: .15, streak: .07, stc: 0xffd8a0 };
// the small world: a deep teal room with soft light, a floor that mirrors a little
export const small = (f, o = {}) => { const s = stage(f, { a: 0x06222c, mid: 0x1a5f6a, sh: 9, k: 3.0, g: 0xffb860, gk: .6, gd: [.4, .3, -1], f: 0x0f4a56, ei: .75, ...o }), D = dust(s, o.nd ?? 26, 0xffd8a0, 7), c = L.cam(o.fov ?? 38, 300); return { s, c, mv: t => D.forEach((m, i) => { const [a, b, d, e] = m.u; m.position.set((a - .5) * 18 + .4 * Math.sin(t * .4 + i), .4 + 5 * b + .3 * Math.sin(t * .5 + i * 2), 2 - 9 * d); m.scale.setScalar(.10 + .16 * e); m.material.opacity = .5 * (.5 + .5 * Math.sin(t * 1.2 + i * 3)); }), o: UO }; };
// ---------- a boy's game: throw, bounce, catch ----------
export function throw17(f) {
  const w = meadow(f, { dir: [.42, .16, -1], v: { h: (x, z) => -.02 + 60 * ss(150, 460, -z) * Math.pow(N.ridge(x * .005 + 6, z * .005 + 2), 1.3) } }), { s, c } = w, m = father(), in_ = m.children[0].children[0], R = .24, g = new THREE.Group(), B = mesh(new THREE.SphereGeometry(R, 44, 32), phys(0xf0882a, { roughness: .45, clearcoat: .5 }), null, { to: g }), D = dust(s, 10, 0xf0e0c0, 4), r = rng(4); [0, 1].forEach(i => mesh(new THREE.TorusGeometry(R * 1.002, .010, 8, 60), phys(0xf8ecd0, { roughness: .6 }), null, { to: g }).rotation.set(i ? PI / 2 : 0, 0, 0)); s.add(m, g); s.environmentIntensity = 1.0; L.sun(s, 0xfff0d8, 1.6, [5, 6, 9]);
  const cs = [0x8a9a98, 0x7c8c8c, 0x98a49c, 0x6e8284].map(q => phys(q, { roughness: .9, clearcoat: 0 })); for (let j = 0; j < 7; j++) for (let i = 0; i < 9; i++) mesh(new L.RoundedBoxGeometry(1.16, .50, .7, 3, .06), cs[(r() * 4) | 0], [-4.9 + i * 1.2 + (j % 2) * .6, .26 + j * .53, -6 - .05 * r()], { to: s }); m.position.set(-.2, 0, 0); m.rotation.y = -.10;
  return (t, T) => {                       // T: a, h (it hits the wall), k (a second throw hits), e
    const H = T.k && t > T.h + 1.35 ? T.k : T.h, z = lin(T.a, T.e, t), t0 = H - .55, t2 = H + .75, Hp = V(.0, 1.92, -1.05), Wp = V(.55, 2.5, -5.65 + R); let p, fly = 0; if (t < t0) p = Hp.clone().add(V(0, .10 * Math.sin(lin(t0 - .5, t0, t) * PI * 1.5) - .06, .22 * io(lin(t0 - .5, t0 - .15, t)) * (1 - ss(t0 - .15, t0, t)))); else if (t < H) { const u = (t - t0) / (H - t0); p = Hp.clone().lerp(Wp, u); p.y += .55 * u * (1 - u) * 2; fly = 1; } else if (t < t2) { const u = (t - H) / (t2 - H); p = Wp.clone().lerp(Hp, u); p.y += .7 * u * (1 - u) * 2; fly = 1; } else p = Hp.clone().add(V(0, -.05 * Math.exp(-(t - t2) * 5) * Math.cos((t - t2) * 14), .10 * Math.exp(-(t - t2) * 4)));
    const op = fly ? ss(t0, t0 + .12, t) * (1 - ss(t2 - .16, t2, t)) : 0; m.act(t, { nod: -.05 }); m.updateMatrixWorld(true); const gp = fly ? Hp.clone().lerp(p, .06) : p, q = in_.worldToLocal(gp.clone()), Rl = R / 1.5, dx = Rl * 0 + .10 * op; m.act(t, { nod: fly ? -.10 : -.02, look: -.05, gl: { p: [q.x - dx, q.y - .01, q.z], R: Rl, ax: [0, 1, 0], fw: [.30, .20, -.9], pl: [.95, 0, .25], c: lerp(.34, .10, op), th: .7 }, gr: { p: [q.x + dx, q.y - .01, q.z], R: Rl, ax: [0, 1, 0], fw: [-.30, .20, -.9], pl: [-.95, 0, .25], c: lerp(.34, .10, op), th: .7 } }); g.position.copy(p); g.rotation.set(-(t - t0) * TAU / (t2 - t0) * fly + .4, .3, 0); const y = t - H; D.forEach((d, i) => { const a = d.u[0] * TAU, k = out(Math.min(1, Math.max(0, y) * 1.5), 2); d.position.set(Wp.x + Math.cos(a) * .7 * k, Wp.y + Math.sin(a) * .6 * k, -5.5 + .3 * k); d.scale.setScalar(.5 + .9 * k); d.material.opacity = y > 0 ? .4 * Math.exp(-y * 3) : 0; });
    L.aim(c, [lerp(3.4, 2.5, io(z)), lerp(1.9, 2.5, z), lerp(3.9, 3.3, z)], [lerp(.1, .3, z), 2.0, -3], lerp(.05, -.02, z), .05, t); return { s, c, o: { ...w.o, vg: .5 } };
  };
}
// ---------- down into the ball: past the atoms, to a tiny creature in front of a huge wall ----------
export function dive17(f) {
  const w = small(f, { nd: 14 }), { s, c } = w, n = 420, S = swarm(s, n, { cols: [0xf0882a, 0xf4a850, 0xd86a20, 0xf8d8a0], sh: false, q: 26, q2: 20 }), r = rng(6), U = [...Array(n)].map(() => { const a = r() * TAU, R = 1.3 + 4.2 * Math.sqrt(r()); return [Math.cos(a) * R, 1.4 + Math.sin(a) * R, r()]; }), A = tiny(), B = wallB(); s.add(A, B); B.position.set(0, 0, -5.0);
  return (t, T) => {                       // T: a, s (the small world), e
    const z = lin(T.a, T.e, t), g = io(lin(T.a, T.s + .5, t)), zc = lerp(26, 6.0, g); w.mv(t); U.forEach(([x, y, d], i) => { const Z = 24 - 26 * d, ds = zc - Z, q = V(x + .06 * n1(t * 3 + i, 1), y + .06 * n1(t * 3 + i, 2), Z); S.put(i, q, .52 * ss(.1, 1.0, ds) * (Z > 4.5 ? 1 : 0) * (1 - ss(.75, 1, g)), .0); }); S.done(); A.position.set(0, .72 + .05 * Math.sin(t * 3), 0); A.scale.setScalar(.9); A.act(t, { gx: .2 * Math.sin(t * 2), gy: .1, m: { open: .1, sm: .7 } }); A.halo.visible = false; B.act(t, { open: .75, sq: 0, gy: -.5, m: { open: .02, sm: -.2 } }); L.aim(c, [lerp(-.6, .8, z), lerp(1.4, 1.5, z), zc], [0, lerp(1.4, 1.75, g), -3], lerp(.25, -.02, g), .05, t); return { s, c, o: { ...UO, vg: .6 } };
  };
}
// ---------- "No one passes through me, ever!" ----------
export function never17(f) {
  const w = small(f), { s, c } = w, B = wallB(), A = tiny(); s.add(A, B);
  return (t, T) => {                       // T: a, q, q2, n (no one), e
    const z = lin(T.a, T.e, t), k = ss(T.n - .15, T.n + .15, t); w.mv(t); B.act(t, { open: .85, sq: .08, gx: .25, gy: -.35, tilt: -.25 * k, m: talk(t, T.q, T.q2, .3, 8), hl: [-1.25 - .15 * k, lerp(-.55, -.15, k), .55], hr: [1.25 + .15 * k, lerp(-.55, -.15, k), .55] }); B.rotation.z = .015 * Math.sin(t * 8) * k; B.scale.setScalar(1 + .03 * k); A.position.set(1.75, .60, 2.9); A.scale.setScalar(.72); A.act(t, { turn: PI + .55, gy: .4, m: { open: .05, sm: -.2 } }); A.halo.visible = false; L.aim(c, [lerp(2.9, 1.6, io(z)), lerp(1.0, 1.5, z), lerp(7.6, 6.8, z)], [lerp(.4, .2, z), lerp(2.1, 2.2, z), 0], lerp(.06, -.03, z), .05, t); return { s, c, o: UO };
  };
}
// ---------- "Hello, wall... I am behind you!" ----------
export function hello17(f) {
  const w = small(f), { s, c } = w, B = wallB(), A = tiny(), h = splat(s, 0xffd080); s.add(A, B);
  return (t, T) => {                       // T: a, q, q2, b (behind you), e
    const z = lin(T.a, T.e, t), y = t - T.b, tn = back(lin(T.b + .15, T.b + .75, t), 1.3); w.mv(t); B.rotation.y = PI * (1 - tn) + .06 * Math.sin(t * 30) * bump(T.b, T.b + .4, t); B.position.set(-.5, .12 * bump(T.b + .1, T.b + .7, t), -1.6); const g = ss(T.b + .5, T.b + .8, t); B.act(t, { open: lerp(.8, 1.25, g), gx: .35 * g, gy: -.35, m: { open: .1 + .6 * g, sm: -.1 }, hl: [-1.2, lerp(-.42, .55, g), .6], hr: [1.2, lerp(-.42, .55, g), .6] }); const pp = back(lin(T.a + .05, T.a + .45, t), 1.8), wv = .16 * Math.sin(t * 11); A.position.set(1.55, .66 + .08 * Math.abs(Math.sin(t * 5)), 1.7); A.scale.setScalar(.92 * Math.max(.001, pp)); A.act(t, { turn: lerp(-.1, -.35, ss(T.b, T.b + .4, t)), sq: .35, m: talk(t, T.q, T.q2, 1, 11), hr: [.95, .62 + wv, .30], cr: .05, rr: -.1 + wv, hl: [-.9, -.2, .3] }); h.position.set(1.55, .8, 1.0); h.scale.setScalar(3.6); h.material.color.setRGB(1, .8, .45).multiplyScalar(.35 * Math.exp(-(t - T.a) * 3) + .10); L.aim(c, [lerp(-1.4, 1.2, io(z)), lerp(1.2, 1.7, z), lerp(6.6, 7.6, z)], [lerp(.7, .35, z), lerp(1.3, 1.75, z), 0], lerp(-.05, .03, z), .05, t); return { s, c, o: UO };
  };
}
// ---------- title: the golden letters, and a small golden ball goes through them ----------
export function title17(f, J) {
  const w = dark(f, { k: 2.8, sk: .7, st: 1.1, ei: .8, p: [-5, 8, 8], sh: 14 }), { s, c } = w, lt = P.letters(J.title, 1.0, .65, AMB, { roughness: .30, metalness: .5, emissive: 0xff9a14, emissiveIntensity: .16, envMap: f.env(1.5, HOTENV, 0x5a3208), envMapIntensity: 1.3 }), S = sheet(s, J, { sx: .42, sz: .42, op: .95 }), A = tiny(), h = splat(s, 0xffd080); s.add(lt, A); lt.position.set(0, .75, -6); const k0 = lt.scale.x; S.position.set(0, -2.3, .5);
  return (t, T) => {                       // T: a, e
    const z = lin(T.a, T.e, t), y = t - T.a, u = lin(.1, T.e - T.a - .1, y); lt.scale.setScalar(k0 * (1 + .25 * Math.pow(1 - out(y / .5, 3), 1))); lt.rotation.y = lerp(-.10, .08, z); S.at(u, 1.0, t); const X0 = lerp(-5.4, 5.4, io(u)); A.position.set(X0, -1.35 + .1 * Math.sin(t * 6), .6); A.scale.setScalar(.62 * (1 - .85 * bump(.42, .58, u))); A.act(t, { turn: .5, sq: .4, gx: .4, m: { open: .3, sm: 1 } }); h.position.copy(A.position); h.scale.setScalar(3); h.material.color.setRGB(1, .8, .5).multiplyScalar(.25); L.aim(c, [lerp(-1.0, .6, z), lerp(.1, .7, z), lerp(10.9, 10.3, z)], [0, -.35, 0], lerp(.05, -.02, z), .04, t); return { s, c, o: { ex: 1.02, bloom: .30, vg: .56, sat: 1.12, con: .15, streak: .09, stc: 0xffc870, flash: .5 * Math.exp(-y * 6) } };
  };
}
// ---------- they come one after another: most of them bounce, now and then one is behind the wall ----------
export function cross17(f) {
  const w = small(f, { fov: 36 }), { s, c } = w, B = wallB({ W: 3.4, H: 3.2, D: .55, k: 1.4 }), n = 7, A = [...Array(n)].map(() => { const e = tiny(); e.halo.visible = false; s.add(e); return e; }), H = splat(s, 0xffd080); s.add(B); B.position.set(0, 0, 0); B.rotation.y = PI / 2;
  return (t, T) => {                       // T: a, h (they reach the wall), b (one is behind it), e
    const z = lin(T.a, T.e, t); w.mv(t); const t0 = T.h - .3, dt = (T.b - .25 - t0) / 3; let hit = 0; A.forEach((e, i) => { const th = t0 + (i - 0) * dt, y = t - th, go = i === 3, zz = [.3, -.7, 1.0, .35, -.4, 1.1, .1][i], x0 = -.72; let x, k = 1, tr = .35; if (y < 0) x = x0 + 3.4 * y; else if (!go) { x = x0 - 2.6 * y; tr = lerp(.35, -.8, ss(0, .25, y)); } else if (y < .28) { x = x0; k = 1 - ss(0, .10, y); } else { x = .85 + 1.5 * (y - .28); k = back(lin(.28, .55, y), 1.8); H.position.set(.9, .7, zz + .4); H.scale.setScalar(4); hit = Math.exp(-(y - .28) * 3); } if (Math.abs(y) < .16) hit = Math.max(hit, 0); e.position.set(x, .50 + .28 * Math.abs(Math.sin(y * 5.5)), zz); e.scale.setScalar(.58 * Math.max(.001, k) * (x > -9)); e.act(t, { turn: tr, st: -.16 * Math.exp(-Math.pow(y * 9, 2)), m: { open: go && y > .28 ? .6 : .15, sm: go && y > .28 ? 1 : y > 0 ? -.4 : .5 }, hl: go && y > .3 ? [-.95, .6, .3] : undefined, hr: go && y > .3 ? [.95, .6, .3] : undefined }); }); H.material.color.setRGB(1, .82, .5).multiplyScalar(.6 * hit); B.act(t, { gx: .8 * ss(T.b, T.b + .3, t), open: .8, m: { open: .1, sm: 0 } }); L.aim(c, [lerp(-3.0, 1.6, io(z)), lerp(2.2, 2.0, z), lerp(8.6, 7.8, z)], [lerp(-1.3, .5, io(z)), 1.25, 0], lerp(.05, -.03, z), .05, t); return { s, c, o: UO };
  };
}
// ---------- the wall is whole: a magnifying glass looks everywhere ----------
export function nohole17(f) {
  const w = small(f, { nd: 14 }), { s, c } = w, B = wallB(), R = arm(s, 1, .34), mg = new THREE.Group(), rim = phys(0xf0a030, { roughness: .3, metalness: .4 }); s.add(B, mg); mesh(new THREE.TorusGeometry(.62, .065, 18, 80), rim, null, { to: mg }); mesh(new THREE.CircleGeometry(.60, 60), new THREE.MeshPhysicalMaterial({ color: 0xd8f8ff, transparent: true, opacity: .20, roughness: .03, clearcoat: 1, depthWrite: false }), null, { to: mg, cast: false }); mesh(new THREE.CapsuleGeometry(.085, .95, 8, 20).translate(0, -1.22, 0), phys(0x1c6a78, { roughness: .4 }), null, { to: mg });
  return (t, T) => {                       // T: a, h (no hole), e
    const z = lin(T.a, T.e, t), u = io(lin(T.a, T.e - .3, t)), a = lerp(-.4, 2.6, u), G = V(.15 + 1.25 * Math.sin(a), 1.75 + .35 * Math.sin(a * 2.2), 1.25), rz = -.45 + .12 * Math.sin(t * 2); w.mv(t); mg.position.copy(G); mg.rotation.set(-.12, 0, rz); const ax = V(-Math.sin(rz), Math.cos(rz), 0), gp = G.clone().addScaledVector(ax, -1.35); hold(R, { p: gp.toArray(), R: .085, ax: ax.toArray(), fw: [-.55, .25, -.75], pl: [-.75, 0, -.5], c: .80, th: .28 }); B.act(t, { gx: cl((G.x) * .6, -1, 1), gy: -.75, open: .9, sq: .05 + .2 * ss(T.h, T.h + .3, t), m: { open: .08 + .10 * Math.abs(Math.sin(t * 7)), sm: .9 * ss(T.h - .1, T.h + .3, t) }, hl: [-1.2, -.3, .55], hr: [1.2, -.3, .55] }); L.aim(c, [lerp(-1.6, 1.0, io(z)), lerp(1.7, 1.9, z), lerp(7.6, 6.9, z)], [lerp(-.1, .2, z), 1.65, 0], lerp(-.05, .03, z), .045, t); return { s, c, o: UO };
  };
}
// the wave scenes share one clock: u = the time of the computed wave
const water = (f, J, o = {}) => { const w = dark(f, { k: 2.4, sk: .55, st: 1.0, ei: .8, p: [-5, 9, 6], sh: 10 }), S = sheet(w.s, J, { sx: .36, sz: .42, ...o }), G = glassWall(w.s, .30, 3.0, 7.4, { p: [0, .55, 0], op: o.gop ?? .40 }), h = splat(w.s, 0xffc870); return { ...w, S, G, h, o: { ex: 1.02, bloom: .30, vg: .56, sat: 1.14, con: .15, streak: .08, stc: 0xffd890 } }; };
// ---------- "it is a wave": the ball melts into a wave that sets off ----------
export function wave17(f, J) {
  const w = water(f, J), { s, c, S, h } = w, A = tiny(); s.add(A);
  return (t, T) => {                       // T: a, b (not only a ball), v (a wave), e
    const z = lin(T.a, T.e, t), g = ss(T.v - .35, T.v + .15, t), u = lerp(0, .22, Math.max(0, lin(T.v - .1, T.e, t))), x = -12 * .36 + 2.6 * 10 * u * .36; S.at(u, 1.5 * g, t, g); A.position.set(-4.3, .72 + .06 * Math.sin(t * 3) - .75 * g, 0); A.scale.set(.95 * (1 + .9 * g), Math.max(.001, .95 * (1 - g)), .95 * (1 + .9 * g)); A.visible = g < .98; A.act(t, { turn: .35, gx: .3 * Math.sin(t * 2.2), open: 1.05, m: { open: .12 + .2 * bump(T.b, T.v, t), sm: .2 }, hl: [-.95, .2 * Math.sin(t * 3), .3], hr: [.95, -.2 * Math.sin(t * 3), .3] }); h.position.set(x, .6, 0); h.scale.setScalar(4.5); h.material.color.setRGB(1, .78, .4).multiplyScalar(.12 + .5 * bump(T.v - .3, T.v + .5, t)); L.aim(c, [lerp(-7.0, -3.4, io(z)), lerp(1.4, 2.7, z), lerp(5.2, 6.6, z)], [lerp(-4.0, -2.6, io(z)), lerp(.7, .2, z), 0], lerp(.06, -.03, z), .05, t); return { s, c, o: w.o };
  };
}
// ---------- the wave does not stop at the wall: inside it grows weaker ----------
export function fade17(f, J) {
  const w = water(f, J, { gop: .30 }), { s, c, S, h, G } = w;
  return (t, T) => {                       // T: a, w (weaker), i (inside), e
    const z = lin(T.a, T.e, t), u = lerp(.24, .60, lin(T.a, T.e, t)); S.at(u, 1.5, t); G.material.emissiveIntensity = .3 + .5 * ss(T.w - .2, T.i, t); h.position.set(-.3, .5, 0); h.scale.setScalar(5); h.material.color.setRGB(1, .8, .45).multiplyScalar(.28 * ss(T.a, T.w, t)); L.aim(c, [lerp(-4.6, -.9, io(z)), lerp(2.4, 2.0, z), lerp(6.4, 4.4, z)], [lerp(-1.6, .1, io(z)), lerp(.3, .25, z), 0], lerp(.05, -.03, z), .05, t); return { s, c, o: w.o };
  };
}
// ---------- a thin wall: something is left on the other side ----------
export function thin17(f, J) {
  const w = water(f, J), { s, c, S, h, G } = w;
  return (t, T) => {                       // T: a, n (thin), l (something is left), e
    const z = lin(T.a, T.e, t), u = lerp(.50, 1, lin(T.a, T.e, t)), xr = Math.max(0, 2.6 * 10 * (u - .47) * .36); S.at(u, 1.5, t); G.material.opacity = .40; h.position.set(xr, .5, 0); h.scale.setScalar(5); h.material.color.setRGB(1, .8, .45).multiplyScalar(.45 * ss(T.l - .3, T.l + .3, t)); L.aim(c, [lerp(-1.4, 5.0, io(z)), lerp(3.0, 2.1, z), lerp(6.6, 5.8, z)], [lerp(-.2, 2.4, io(z)), lerp(.1, .2, z), 0], lerp(.05, -.03, z), .05, t); return { s, c, o: w.o };
  };
}
// ---------- and sometimes we find it there ----------
export function find17(f, J) {
  const w = water(f, J), { s, c, S, h } = w, A = tiny(), R = [0, 1, 2].map(() => { const x = new Ribbon(80, 0xffe0a0, { k: 1.3, core: .8 }); s.add(x.o); return x; }); s.add(A);
  return (t, T) => {                       // T: a, f (we find it), e
    const z = lin(T.a, T.e, t), g = ss(T.f - .1, T.f + .15, t), y = t - T.f, x = 3.4; S.at(lerp(.90, 1, lin(T.a, T.f, t)), 1.5 * (1 - g), t, 1 - g); const k = back(lin(T.f - .02, T.f + .35, t), 2.0); A.visible = t > T.f - .02; A.scale.setScalar(Math.max(.001, .95 * k)); A.position.set(x, .75 + .35 * Math.abs(Math.sin(Math.max(0, y) * 5.5)), .3); A.act(t, { turn: -.15, sq: .4, m: { open: .5, sm: 1 }, hl: [-1.0, .65 + .1 * Math.sin(t * 9), .3], hr: [1.0, .65 - .1 * Math.sin(t * 9), .3] }); R.forEach((q, i) => q.set(v => { const a = v * TAU, r0 = .4 + Math.max(0, y - i * .15) * 3.6; return [x + Math.cos(a) * r0, .12, .3 + Math.sin(a) * r0, y > i * .15 ? .7 * Math.exp(-(y - i * .15) * 2.4) : 0]; }, .06, c.position)); h.position.set(x, .7, 0); h.scale.setScalar(5); h.material.color.setRGB(1, .8, .45).multiplyScalar(.22 + .8 * Math.exp(-Math.abs(y) * 5)); L.aim(c, [lerp(1.8, 4.2, io(z)), lerp(2.0, 1.3, z), lerp(6.8, 5.2, z)], [lerp(2.2, 3.1, io(z)), .75, 0], lerp(-.05, .03, z), .05, t); return { s, c, o: w.o };
  };
}
// ---------- "You don't believe it? Ask the Sun!" ----------
export function sun17(f) {
  const s = new THREE.Scene(), c = L.cam(38, 900); s.add(X.starSky ? X.starSky(f) : L.sky(0x02060c, 0x0a1c2c, 0x02060c)); s.environment = f.env(.7, [0xffc070, 0x6fc4d8], 0x0a0c12); s.environmentIntensity = .5; const S = sol(s, 5.2, { k: .66, hk: .34, loops: 30 }), A = tiny(), pl = L.sun(s, 0xffb868, 3.4, [4, 4, -8]); L.sun(s, 0x7fd0e0, 2.2, [-6, 3, 8]); s.add(A); S.position.set(2.6, .6, -11); const st = L.cloud(700, .05, { k: .7 }); { const p = st.geometry.attributes.position, r = rng(4); for (let i = 0; i < p.count; i++) p.setXYZ(i, (r() - .5) * 120, (r() - .5) * 60, -50 - 30 * r()); } s.add(st);
  return (t, T) => {                       // T: a, s (the Sun), e
    const z = lin(T.a, T.e, t), g = ss(T.s - .35, T.s, t); S.act(t, c.position); S.rotation.y = t * .05; A.position.set(-2.3, -.75 + .10 * Math.sin(t * 2.4), 0); A.scale.setScalar(.95); A.act(t, { turn: lerp(.1, .95, g), nod: -.12 * g, sq: .2, m: { open: .15 + .35 * g, sm: .9 }, hr: [lerp(.92, 1.0, g), lerp(-.18, .42, g), lerp(.3, -.1, g)], cr: .08, hl: [-.9, -.2, .3] }); L.aim(c, [lerp(-2.6, -.6, io(z)), lerp(-.4, .3, z), lerp(5.6, 7.4, z)], [lerp(-1.5, .6, io(z)), lerp(-.3, .3, z), -3], lerp(.07, -.03, z), .05, t); return { s, c, o: { ex: 1.0, bloom: .34, vg: .55, sat: 1.12, con: .15, streak: .10, stc: 0xffb860 } };
  };
}
