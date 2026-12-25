// goat.js: a small cartoon goat with real-looking hair, jointed legs that stay planted while it walks, chewing jaw. Local: walks to +z, feet at y = 0, metres.
import * as L from './lib.js'; import { eye } from './chars.js';
const { THREE, V, C, PI, TAU, cl, lerp, ss, n1, mesh, phys } = L;
export const G = (...c) => { const g = new THREE.Group(); c.forEach(x => g.add(x)); return g; };
// a smooth lump: f(x, y, z) moves the points of a unit ball; normals are joined over the seam and at the two tips
export function lump(f, w = 40, h = 28) {
  const g = new THREE.SphereGeometry(1, w, h), p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setXYZ(i, ...f(p.getX(i), p.getY(i), p.getZ(i)));
  g.computeVertexNormals(); const n = g.attributes.normal, join = I => { const v = V(); I.forEach(i => v.add(V(n.getX(i), n.getY(i), n.getZ(i)))); v.normalize(); I.forEach(i => n.setXYZ(i, v.x, v.y, v.z)); }, row = j => Array.from({ length: w + 1 }, (_, i) => j * (w + 1) + i);
  for (let j = 1; j < h; j++) join([j * (w + 1), j * (w + 1) + w]); join(row(0)); join(row(h)); return g;
}
export const ball = (a, b, c) => lump((x, y, z) => [x * a, y * b, z * c]);
const HAIR = 'float ha(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.x+p.y)*p.z);}float hn(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(ha(i),ha(i+vec3(1,0,0)),f.x),mix(ha(i+vec3(0,1,0)),ha(i+vec3(1,1,0)),f.x),f.y),mix(mix(ha(i+vec3(0,0,1)),ha(i+vec3(1,0,1)),f.x),mix(ha(i+vec3(0,1,1)),ha(i+vec3(1,1,1)),f.x),f.y),f.z);}';
export const rim = { c: { value: C(0xffc27a) }, k: { value: .8 } };           // light that comes through the ends of the hair
// hair = the same lump drawn N times, a little larger each time; every hair keeps its place, so only its cross-section is drawn on each layer
export function furry(geo, to, o = {}) {
  const N = o.n ?? 13, u = { fl: { value: o.len ?? .03 }, fn: { value: N }, fd: { value: V(...(o.lay || [0, -.55, -.5])) }, de: { value: o.dens ?? 105 }, c2: { value: C(o.col2 ?? 0x7d4f2f) }, pt: { value: new THREE.Vector4(...(o.patch || [9, 9, 9, .1])) }, rc: rim.c, rk: rim.k };
  const m = new THREE.MeshLambertMaterial({ color: o.col ?? 0xefe5d3 }); m.alphaToCoverage = true; m.customProgramCacheKey = () => 'fur' + (o.base ? 1 : 0); m.onBeforeCompile = s => {
    Object.assign(s.uniforms, u); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vR;varying float vH;uniform float fl,fn;uniform vec3 fd;').replace('#include <begin_vertex>', 'vR=position;vH=(float(gl_InstanceID)+.0)/(fn-1.);vec3 transformed=position+normalize(normal+fd*vH*1.1)*fl*vH;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vR;varying float vH;uniform float de,rk;uniform vec3 c2,rc;uniform vec4 pt;' + HAIR).replace('#include <color_fragment>', `#include <color_fragment>
vec3 hw=vR+.013*vec3(hn(vR*41.)-.5,hn(vR*41.+9.)-.5,hn(vR*41.+17.)-.5)*2.;vec3 hq=mat3(.79,.41,-.45,-.61,.60,-.52,.06,.69,.72)*hw*de,hi=floor(hq);float hr=ha(hi),cl2=hn(vR*26.);vec3 hf=fract(hq)-.5-(vec3(ha(hi+3.1),ha(hi+5.7),ha(hi+9.2))-.5)*.35;float hl=(.45+.55*hr)*(.62+.55*cl2),th=1.-vH/hl;float rd=.62*sqrt(max(th,0.)),dd=length(hf);
float al=vH<.001?1.:smoothstep(rd+.10,rd-.06,dd)*step(0.,th);if(al<.05)discard;diffuseColor.a=al;
float pk=smoothstep(pt.w*1.05,pt.w*.85,length(vR-pt.xyz)+.10*(hn(vR*14.)-.5));diffuseColor.rgb=mix(diffuseColor.rgb,c2,pk);diffuseColor.rgb*=mix(.52,1.12,smoothstep(0.,.8,vH/hl))*(.88+.24*hr)*(.9+.2*cl2);`)
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\nfloat fz=1.-abs(dot(normalize(vViewPosition),normal));totalEmissiveRadiance+=rc*diffuseColor.rgb*pow(fz,2.2)*vH*rk;');
  };
  const sh = new THREE.InstancedMesh(geo, m, N), I = new THREE.Matrix4(); for (let i = 0; i < N; i++) sh.setMatrixAt(i, I); sh.frustumCulled = false; sh.castShadow = false; sh.receiveShadow = true; const b = new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ color: 0x8f8472 })); b.castShadow = true; b.receiveShadow = false; b.scale.setScalar(.985); const q = G(sh, b); if (o.p) q.position.set(...o.p); if (o.r) q.rotation.set(...o.r); to.add(q); q.u = u; return q;
}
// tapered bent tube: f(u) -> [x, y, z, radius]
export function horn(f, n = 40, m = 14) {
  const P = [], I = [], a = Array.from({ length: n + 1 }, (_, i) => f(i / n)); let up = V(1, 0, 0); for (let i = 0; i <= n; i++) { const p = V(...a[i]), t = V(...a[Math.min(n, i + 1)]).sub(V(...a[Math.max(0, i - 1)])).normalize(), s = V().crossVectors(t, up).normalize(); up = V().crossVectors(s, t).normalize(); for (let j = 0; j <= m; j++) { const c = j / m * TAU, r = a[i][3]; P.push(p.x + r * (Math.cos(c) * up.x + Math.sin(c) * s.x), p.y + r * (Math.cos(c) * up.y + Math.sin(c) * s.y), p.z + r * (Math.cos(c) * up.z + Math.sin(c) * s.z)); if (i < n && j < m) { const k = i * (m + 1) + j; I.push(k, k + 1, k + m + 1, k + 1, k + m + 2, k + m + 1); } } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); return g;
}
const L1 = .215, L2 = .235, HF = .05;                                          // thigh, shin, hoof
export function goat() {
  const g = G(), root = G(), body = G(); g.add(root); root.add(body); const BR = 0x7a4b2b, skin = phys(0xd9a08c, { roughness: .5, clearcoat: .3 }), dark = phys(0x2c2420, { roughness: .42, clearcoat: .5 }), hornM = phys(0x6d5b48, { roughness: .5, clearcoat: .35, side: THREE.DoubleSide });
  furry(lump((x, y, z) => [x * .215 * (1 + .10 * z) * (1 - .10 * y), y * (y > 0 ? .205 : .235) + .018 * Math.cos(z * 2.2), z * .44]), body, { len: .045, patch: [0, .12, -.27, .30], col2: BR });
  const tail = G(); tail.position.set(0, .15, -.42); tail.rotation.x = -2.35; body.add(tail); furry(ball(.034, .085, .028), tail, { len: .035, p: [0, -.06, 0], col: 0x7a4b2b, lay: [0, -1, 0], n: 10 });
  // neck and head
  const neck = G(); neck.position.set(0, .07, .33); body.add(neck); furry(lump((x, y, z) => [x * lerp(.135, .092, (y + 1) / 2), y * .235, z * lerp(.165, .10, (y + 1) / 2)]), neck, { len: .045, p: [0, .14, .055], r: [.36, 0, 0], lay: [0, -.9, -.1] });
  const head = G(); head.position.set(0, .335, .135); neck.add(head); const H = { patch: [.12, .09, .05, .115], col2: BR };
  furry(lump((x, y, z) => [x * .118, y * .125, z * .145]), head, { len: .024, lay: [0, .1, -.8], ...H }); furry(lump((x, y, z) => [x * lerp(.093, .070, (z + 1) / 2), y * lerp(.083, .060, (z + 1) / 2), z * .15]), head, { len: .013, dens: 150, p: [0, -.048, .145], r: [.16, 0, 0], lay: [0, .1, -.9], n: 9 });
  mesh(ball(.050, .036, .030), skin, [0, -.040, .288], { to: head, r: [.25, 0, 0] }); [-1, 1].forEach(s => mesh(ball(.0085, .006, .006), dark, [s * .021, -.034, .3155], { to: head, cast: false, r: [0, 0, s * .5] }));
  const jaw = G(); jaw.position.set(0, -.095, .07); head.add(jaw); furry(lump((x, y, z) => [x * lerp(.066, .050, (z + 1) / 2), y * .034, z * .118]), jaw, { len: .013, dens: 150, p: [0, -.012, .105], n: 9, lay: [0, -.2, -.8] }); mesh(ball(.040, .010, .05), phys(0x7a2e2a, { roughness: .5 }), [0, .016, .15], { to: jaw, cast: false });
  furry(lump((x, y, z) => [x * .028 * (1 - .5 * (1 - y) / 2), y * .062, z * .026 * (1 - .5 * (1 - y) / 2)]), jaw, { len: .035, p: [0, -.075, .135], lay: [0, -1.4, -.1], n: 12 });
  furry(ball(.05, .035, .05), head, { len: .055, p: [0, .115, .035], lay: [0, .1, 1.3], n: 12, col: 0xf3ead9 });
  const lid = phys(0xd8c3a5, { roughness: .7, clearcoat: .1 }), E = [-1, 1].map(s => { const e = eye(.047, lid, 0xd9962a, .46); e.position.set(s * .079, .030, .088); e.rotation.set(-.06, s * .62, 0); head.add(e); return e; });
  const EA = [-1, 1].map(s => { const e = G(); e.position.set(s * .098, .058, -.025); head.add(e); furry(lump((x, y, z) => [s * (x * .088 + .082), y * .036 * (1 - .45 * Math.abs(x)), z * .013 - .012 * x * x]), e, { len: .014, dens: 150, n: 8, lay: [s * .8, -.2, 0], col: 0xe6d9c4 }); mesh(lump((x, y, z) => [s * (x * .068 + .080), y * .022 * (1 - .5 * Math.abs(x)), z * .006 + .013]), skin, null, { to: e, cast: false }); return e; });
  [-1, 1].forEach(s => mesh(horn(u => { const a = -.25 + u * 1.75, R = .165; return [s * (.045 + .030 * u + .02 * u * u), .10 + R * Math.sin(a) + R * .25 - .0, -.005 - R * (1 - Math.cos(a)) + .0, lerp(.0255, .0045, Math.pow(u, .8)) * (1 + .07 * Math.sin(u * 62))]; }), hornM, null, { to: head }));
  // collar, bell, and the ring the rope is tied to
  const col = G(); col.position.set(0, .115, .045); col.rotation.x = .36; neck.add(col); mesh(new THREE.TorusGeometry(1, .16, 10, 48).rotateX(PI / 2), phys(0xb8372c, { roughness: .45, clearcoat: .5 }), null, { to: col, s: [.128, .10, .157] }); const bell = G(); bell.position.set(0, -.022, .154); col.add(bell); const gold = new THREE.MeshPhysicalMaterial({ color: 0xffc24a, metalness: 1, roughness: .22 }); mesh(ball(.024, .026, .024), gold, [0, -.022, 0], { to: bell }); mesh(new THREE.TorusGeometry(.0245, .004, 8, 30).rotateX(PI / 2), gold, [0, -.028, 0], { to: bell }); const ring = G(); ring.position.set(0, .012, -.157); col.add(ring);
  // legs: hip, knee; front knee bends forward, back knee backwards
  const LG = [[-.115, .26, 1], [.115, .26, 1], [-.118, -.27, 0], [.118, -.27, 0]].map(([x, z, fr]) => { const h = G(), k = G(); h.position.set(x, -.115, z); body.add(h); h.add(k); k.position.y = -L1; furry(fr ? lump((a, b, c) => [a * lerp(.036, .066, (b + 1) / 2), b * .15 - .075, c * lerp(.040, .085, (b + 1) / 2)]) : lump((a, b, c) => [a * lerp(.038, .080, (b + 1) / 2), b * .165 - .07, c * lerp(.042, .125, (b + 1) / 2) + .012 * (1 + b)]), h, { len: .026, lay: [0, -1, -.1], n: 10, ...(fr ? {} : { patch: [0, .10, -.02, .15], col2: BR }) });
    furry(lump((a, b, c) => [a * lerp(.033, .036, (b + 1) / 2), b * .132 - .115, c * lerp(.034, .041, (b + 1) / 2)]), k, { len: .016, lay: [0, -1, 0], n: 8, dens: 140 }); const hf = G(); hf.position.y = -L2; k.add(hf); [-1, 1].forEach(s => mesh(new THREE.CylinderGeometry(.018, .0235, HF, 14), dark, [s * .0145, -HF / 2 + .008, .008], { to: hf, s: [1, 1, 1.5] })); return { h, k, hf, fr, z }; });
  Object.assign(g, { root, body, neck, head, jaw, ring, bell, eyes: E, ears: EA, tail });
  // T time; s = way walked (m, may go back), v = speed, run 0..1, graze 0..1, chew 0..1, yaw/pitch of the head, gx gy gaze, sq smile of the lower lid, open lids, bite = open mouth
  g.pose = (T, p = {}) => {
    const q = { s: 0, run: 0, graze: 0, chew: 0, yaw: 0, pitch: 0, roll: 0, gx: 0, gy: 0, sq: 0, open: 1, bite: 0, lift: 1, ear: 0, tilt: 0, bend: 0, ps: 1, ...p }, lam = lerp(.58, 1.25, q.run), ph = q.s / lam, d = lerp(.62, .36, q.run), A = lam * d / 2, off = [[0, .06], [.5, .16], [.75, .56], [.25, .66]], hop = q.run * (.075 * Math.max(0, Math.sin(ph * TAU + 2.2)) - .02);
    const wb = (1 - q.run) * .008 * Math.cos(ph * TAU * 2) * q.lift; body.position.y = .600 + wb + hop; body.rotation.set(-q.run * .13 * Math.sin(ph * TAU + .6) + .05 * q.graze, 0, (1 - q.run) * .022 * Math.sin(ph * TAU) * q.lift + q.roll);
    LG.forEach((l, i) => { const x = ((ph + lerp(...off[i], q.run)) % 1 + 1) % 1; let fz, fy = 0; if (x < d) fz = lerp(A, -A, x / d); else { const u = (x - d) / (1 - d); fz = lerp(-A, A, u * u * (3 - 2 * u)); fy = Math.sin(PI * u) * lerp(.075, .15, q.run) * q.lift; }
      // foot in the body's frame (the body may tilt): hip height above ground
      const c = Math.cos(body.rotation.x), s = Math.sin(body.rotation.x), hy = body.position.y + (-.115 * c - l.z * s), hz = -.115 * s + l.z * c, ty = fy + HF - .008 - hy, tz = l.z + fz * .92 - hz, y = ty * c + tz * s, z = -ty * s + tz * c, D = cl(Math.hypot(y, z), .12, L1 + L2 - .002), a = Math.atan2(z, -y), b = Math.acos(cl((L1 * L1 + D * D - L2 * L2) / (2 * L1 * D), -1, 1)), e = PI - Math.acos(cl((L1 * L1 + L2 * L2 - D * D) / (2 * L1 * L2), -1, 1)), sg = l.fr ? 1 : -1; l.h.rotation.x = -(a + sg * b); l.k.rotation.x = sg * e; l.hf.rotation.x = -(l.h.rotation.x + l.k.rotation.x) - body.rotation.x + (fy > 0 ? sg * .0 + .5 * fy / .1 * .6 : 0); });
    const nb = (1 - q.run) * .05 * Math.sin(ph * TAU * 2 + .8) * q.lift * (1 - q.graze), ch = q.chew * T * 9; neck.rotation.set(lerp(.10 + nb + q.run * .25, 1.62, q.graze), q.yaw * .4, 0); head.rotation.set(lerp(.16 - nb * .8 - q.run * .15, .10, q.graze) + q.pitch, q.yaw * .6, q.tilt);
    jaw.rotation.set(.05 * q.chew * (1 + Math.sin(ch)) + q.bite * .42, 0, 0); jaw.position.x = .012 * q.chew * Math.cos(ch); const bl = cl(1 - Math.max(0, 1 - Math.abs(((T * .31 + .15) % 1) - .5) * 55)); E.forEach((e, i) => e.pose(q.open * bl, q.sq, q.gx * (i ? 1 : 1), q.gy, 0, q.ps));
    EA.forEach((e, i) => { const s = i ? 1 : -1, fl = Math.pow(Math.max(0, n1(T * 1.7, 3 + i * 5)), 3) * 1.6; e.rotation.set(0, s * (.35 + q.run * .5), s * (-.22 + q.ear * .5 + fl * .5 + hop * 3 - nb)); }); tail.rotation.set(-2.35 + .1 * Math.sin(T * 3), 0, .35 * Math.sin(T * (6 + 6 * q.run)) * (.35 + .65 * Math.max(0, n1(T * .8, 9)))); bell.rotation.x = .3 * Math.sin(ph * TAU * 2) * q.lift;
  };
  g.pose(0); return g;
}
