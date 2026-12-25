import { hand, place, hold } from './hand.js';
import { THREE, RoundedBoxGeometry, V, C, mesh, phys, glow, PI, TAU, cl, lerp, ss, n1, ADD, cloud, H, dotTex } from './lib.js';
const G = (...c) => { const g = new THREE.Group(); c.forEach(x => g.add(x)); return g; };
// one glossy cartoon eye with lids. local: looks to +z
function eye(r, lidMat, iris) {
  const g = G(), e = G(); g.add(e); e.scale.set(1, 1.18, .62);
  mesh(new THREE.SphereGeometry(r, 40, 30), phys(0xffffff, { roughness: .12, clearcoat: 1, emissive: 0xe8f2ff, emissiveIntensity: .3 }), null, { to: e });
  const p = G(); e.add(p); const cap = (k, m, z) => { const t = Math.asin(k); const x = mesh(new THREE.SphereGeometry(r * z, 32, 12, 0, TAU, 0, t).rotateX(PI / 2), m, null, { to: p, cast: false }); return x; };
  if (iris) cap(.72, phys(iris, { roughness: .2, clearcoat: 1 }), 1.012); const pu = cap(iris ? .46 : .6, phys(0x07090f, { roughness: .08, clearcoat: 1 }), 1.024);
  const hl = mesh(new THREE.SphereGeometry(r * .17, 12, 10), glow(0xffffff, 1.6, { transparent: false }), [-r * .3, r * .36, r * .93], { to: e, cast: false, rec: false }), h2 = mesh(new THREE.SphereGeometry(r * .075, 10, 8), glow(0xffffff, 1.3, { transparent: false }), [r * .24, -r * .26, r * .97], { to: e, cast: false, rec: false });
  const lid = s => { const q = G(); mesh(new THREE.SphereGeometry(r * 1.12, 36, 18, 0, TAU, 0, PI / 2), lidMat, null, { to: q }); e.add(q); return q; };
  const up = lid(), lo = lid();
  // o = open 0..1, sq = lower lid 0..1 (smile), gx,gy = gaze, tl = tilt of the upper lid (+ = angry for the left eye)
  g.pose = (o, sq = 0, gx = 0, gy = 0, tl = 0, ps = 1) => { up.rotation.set(lerp(1.62, -.98, o), 0, tl); lo.rotation.set(PI - lerp(1.5, -.95, 1 - sq * .8), 0, 0); lo.visible = sq > .02 || o < .1; p.rotation.set(-gy * .55, gx * .6, 0); pu.scale.set(ps, ps, 1); hl.position.x = -r * .3 + gx * r * .12; };
  g.pose(1); return g;
}
function mouthPatch(r, w = 1.25, h = 1.0) {
  const c = document.createElement('canvas'); c.width = 512; c.height = 420; const x = c.getContext('2d'), t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const g = new THREE.SphereGeometry(r, 40, 30, PI / 2 - w / 2, w, PI / 2 - .12, h * .82); const m = mesh(g, new THREE.MeshStandardMaterial({ map: t, emissiveMap: t, emissive: 0xffffff, emissiveIntensity: .45, transparent: true, roughness: .3, depthWrite: false }), null, { cast: false, rec: false }); m.renderOrder = 3;
  // open 0..1, sm -1..1 smile, wd width factor, tg tongue 0..1, teeth
  m.draw = ({ open = 0, sm = .6, wd = 1, tg = 0, blob = 0 }) => {
    x.clearRect(0, 0, 512, 420); const cx = 256, cy = 150, a = 150 * wd, d = sm * 62; x.lineCap = x.lineJoin = 'round';
    if (blob > 0) { x.fillStyle = '#3b0d14'; x.beginPath(); x.ellipse(cx, cy + 40, 62 + 30 * blob, 40 + 95 * blob, 0, 0, TAU); x.fill(); x.save(); x.clip(); x.fillStyle = '#e8604c'; x.beginPath(); x.ellipse(cx, cy + 60 + 120 * blob, 70, 60, 0, 0, TAU); x.fill(); x.restore(); t.needsUpdate = true; return; }
    const top = () => { x.moveTo(cx - a, cy - d * .55); x.quadraticCurveTo(cx, cy + d * .9, cx + a, cy - d * .55); };
    if (open < .04) { x.beginPath(); top(); x.lineWidth = 17; x.strokeStyle = '#0a1c33'; x.stroke(); }
    else { const L = 40 + 210 * open; x.beginPath(); top(); x.bezierCurveTo(cx + a * .8, cy + L * .95, cx - a * .8, cy + L * .95, cx - a, cy - d * .55); x.closePath(); x.fillStyle = '#3b0d14'; x.fill(); x.save(); x.clip();
      x.fillStyle = '#ffffff'; x.beginPath(); x.ellipse(cx, cy - d * .1 - 2, a * .8, 34 + 14 * open, 0, 0, TAU); x.fill(); x.fillStyle = '#e8604c'; x.beginPath(); x.ellipse(cx, cy + L * .82, a * .55, L * .34, 0, 0, TAU); x.fill(); x.restore(); x.beginPath(); top(); x.bezierCurveTo(cx + a * .8, cy + L * .95, cx - a * .8, cy + L * .95, cx - a, cy - d * .55); x.closePath(); x.lineWidth = 11; x.strokeStyle = '#0a1c33'; x.stroke(); }
    if (tg > 0) { x.fillStyle = '#ef6a55'; x.strokeStyle = '#8c2a22'; x.lineWidth = 7; const L = 170 * tg; x.beginPath(); x.moveTo(cx - 6, cy + 14); x.bezierCurveTo(cx - 14, cy + L * 1.1, cx + 104, cy + L * 1.1, cx + 92, cy + 12); x.closePath(); x.fill(); x.stroke(); x.beginPath(); x.moveTo(cx + 43, cy + 22); x.lineTo(cx + 44, cy + L * .55); x.stroke(); }
    t.needsUpdate = true;
  }; return m;
}
// white glove with three fingers that can close; k: -1 = left hand, 1 = right hand of its owner
const glove = (r, m, k) => { const h = hand(k, r * .80, m, { n: 3, fr: .33 }); mesh(new THREE.SphereGeometry(r * .82, 28, 22), m, [0, r * .62, -r * .05], { to: h, s: [.95, .95, .62] }); mesh(new THREE.TorusGeometry(r * .50, r * .17, 12, 30).rotateX(PI / 2), m, [0, r * .02, 0], { to: h }); return h; };

export function electron(o = {}) {
  const R = .62, g = G(), b = G(); g.add(b); const col = o.col ?? 0x12b5f0;
  const skin = phys(col, { roughness: .22, clearcoat: 1, clearcoatRoughness: .08, emissive: o.em ?? 0x0560d8, emissiveIntensity: .55 }), rim = { value: C(o.rim ?? 0x9ff3ff) };
  skin.onBeforeCompile = s => { s.uniforms.rc = rim; s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 rc;').replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\nfloat fz=1.-abs(dot(normalize(vViewPosition),normal));totalEmissiveRadiance+=rc*pow(fz,2.6)*1.15;'); };
  mesh(new THREE.SphereGeometry(R, 72, 54), skin, null, { to: b });
  const lm = phys(o.lid ?? 0x0f9fdc, { roughness: .3, clearcoat: 1, emissive: o.em ?? 0x0460c8, emissiveIntensity: .4 }), face = G(); b.add(face); const E = [-1, 1].map(s => { const e = eye(.205, lm); e.position.set(s * .215, .15, .515); e.rotation.set(-.16, s * .32, 0); face.add(e); return e; });
  const mo = mouthPatch(R * 1.006); mo.rotation.x = .16; face.add(mo);
  // the minus sign: the badge of its charge
  const mi = mesh(new RoundedBoxGeometry(.24, .07, .06, 4, .028), glow(0xffffff, 2.6, { transparent: false }), [0, .452, .43], { to: face, cast: false, rec: false }); mi.rotation.x = -.8; mi.visible = !o.col;
  const hm = phys(0xffffff, { roughness: .3, clearcoat: .8, emissive: 0x9fd8ff, emissiveIntensity: .12 }), Hn = [-1, 1].map(s => { const h = glove(.15, hm, -s); g.add(h); return h; });
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: dotTex(), ...ADD, color: o.halo ?? 0x0d3f7a })); halo.scale.setScalar(4.2); halo.renderOrder = -1; g.add(halo); g.halo = halo;
  g.body = b; g.eyes = E; g.hands = Hn; g.mouth = mo; g.face = face; g.skin = skin;
  // p: open,sq,gx,gy,tilt, mouth{}, stretch, dir(angle of stretch), hl/hr hand positions, turn, nod
  g.act = (T, p = {}) => {
    const q = { open: 1, sq: 0, gx: 0, gy: 0, tilt: 0, st: 0, dir: 0, turn: 0, nod: 0, roll: 0, m: {}, ps: 1, blink: 1, ...p }; const bl = q.blink ? cl(1 - Math.max(0, 1 - Math.abs(((T * .37 + .2) % 1) - .5) * 60)) : 1;
    E[0].pose(q.open * bl, q.sq, q.gx, q.gy, q.tilt, q.ps); E[1].pose(q.open * bl, q.sq, q.gx, q.gy, -q.tilt, q.ps); mo.draw(q.m);
    b.rotation.set(q.nod, q.turn, q.roll); const s = 1 + q.st; b.scale.set(1 / Math.sqrt(s), s, 1 / Math.sqrt(s)); face.rotation.set(0, 0, 0);
    const bob = Math.sin(T * 5) * .03; Hn[0].position.set(...(q.hl || [-.92, -.18 + bob, .25])); Hn[1].position.set(...(q.hr || [.92, -.18 - bob, .25])); Hn[0].rotation.set(0, 0, q.rl ?? .35); Hn[1].rotation.set(0, 0, q.rr ?? -.35); [q.gl, q.gr].forEach((h, i) => { if (h) hold(Hn[i], h); else { Hn[i].set((i ? q.cr : q.cl) ?? .20); Hn[i].translateY(-.10); } });
  }; g.act(0); return g;
}

export function camera(o = {}) {                      // the little camera robot
  const g = G(), RT = G(), b = G(); g.add(RT); RT.add(b); const cream = phys(0xf3e6cf, { roughness: .3, clearcoat: 1, clearcoatRoughness: .15 }), teal = phys(0x14606b, { roughness: .62, clearcoat: .25 }), or = phys(0xff8a1f, { roughness: .3, clearcoat: 1 }), dark = phys(0x15181d, { roughness: .35, clearcoat: .8 }), steel = new THREE.MeshPhysicalMaterial({ color: 0xc9d2d8, metalness: 1, roughness: .22 });
  mesh(new RoundedBoxGeometry(1.9, 1.24, .82, 8, .2), cream, null, { to: b }); mesh(new RoundedBoxGeometry(1.93, .66, .85, 6, .1), teal, [0, -.06, 0], { to: b });
  mesh(new RoundedBoxGeometry(.78, .34, .52, 6, .11), cream, [0, .74, -.02], { to: b }); const fl = mesh(new RoundedBoxGeometry(.6, .2, .06, 4, .03), new THREE.MeshStandardMaterial({ color: 0xffffff, emissive: 0xfff2d8, emissiveIntensity: .25, roughness: .3 }), [0, .75, .24], { to: b, cast: false });
  mesh(new THREE.CylinderGeometry(.13, .14, .12, 32), or, [-.66, .68, 0], { to: b }); const dial = mesh(new THREE.CylinderGeometry(.17, .17, .13, 24), steel, [.64, .67, 0], { to: b }); mesh(new THREE.SphereGeometry(.05, 16, 12), or, [.74, .36, .42], { to: b });
  const pr = [[.5, 0], [.62, 0], [.66, .06], [.66, .26], [.6, .32], [.6, .46], [.56, .5], [.5, .5], [.47, .42], [.45, .2]].map(p => new THREE.Vector2(...p)); mesh(new THREE.LatheGeometry(pr, 64).rotateX(PI / 2), dark, [0, -.05, .38], { to: b }); mesh(new THREE.TorusGeometry(.605, .035, 14, 64), or, [0, -.05, .76], { to: b }); mesh(new THREE.TorusGeometry(.655, .02, 10, 64), steel, [0, -.05, .56], { to: b });
  const E = eye(.46, cream, 0x1fa3a8); E.position.set(0, -.05, .56); b.add(E);
  const limb = (m, r) => { const x = mesh(new THREE.BufferGeometry(), m, null, { to: RT }); x.set = (a, k, c) => { x.geometry.dispose(); x.geometry = new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(V(...a), V(...k), V(...c)), 14, r, 12); }; return x; };
  const A = [limb(dark, .06), limb(dark, .06)], L = [limb(dark, .07), limb(dark, .07)], hm = phys(0xffffff, { roughness: .35, clearcoat: .7 }), Hn = [-1, 1].map(s => { const h = glove(.17, hm, -s); RT.add(h); return h; });
  const F = [-1, 1].map(s => { const f = G(); mesh(new RoundedBoxGeometry(.36, .24, .56, 6, .11), or, [0, 0, .08], { to: f }); mesh(new RoundedBoxGeometry(.38, .07, .6, 4, .03), cream, [0, -.11, .08], { to: f }); RT.add(f); return f; });
  g.body = b; g.flash = fl; g.eye = E; g.hands = Hn; g.feet = F;
  // y=0 is the floor. p: bob, turn, nod, roll, open, sq, gx, gy, hl, hr, fl(flash 0..1), sq2 squash, step
  g.act = (T, p = {}) => {
    const q = { open: 1, sq: 0, gx: 0, gy: 0, turn: 0, nod: 0, roll: 0, y: 0, fl: 0, st: 0, lift: 0, step: 0, blink: 1, ps: 1, ...p }, br = Math.sin(T * 2.6) * .014, bl = q.blink ? cl(1 - Math.max(0, 1 - Math.abs(((T * .31 + .35) % 1) - .5) * 60)) : 1;
    b.position.set(0, 1.22 + br + q.y, 0); const tw = cl(q.turn, -.35, .35); RT.rotation.y = q.turn - tw; b.rotation.set(q.nod, tw, q.roll); const s = 1 + q.st + br * .4; b.scale.set(1 / Math.sqrt(s), s, 1 / Math.sqrt(s)); E.pose(q.open * bl, q.sq, q.gx, q.gy, 0, q.ps); fl.material.emissiveIntensity = .25 + q.fl * 30; b.updateMatrix(); dial.rotation.y = T;
    const w = (x, y, z) => V(x, y, z).applyMatrix4(b.matrix).toArray(), hl = q.hl || [-1.3, .78 + br * 2, .32], hr = q.hr || [1.3, .78 - br * 2, .32];
    [[-1, hl], [1, hr]].forEach(([s, h0], i) => { const a = w(s * .93, -.1, 0), gp = i ? q.gr : q.gl, hd = Hn[i]; let h = h0; if (gp) h = hold(hd, gp).toArray(); A[i].set(a, [(a[0] + h[0]) / 2 + s * .28, Math.min(a[1], h[1]) - .12, (a[2] + h[2]) / 2], h); if (!gp) { hd.position.set(...h); hd.rotation.set(q.hx ?? 0, 0, (i ? q.rr : q.rl) ?? (i ? -.4 : .4)); hd.set((i ? q.cr : q.cl) ?? .20); } });
    [-1, 1].forEach((s, i) => { const ph = q.step * TAU + (i ? PI : 0), sw = q.step ? Math.sin(ph) * .34 : 0, up = q.step ? Math.max(0, Math.cos(ph)) * .22 : 0, f = [s * .42, .13 + up + q.lift, sw]; F[i].position.set(...f); F[i].rotation.set(-sw * .5, s * .12, 0); const a = w(s * .4, -.58, 0); L[i].set(a, [(a[0] + f[0]) / 2, (a[1] + f[1]) / 2, (a[2] + f[2]) / 2 + .1], [f[0], f[1] + .08, f[2]]); });
  }; g.act(0); return g;
}

// the nucleus of hydrogen is one single proton: a warm glowing ball
export function nucleus(r = .34) {
  const g = G(), R = r * 1.75, m = phys(0xff7a1c, { roughness: .2, clearcoat: 1, clearcoatRoughness: .06, emissive: 0xff4a00, emissiveIntensity: .75 }), rim = { value: C(0xffe0a0) }, inn = G(); g.add(inn);
  m.onBeforeCompile = s => { s.uniforms.rc = rim; s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 rc;').replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\nfloat fz=1.-abs(dot(normalize(vViewPosition),normal));totalEmissiveRadiance+=rc*pow(fz,2.4)*1.1;'); };
  mesh(new THREE.SphereGeometry(R, 64, 48), m, null, { to: inn }); const h = new THREE.Sprite(new THREE.SpriteMaterial({ map: dotTex(), ...ADD, color: 0x642a06 })); h.scale.setScalar(r * 15); g.add(h); g.halo = h; g.act = T => { const s = 1 + Math.sin(T * 7) * .03; inn.scale.setScalar(s); }; return g;
}
