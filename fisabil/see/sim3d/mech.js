// Reusable mechanics for the what-if episodes: rising fills, falling objects, crowds, low-poly animals, balloons.
// Every function takes the city handle C (window.C) and is deterministic in t.

/** A rising surface (honey, sand, chocolate, balls, foam...). Returns {mesh, set(h, t)}. */
export function fill(C, o) {
  const { THREE } = C;
  const geo = new THREE.PlaneGeometry(1600, 1600, 160, 160);
  geo.rotateX(-Math.PI / 2);
  const base = geo.attributes.position.array.slice();
  const M = o.physical ? THREE.MeshPhysicalMaterial : THREE.MeshStandardMaterial;
  const mat = new M(Object.assign({ color: o.color, roughness: o.rough ?? 0.8, metalness: 0 }, o.mat || {}));
  if (o.tex) { const t = o.tex(C); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(o.rep || 160, o.rep || 160);
    t.colorSpace = THREE.SRGBColorSpace; mat.map = t; }
  let colA = null, cBase, cCrest;
  if (o.crest) {
    colA = new Float32Array(base.length); geo.setAttribute('color', new THREE.BufferAttribute(colA, 3));
    mat.vertexColors = true; mat.color.set(0xffffff); cBase = new THREE.Color(o.color); cCrest = new THREE.Color(o.crest);
  }
  const mesh = new THREE.Mesh(geo, mat);
  mesh.receiveShadow = true; C.scene.add(mesh);
  const amp = o.amp ?? 0.25, wl = o.wl ?? 0.12, speed = o.speed ?? 0.4;
  return {
    mesh,
    set(h, t) {
      mesh.visible = h > 0.03;
      mesh.position.y = h - 0.1;
      if (amp > 0) {
        const p = geo.attributes.position.array;
        for (let i = 0; i < p.length; i += 3) {
          const x = base[i], z = base[i + 2];
          const w = Math.sin(x * wl + t * speed) * Math.cos(z * wl * 1.3 - t * speed * 0.7) + 0.5 * Math.sin((x + z) * wl * 2.1 + t * speed * 1.4);
          p[i + 1] = amp * w;
          if (colA) {
            const k = Math.max(0, Math.min(1, 0.5 + 0.5 * Math.sin(x * 0.09 + Math.sin(z * 0.05) * 3 + t * 0.2) * Math.cos(z * 0.07 - t * 0.1)));
            const kk = k * k * k;
            colA[i] = cBase.r + (cCrest.r - cBase.r) * kk; colA[i + 1] = cBase.g + (cCrest.g - cBase.g) * kk; colA[i + 2] = cBase.b + (cCrest.b - cBase.b) * kk;
          }
        }
        if (colA) geo.attributes.color.needsUpdate = true;
        geo.attributes.position.needsUpdate = true; geo.computeVertexNormals();
      }
      if (mat.map && o.flow) mat.map.offset.set(t * o.flow, t * o.flow * 0.6);
    },
  };
}

/** Canvas texture helper. */
export function canvasTex(C, size, draw) {
  const c = document.createElement('canvas'); c.width = c.height = size;
  draw(c.getContext('2d'), size);
  return new C.THREE.CanvasTexture(c);
}

/** Recolour the falling particles (petals by default). pal = [[r,g,b] 0..1, ...] */
export function flakeColors(C, pal) {
  const col = C.flakes.pts.geometry.attributes.color;
  for (let i = 0; i < col.count; i++) { const q = pal[i % pal.length]; col.setXYZ(i, q[0], q[1], q[2]); }
  col.needsUpdate = true;
}

/** Objects falling from the sky around the camera (InstancedMesh). rate 0..1 of N visible. */
export function rain(C, o) {
  const { THREE } = C;
  const N = o.N || 600;
  const im = new THREE.InstancedMesh(o.geo, o.mat, N);
  im.castShadow = true; im.frustumCulled = false; C.scene.add(im);
  const R = C.rng(o.seed || 9), S = [];
  for (let i = 0; i < N; i++) S.push([R(), R(), R(), R()]);
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), sc = new THREE.Vector3();
  return {
    im,
    set(rate, t, ground = 0, scale = 1) {
      const cp = C.camera.position, n = Math.floor(N * rate), box = o.box || 80, H = o.height || 70, sp = o.speed || 14;
      for (let i = 0; i < N; i++) {
        const s = S[i];
        if (i >= n) { sc.set(0, 0, 0); m4.compose(v.set(0, -1e4, 0), q, sc); im.setMatrixAt(i, m4); continue; }
        const y = ground + ((s[1] * H - t * sp) % H + H) % H;
        v.set(cp.x + (s[0] - 0.5) * box, y, cp.z - 10 + (s[2] - 0.5) * box);
        if (o.noSpin) q.identity(); else { e.set(t * (2 + s[3] * 4), t * 3 * s[0], s[2] * 6); q.setFromEuler(e); }
        sc.setScalar(scale * (o.size || 1) * (0.7 + 0.6 * s[3]));
        m4.compose(v, q, sc); im.setMatrixAt(i, m4);
      }
      im.instanceMatrix.needsUpdate = true;
    },
  };
}

/** A crowd of simple people (InstancedMesh) standing on streets / park. set(n) shows the first n. */
export function crowd(C, N = 24000) {
  const { THREE } = C;
  const body = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.28, 0.32, 1.3, 6), new THREE.MeshStandardMaterial({ roughness: 0.8 }), N);
  const head = new THREE.InstancedMesh(new THREE.SphereGeometry(0.26, 8, 6), new THREE.MeshStandardMaterial({ roughness: 0.8 }), N);
  const cols = [0xe74c3c, 0x3498db, 0x2ecc71, 0xf1c40f, 0x9b59b6, 0xe67e22, 0x1abc9c, 0xff6f91, 0xffffff, 0x34495e];
  const skin = [0xf1c27d, 0xc68642, 0x8d5524, 0xe0ac69];
  const R = C.rng(21), P = [];
  // places: sidewalks and road first, then the park, then the far streets
  const spots = [];
  for (let x = -250; x < 250; x += 0.9) for (let z = -10.5; z <= 10.5; z += 0.9) spots.push([x, z, 0]);
  for (let x = -250; x < 250; x += 0.95) for (let z = 13; z <= 72; z += 0.95) spots.push([x, z, 1]);
  spots.sort((a, b) => (a[2] - b[2]) || (R() - 0.5));
  const c = new THREE.Color(), m4 = new THREE.Matrix4();
  for (let i = 0; i < N; i++) {
    const s = spots[i % spots.length];
    P.push([s[0] + (R() - 0.5) * 0.3, s[1] + (R() - 0.5) * 0.3, R() * 6]);
    body.setColorAt(i, c.setHex(cols[Math.floor(R() * cols.length)])); head.setColorAt(i, c.setHex(skin[Math.floor(R() * 4)]));
  }
  body.castShadow = true; C.scene.add(body); C.scene.add(head);
  return {
    set(n, t) {
      for (let i = 0; i < N; i++) {
        const p = P[i];
        if (i >= n) { m4.makeScale(0, 0, 0); body.setMatrixAt(i, m4); head.setMatrixAt(i, m4); continue; }
        const b = Math.abs(Math.sin(t * 5 + p[2])) * 0.06;
        m4.makeTranslation(p[0], 0.65 + b, p[1]); body.setMatrixAt(i, m4);
        m4.makeTranslation(p[0], 1.55 + b, p[1]); head.setMatrixAt(i, m4);
      }
      body.instanceMatrix.needsUpdate = head.instanceMatrix.needsUpdate = true;
    },
  };
}

function mesh(C, geo, color, o = {}) {
  const m = new C.THREE.Mesh(geo, new C.THREE.MeshStandardMaterial(Object.assign({ color, roughness: 0.75, flatShading: true }, o)));
  m.castShadow = true; return m;
}

/** Low-poly cat (about 0.3 m tall at scale 1, facing +x). Returns {g, legs, tail, head}. */
export function cat(C, color = 0xf4a259, stripe = 0xc96f2e) {
  const { THREE } = C, g = new THREE.Group(), B = (w, h, d, c) => mesh(C, new THREE.BoxGeometry(w, h, d), c);
  const body = B(0.5, 0.2, 0.2, color); body.position.y = 0.25; g.add(body);
  for (let k = 0; k < 3; k++) { const s = B(0.06, 0.205, 0.205, stripe); s.position.set(-0.12 + k * 0.12, 0.25, 0); g.add(s); }
  const head = new THREE.Group(); head.position.set(0.3, 0.36, 0); g.add(head);
  const hd = B(0.2, 0.18, 0.2, color); head.add(hd);
  for (const z of [-0.06, 0.06]) {
    const ear = mesh(C, new THREE.ConeGeometry(0.045, 0.08, 4), color); ear.position.set(-0.01, 0.12, z); head.add(ear);
    const eye = mesh(C, new THREE.SphereGeometry(0.028, 8, 6), 0x9be15d, { emissive: 0x2a5e00, flatShading: false }); eye.position.set(0.1, 0.02, z * 0.9); head.add(eye);
    const pup = mesh(C, new THREE.SphereGeometry(0.014, 6, 4), 0x111111); pup.position.set(0.125, 0.02, z * 0.9); head.add(pup);
  }
  const nose = mesh(C, new THREE.SphereGeometry(0.018, 6, 4), 0xff8fa3); nose.position.set(0.105, -0.03, 0); head.add(nose);
  const legs = [];
  for (const [x, z] of [[0.18, 0.07], [0.18, -0.07], [-0.18, 0.07], [-0.18, -0.07]]) {
    const pv = new THREE.Group(); pv.position.set(x, 0.2, z); g.add(pv);
    const l = B(0.06, 0.2, 0.06, color); l.position.y = -0.1; pv.add(l); legs.push(pv);
  }
  const tail = new THREE.Group(); tail.position.set(-0.25, 0.3, 0); g.add(tail);
  const tl = B(0.05, 0.3, 0.05, stripe); tl.position.y = 0.14; tail.add(tl); tail.rotation.z = 0.5;
  return { g, legs, tail, head };
}

/** Walk cycle for anything built with legs/tail/head groups. */
export function walk(a, t, speed = 1) {
  a.legs.forEach((l, i) => { l.rotation.z = 0.5 * Math.sin(t * 6 * speed + (i % 2 ? Math.PI : 0) + (i > 1 ? Math.PI : 0)); });
  if (a.tail) a.tail.rotation.x = 0.35 * Math.sin(t * 2.2);
  if (a.head) a.head.rotation.y = 0.15 * Math.sin(t * 0.9);
}

/** Party balloon (about 0.3 m at scale 1) on a string. */
export function balloon(C, color) {
  const { THREE } = C, g = new THREE.Group();
  const b = mesh(C, new THREE.SphereGeometry(0.15, 12, 10), color, { roughness: 0.3, flatShading: false }); b.scale.y = 1.15; b.position.y = 1.0; g.add(b);
  const s = new THREE.Mesh(new THREE.CylinderGeometry(0.004, 0.004, 0.85, 3), new THREE.MeshBasicMaterial({ color: 0xffffff })); s.position.y = 0.45; g.add(s);
  return g;
}

/** Soft sky reflections for glossy fills (honey, chocolate, water-like). Call once in init. */
export function skyEnv(C, top = 0xbfe4ff, bottom = 0x6f8f5a) {
  const { THREE } = C;
  const sc = new THREE.Scene();
  const geo = new THREE.SphereGeometry(10, 32, 16);
  const col = [], a = new THREE.Color(top), b = new THREE.Color(bottom), p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) { const k = (p.getY(i) / 10 + 1) / 2; const c = b.clone().lerp(a, Math.pow(k, 0.7)); col.push(c.r, c.g, c.b); }
  geo.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  sc.add(new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.BackSide })));
  const sunb = new THREE.Mesh(new THREE.SphereGeometry(0.8, 12, 8), new THREE.MeshBasicMaterial({ color: 0xfff6d8 }));
  sunb.position.set(-5, 7, 4); sc.add(sunb);
  const pm = new THREE.PMREMGenerator(C.renderer);
  return pm.fromScene(sc, 0.02).texture;
}

/** Merge simple coloured parts into ONE geometry with vertex colours (for InstancedMesh critters/props).
 *  parts = [[geometry, hexColour, {p:[x,y,z], s:[x,y,z], r:[x,y,z]}], ...] */
export function merged(C, parts) {
  const { THREE } = C, pos = [], nor = [], col = [], c = new THREE.Color(), m4 = new THREE.Matrix4(), q = new THREE.Quaternion();
  for (const [g0, hex, o = {}] of parts) {
    const g = g0.index ? g0.toNonIndexed() : g0.clone();
    m4.compose(new THREE.Vector3(...(o.p || [0, 0, 0])), q.setFromEuler(new THREE.Euler(...(o.r || [0, 0, 0]))), new THREE.Vector3(...(o.s || [1, 1, 1])));
    g.applyMatrix4(m4); c.setHex(hex);
    const P = g.attributes.position.array, N = g.attributes.normal.array;
    for (let i = 0; i < P.length; i++) { pos.push(P[i]); nor.push(N[i]); }
    for (let i = 0; i < P.length / 3; i++) col.push(c.r, c.g, c.b);
  }
  const out = new THREE.BufferGeometry();
  out.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  out.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
  out.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  return out;
}

/** Low-poly frog (about 8 cm long at scale 1, facing +x) as one vertex-coloured geometry. */
export function frogGeo(C) {
  const { THREE } = C, G = 0x3fb54a, D = 0x2a8a35, W = 0xffffff, K = 0x111111;
  return merged(C, [
    [new THREE.SphereGeometry(0.04, 8, 6), G, { s: [1.2, 0.65, 1] , p: [0, 0.03, 0] }],
    [new THREE.SphereGeometry(0.028, 8, 6), G, { p: [0.04, 0.045, 0], s: [1, 0.8, 1.2] }],
    [new THREE.SphereGeometry(0.012, 6, 5), W, { p: [0.05, 0.07, 0.018] }], [new THREE.SphereGeometry(0.012, 6, 5), W, { p: [0.05, 0.07, -0.018] }],
    [new THREE.SphereGeometry(0.006, 5, 4), K, { p: [0.059, 0.072, 0.02] }], [new THREE.SphereGeometry(0.006, 5, 4), K, { p: [0.059, 0.072, -0.02] }],
    [new THREE.BoxGeometry(0.05, 0.012, 0.02), D, { p: [-0.035, 0.012, 0.04], r: [0, 0.5, 0] }],
    [new THREE.BoxGeometry(0.05, 0.012, 0.02), D, { p: [-0.035, 0.012, -0.04], r: [0, -0.5, 0] }],
    [new THREE.BoxGeometry(0.02, 0.012, 0.035), D, { p: [0.035, 0.008, 0.035] }], [new THREE.BoxGeometry(0.02, 0.012, 0.035), D, { p: [0.035, 0.008, -0.035] }],
  ]);
}

/** A herd of small animals (InstancedMesh of one vertex-coloured geometry) on the park first, then the streets.
 *  o = {geo, N, gap (m between animals), cols: [hex...] fur tints, hop (m), scale}. set(n, t, y0) shows the first n. */
export function herd(C, o) {
  const { THREE } = C, N = o.N || 20000, gap = o.gap || 0.6;
  const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.8, flatShading: true });
  const im = new THREE.InstancedMesh(o.geo, mat, N); im.castShadow = true; im.frustumCulled = false; C.scene.add(im);
  const R = C.rng(o.seed || 31), spots = [], P = [], c = new THREE.Color();
  for (let x = -250; x < 250; x += gap) for (let z = 13; z <= 72; z += gap) spots.push([x, z, (Math.abs(x + 20) + Math.abs(z - 40)) / 60 + R() * 0.8]);
  for (let x = -250; x < 250; x += gap) for (let z = -10.5; z <= 10.5; z += gap) spots.push([x, z, o.mix != null ? Math.abs(x + 20) / 60 + o.mix + R() * 0.8 : 1.6 + R() * 1.5]);
  spots.sort((a, b) => a[2] - b[2]);
  for (let i = 0; i < N; i++) { const s = spots[i % spots.length]; P.push([s[0] + (R() - 0.5) * gap * 0.6, s[1] + (R() - 0.5) * gap * 0.6, R() * 6.3, R()]);
    im.setColorAt(i, c.setHex(o.cols[Math.floor(R() * o.cols.length)])); }
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0);
  return {
    im, P,
    set(n, t, y0 = 0) {
      for (let i = 0; i < N; i++) {
        const p = P[i];
        if (i >= n) { m4.makeScale(0, 0, 0); im.setMatrixAt(i, m4); continue; }
        const ph = (t * (0.8 + p[3]) + p[3] * 5) % 1, j = ph < 0.35 ? Math.sin(ph / 0.35 * Math.PI) * (o.hop ?? 0.15) : 0;
        q.setFromAxisAngle(up, p[2] + 0.3 * Math.sin(t * 0.5 + p[3] * 7));
        m4.compose(v.set(p[0], y0 + j, p[1]), q, s.setScalar(o.scale || 1)); im.setMatrixAt(i, m4);
      }
      im.instanceMatrix.needsUpdate = true;
    },
  };
}

/** Low-poly rabbit (~25 cm tall, facing +x), white body for instance tinting, black eyes, pink ears inside. */
export function rabbitGeo(C) {
  const { THREE } = C, W = 0xffffff, K = 0x111111, P = 0xffb3c6;
  return merged(C, [
    [new THREE.SphereGeometry(0.09, 9, 7), W, { p: [0, 0.09, 0], s: [1.25, 1, 1] }],
    [new THREE.SphereGeometry(0.06, 9, 7), W, { p: [0.1, 0.16, 0] }],
    [new THREE.SphereGeometry(0.03, 6, 5), W, { p: [-0.12, 0.11, 0] }],
    [new THREE.CylinderGeometry(0.018, 0.012, 0.13, 6), W, { p: [0.09, 0.27, 0.025], r: [0.25, 0, -0.2] }],
    [new THREE.CylinderGeometry(0.018, 0.012, 0.13, 6), W, { p: [0.09, 0.27, -0.025], r: [-0.25, 0, -0.2] }],
    [new THREE.BoxGeometry(0.01, 0.09, 0.016), P, { p: [0.103, 0.27, 0.027], r: [0.25, 0, -0.2] }],
    [new THREE.BoxGeometry(0.01, 0.09, 0.016), P, { p: [0.103, 0.27, -0.027], r: [-0.25, 0, -0.2] }],
    [new THREE.SphereGeometry(0.011, 6, 5), K, { p: [0.145, 0.18, 0.03] }], [new THREE.SphereGeometry(0.011, 6, 5), K, { p: [0.145, 0.18, -0.03] }],
    [new THREE.SphereGeometry(0.009, 5, 4), P, { p: [0.16, 0.155, 0] }],
  ]);
}

/** Low-poly ant (about 1 m long at scale 1, facing +x). Returns {g, legs, head}. */
export function ant(C, color = 0x2a1a12) {
  const { THREE } = C, g = new THREE.Group(), gl = { roughness: 0.35, flatShading: false, metalness: 0.1 };
  const body = (r, x, y, sx, sy) => { const m = mesh(C, new THREE.SphereGeometry(r, 14, 10), color, gl); m.position.set(x, y, 0); m.scale.set(sx, sy, 1); g.add(m); return m; };
  body(0.2, -0.32, 0.32, 1.45, 1.05);           // gaster
  body(0.075, -0.07, 0.3, 1, 0.9);              // petiole
  body(0.12, 0.1, 0.33, 1.5, 0.85);             // thorax
  const head = new THREE.Group(); head.position.set(0.33, 0.38, 0); g.add(head);
  const hd = mesh(C, new THREE.SphereGeometry(0.13, 14, 10), color, gl); hd.scale.set(1.1, 0.95, 1); head.add(hd);
  for (const z of [-1, 1]) {
    const e = mesh(C, new THREE.SphereGeometry(0.035, 8, 6), 0x111111, { roughness: 0.1 }); e.position.set(0.08, 0.04, z * 0.09); head.add(e);
    const an = new THREE.Group(); an.position.set(0.08, 0.1, z * 0.05); head.add(an);
    const a1 = mesh(C, new THREE.CylinderGeometry(0.012, 0.012, 0.25, 5), color); a1.position.y = 0.12; a1.rotation.z = -0.4; an.add(a1);
    an.rotation.x = z * 0.35;
    const mand = mesh(C, new THREE.ConeGeometry(0.025, 0.1, 5), 0x5a3a22); mand.position.set(0.14, -0.05, z * 0.04); mand.rotation.z = -Math.PI / 2; head.add(mand);
  }
  const legs = [];
  for (const x of [0.2, 0.1, 0.0]) for (const z of [-1, 1]) {
    const pv = new THREE.Group(); pv.position.set(x, 0.3, z * 0.08); g.add(pv);
    const up = mesh(C, new THREE.CylinderGeometry(0.018, 0.015, 0.3, 5), color); up.position.set(0, 0.06, z * 0.13); up.rotation.x = -z * 1.1; pv.add(up);
    const lo = mesh(C, new THREE.CylinderGeometry(0.015, 0.01, 0.36, 5), color); lo.position.set(0, -0.12, z * 0.31); lo.rotation.x = z * 0.35; pv.add(lo);
    legs.push(pv);
  }
  return { g, legs, head };
}

/** Tripod gait for 6-legged walkers built with ant(). */
export function antWalk(a, t, speed = 1) {
  a.legs.forEach((l, i) => { const side = i % 2, pair = Math.floor(i / 2), ph = (pair + side) % 2 ? 0 : Math.PI;
    l.rotation.y = 0.35 * Math.sin(t * 9 * speed + ph); l.rotation.z = 0.12 * Math.max(0, Math.cos(t * 9 * speed + ph)); });
  a.head.rotation.z = 0.06 * Math.sin(t * 3);
}

/** Loose items lying/bobbing on top of a fill, scattered around the camera (popcorn, leaves, bubbles...).
 *  set(h, t, on) — h = top of the fill. o = {N, geo, mat, size (m), bob (m), spin} */
export function loose(C, o) {
  const { THREE } = C, N = o.N || 2500;
  const im = new THREE.InstancedMesh(o.geo, o.mat, N); im.frustumCulled = false; im.castShadow = !!o.shadow; C.scene.add(im);
  const R = C.rng(o.seed || 3), S = []; for (let i = 0; i < N; i++) S.push([R(), R(), R(), R()]);
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3(), ax = new THREE.Vector3();
  return {
    im,
    set(h, t, on = true) {
      const cp = C.camera.position, box = Math.max(8, Math.min(110, (cp.y - h) * 1.7)), sc = Math.max(1, box / 14) * (o.size || 1);
      for (let i = 0; i < N; i++) { const r = S[i];
        if (!on) { m4.makeScale(0, 0, 0); im.setMatrixAt(i, m4); continue; }
        q.setFromAxisAngle(ax.set(r[1] - 0.5, 1, r[2] - 0.5).normalize(), r[0] * 6.3 + (o.spin || 0) * t * (r[3] - 0.5));
        const b = (o.bob || 0) * sc * Math.sin(t * (1.5 + r[3]) + r[0] * 9);
        m4.compose(v.set(cp.x + (r[0] - 0.5) * box, h + b, cp.z - box * 0.45 + (r[1] - 0.5) * box), q, s.setScalar(sc * (0.7 + 0.6 * r[2]))); im.setMatrixAt(i, m4); }
      im.instanceMatrix.needsUpdate = true;
    },
  };
}
