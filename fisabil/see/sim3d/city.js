// «شوف بعينك» 3D what-if engine: a low-poly city built in three.js, rendered frame by frame (deterministic clock).
// The page exposes window.setup(ep) and window.draw(t). Everything that moves is a function of t only.
import * as THREE from './vendor/three.module.js';

const GLW = 720, GLH = 1280;                 // GL resolution (CSS-upscaled to 1080x1920; the HTML text stays sharp)
const vines = [], buildings = [], cars = []; let VINE, world; let renderer, scene, camera, sun, hemi, snow, flakes, caps = [], people = [], EP;

// ---------- deterministic random ----------
function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
const lerp = (a, b, k) => a + (b - a) * k;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const smooth = x => { x = clamp(x); return x * x * (3 - 2 * x); };

// ---------- window texture ----------
function windowTex(base, lit) {
  const c = document.createElement('canvas'); c.width = 64; c.height = 64;
  const g = c.getContext('2d');
  g.fillStyle = base; g.fillRect(0, 0, 64, 64);
  g.fillStyle = 'rgba(0,0,0,0.18)'; g.fillRect(0, 60, 64, 4);
  g.fillStyle = lit; g.fillRect(14, 14, 36, 34);
  g.fillStyle = 'rgba(255,255,255,0.35)'; g.fillRect(14, 14, 36, 6);
  g.strokeStyle = 'rgba(0,0,0,0.35)'; g.lineWidth = 3; g.strokeRect(14, 14, 36, 34);
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace;
  t.magFilter = THREE.LinearFilter; t.anisotropy = 4;
  return t;
}

const CROWNS = [0x4caf50, 0x66bb6a, 0x7cb342, 0x2e7d32, 0x9ccc65, 0xffb74d, 0xf48fb1, 0xffd54f, 0x43a047, 0xef6c00];
const PALETTE = ['#e8b04b', '#d9704f', '#6fa8dc', '#8fd19e', '#c27ba0', '#f2d16b', '#7f8fd6', '#e58e73', '#9fc5e8',
  '#b6d7a8', '#ffb6a3', '#a2c4c9'];

function building(x, z, w, d, h, color, R) {
  const tex = windowTex(color, R() < 0.5 ? '#2c3e66' : '#3d5a80');
  tex.repeat.set(Math.max(1, Math.round(w / 3)), Math.max(1, Math.round(h / 3)));
  const texD = tex.clone(); texD.repeat.set(Math.max(1, Math.round(d / 3)), Math.max(1, Math.round(h / 3)));
  const roof = new THREE.MeshStandardMaterial({ color: new THREE.Color(color).multiplyScalar(0.75), roughness: 0.9 });
  const mW = new THREE.MeshStandardMaterial({ map: tex, roughness: 0.85 });
  const mD = new THREE.MeshStandardMaterial({ map: texD, roughness: 0.85 });
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), [mD, mD, roof, roof, mW, mW]);
  m.position.set(x, h / 2, z); m.castShadow = m.receiveShadow = true; scene.add(m);
  buildings.push({ m, x, z, w, d, h, tex, texD });
  // roof parapet + snow cap (grows with the first days of snow)
  const cap = new THREE.Mesh(new THREE.BoxGeometry(w * 0.98, 1, d * 0.98),
    new THREE.MeshStandardMaterial({ color: 0xf7fbff, roughness: 1 }));
  cap.position.set(x, h, z); cap.scale.y = 0.001; cap.castShadow = true; scene.add(cap);
  cap.visible = false;
  const vine = new THREE.Mesh(new THREE.BoxGeometry(w + 0.5, 1, d + 0.5), VINE);
  vine.position.set(x, 0, z); vine.scale.y = 0.001; scene.add(vine);
  vines.push({ m: vine, h });
  return m;
}

function car(x, z, rot, color) {
  const g = new THREE.Group();
  const body = new THREE.Mesh(new THREE.BoxGeometry(4.2, 0.9, 1.8), new THREE.MeshStandardMaterial({ color, roughness: 0.5 }));
  body.position.y = 0.75; g.add(body);
  const cab = new THREE.Mesh(new THREE.BoxGeometry(2.2, 0.7, 1.6), new THREE.MeshStandardMaterial({ color: 0xcfe8ff, roughness: 0.2 }));
  cab.position.set(-0.2, 1.5, 0); g.add(cab);
  for (const [dx, dz] of [[-1.4, 0.9], [1.4, 0.9], [-1.4, -0.9], [1.4, -0.9]]) {
    const wh = new THREE.Mesh(new THREE.CylinderGeometry(0.38, 0.38, 0.3, 10), new THREE.MeshStandardMaterial({ color: 0x222222 }));
    wh.rotation.x = Math.PI / 2; wh.position.set(dx, 0.38, dz); g.add(wh);
  }
  g.traverse(o => { if (o.isMesh) { o.castShadow = o.receiveShadow = true; } });
  g.position.set(x, 0, z); g.rotation.y = rot; scene.add(g); cars.push(g);
  const cap = new THREE.Mesh(new THREE.BoxGeometry(2.3, 1, 1.7), new THREE.MeshStandardMaterial({ color: 0xf7fbff, roughness: 1 }));
  cap.position.set(x, 1.85, z); cap.rotation.y = rot; cap.scale.y = 0.001; scene.add(cap);
  caps.push({ m: cap, base: 1.85, max: 0.35 });
}

const trees = [];
function tree(x, z, s, R, born = 0) {
  const grp = new THREE.Group(); grp.position.set(x, 0, z); scene.add(grp);
  const add = o => { o.position.x -= x; o.position.z -= z; grp.add(o); };
  const sceneAdd = scene.add.bind(scene);
  scene.add = add;
  const trunk = new THREE.Mesh(new THREE.CylinderGeometry(0.25 * s, 0.35 * s, 3 * s, 6),
    new THREE.MeshStandardMaterial({ color: 0x7a5230 }));
  trunk.position.set(x, 1.5 * s, z); trunk.castShadow = true; scene.add(trunk);
  const crown = new THREE.Mesh(new THREE.IcosahedronGeometry(2.2 * s, 0),
    new THREE.MeshStandardMaterial({ color: CROWNS[Math.floor(R() * CROWNS.length)], flatShading: true }));
  crown.position.set(x, 4.4 * s, z); crown.castShadow = true; scene.add(crown);
  const cap = new THREE.Mesh(new THREE.IcosahedronGeometry(1.7 * s, 0),
    new THREE.MeshStandardMaterial({ color: 0xf7fbff, flatShading: true }));
  cap.position.set(x, 5.4 * s, z); cap.scale.set(1, 0.001, 1); scene.add(cap);
  cap.visible = false;
  // flowers on some crowns for colour
  if (R() < 0.35) {
    const fc = [0xff6f91, 0xffd166, 0xffffff, 0xc77dff][Math.floor(R() * 4)];
    for (let k = 0; k < 6; k++) {
      const f = new THREE.Mesh(new THREE.IcosahedronGeometry(0.45 * s, 0), new THREE.MeshStandardMaterial({ color: fc, flatShading: true }));
      const a = R() * 6.28, b = R() * 1.2;
      f.position.set(x + Math.cos(a) * 1.9 * s, (4.4 + b) * s, z + Math.sin(a) * 1.9 * s); scene.add(f);
    }
  }
  scene.add = sceneAdd;
  trees.push({ g: grp, h0: 6.6 * s, s, born, w: 0.85 + R() * 0.15 });
}

function lamp(x, z) {
  const p = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.15, 8, 6), new THREE.MeshStandardMaterial({ color: 0x3a3f4a }));
  p.position.set(x, 4, z); p.castShadow = true; scene.add(p);
  const h = new THREE.Mesh(new THREE.BoxGeometry(1.4, 0.3, 0.5), new THREE.MeshStandardMaterial({ color: 0x3a3f4a }));
  h.position.set(x + 0.6, 8, z); scene.add(h);
  const b = new THREE.Mesh(new THREE.SphereGeometry(0.28, 8, 6), new THREE.MeshStandardMaterial({ color: 0xfff2b0, emissive: 0xffd770, emissiveIntensity: 1.2 }));
  b.position.set(x + 1.1, 7.8, z); scene.add(b);
}

function person(R) {
  const g = new THREE.Group();
  const cols = [0xe74c3c, 0x3498db, 0x2ecc71, 0xf1c40f, 0x9b59b6, 0xe67e22, 0x1abc9c, 0xff6f91];
  const body = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.32, 1.1, 8),
    new THREE.MeshStandardMaterial({ color: cols[Math.floor(R() * cols.length)] }));
  body.position.y = 1.05; g.add(body);
  const legs = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.22, 0.6, 8), new THREE.MeshStandardMaterial({ color: 0x2c3e50 }));
  legs.position.y = 0.3; g.add(legs);
  const head = new THREE.Mesh(new THREE.SphereGeometry(0.26, 10, 8),
    new THREE.MeshStandardMaterial({ color: [0xf1c27d, 0xc68642, 0x8d5524, 0xe0ac69][Math.floor(R() * 4)] }));
  head.position.y = 1.85; g.add(head);
  g.traverse(o => { if (o.isMesh) o.castShadow = true; });
  scene.add(g);
  return g;
}

// ---------- snow ground (rises) ----------
function makeSnow() {
  const geo = new THREE.PlaneGeometry(1400, 1400, 140, 140);
  geo.rotateX(-Math.PI / 2);
  const pos = geo.attributes.position;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i), z = pos.getZ(i);
    pos.setY(i, 0.25 * Math.sin(x * 0.11) * Math.cos(z * 0.13) + 0.15 * Math.sin(x * 0.37 + z * 0.29));
  }
  geo.computeVertexNormals();
  const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: 0xf4f8ff, roughness: 0.95, metalness: 0 }));
  m.receiveShadow = true; scene.add(m);
  return m;
}

function makeFlakes() {
  const N = 2500, R = rng(77);
  const geo = new THREE.BufferGeometry();
  const p = new Float32Array(N * 3), seed = new Float32Array(N * 3);
  for (let i = 0; i < N; i++) { seed[i * 3] = R(); seed[i * 3 + 1] = R(); seed[i * 3 + 2] = R(); }
  geo.setAttribute('position', new THREE.BufferAttribute(p, 3));
  const c = document.createElement('canvas'); c.width = c.height = 32;
  const g = c.getContext('2d'); const gr = g.createRadialGradient(16, 16, 0, 16, 16, 16);
  gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 32, 32);
  const col = new Float32Array(N * 3); const pal = [[1, 0.55, 0.7], [1, 0.85, 0.35], [0.55, 0.85, 0.4], [1, 1, 1]];
  for (let i = 0; i < N; i++) { const q = pal[i % 4]; col[i * 3] = q[0]; col[i * 3 + 1] = q[1]; col[i * 3 + 2] = q[2]; }
  geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  const mat = new THREE.PointsMaterial({ size: 0.55, map: new THREE.CanvasTexture(c), vertexColors: true, transparent: true, depthWrite: false, opacity: 0.95 });
  const pts = new THREE.Points(geo, mat); pts.frustumCulled = false; scene.add(pts);
  return { pts, seed, N };
}

// ---------- build ----------
let EP_ = {};
window.setup = function (ep) {
  EP = ep; EP_ = ep;
  renderer = new THREE.WebGLRenderer({ canvas: document.getElementById('gl'), antialias: true, preserveDrawingBuffer: true });
  renderer.setSize(GLW, GLH, false); renderer.setPixelRatio(1);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
  scene = new THREE.Scene();
  scene.background = new THREE.Color(0x9fd3ff);
  scene.fog = new THREE.Fog(0xcfe6ff, 120, 900);
  camera = new THREE.PerspectiveCamera(50, GLW / GLH, 0.3, 6000);
  hemi = new THREE.HemisphereLight(0xdfefff, 0x8a7a66, 1.1); scene.add(hemi);
  sun = new THREE.DirectionalLight(0xfff1d6, 2.4); sun.position.set(-120, 200, 90);
  sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
  const s = sun.shadow.camera; s.left = -220; s.right = 220; s.top = 220; s.bottom = -220; s.far = 700;
  sun.shadow.bias = -0.0006; scene.add(sun);

  const R = rng(11);
  world = new THREE.Group(); scene.add(world);
  const sceneAdd0 = scene.add.bind(scene);
  { // ivy texture: leafy alpha pattern
    const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d');
    const r2 = rng(5);
    for (let i = 0; i < 420; i++) { g.fillStyle = ['#2e7d32', '#43a047', '#66bb6a', '#81c784'][i % 4];
      g.beginPath(); g.ellipse(r2() * 128, r2() * 128, 5 + r2() * 6, 3 + r2() * 4, r2() * 3, 0, 6.3); g.fill(); }
    const tx = new THREE.CanvasTexture(c); tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.repeat.set(4, 6);
    tx.colorSpace = THREE.SRGBColorSpace;
    VINE = new THREE.MeshStandardMaterial({ map: tx, alphaTest: 0.5, transparent: false, roughness: 0.9 });
    const ac = document.createElement('canvas'); ac.width = ac.height = 128; const a = ac.getContext('2d');
    a.fillStyle = '#000'; a.fillRect(0, 0, 128, 128); a.drawImage(c, 0, 0);
    const im = a.getImageData(0, 0, 128, 128); for (let i = 0; i < im.data.length; i += 4) { const v = im.data[i + 1] > 40 ? 255 : 0; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; }
    a.putImageData(im, 0, 0); const at = new THREE.CanvasTexture(ac); at.wrapS = at.wrapT = THREE.RepeatWrapping; at.repeat.set(4, 6);
    VINE.alphaMap = at;
  }
  // asphalt + sidewalks (buried by the snow plane as it rises)
  const grass = new THREE.Mesh(new THREE.PlaneGeometry(9000, 9000), new THREE.MeshStandardMaterial({ color: 0x86c06c }));
  grass.rotation.x = -Math.PI / 2; grass.position.y = -0.5; scene.add(grass);   // well below the road: software GL depth is coarse
  scene.add = o => world.add(o);                       // everything of the city goes in one group (so it can sink)
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(640, 420), new THREE.MeshStandardMaterial({ color: 0x8b8f80 }));
  ground.rotation.x = -Math.PI / 2; ground.position.set(0, -0.02, -60); ground.receiveShadow = true; scene.add(ground);
  const road = new THREE.Mesh(new THREE.PlaneGeometry(1400, 14), new THREE.MeshStandardMaterial({ color: 0x40444c }));
  road.rotation.x = -Math.PI / 2; road.position.y = 0.01; road.receiveShadow = true; scene.add(road);
  for (let x = -600; x < 600; x += 8) {
    const dash = new THREE.Mesh(new THREE.PlaneGeometry(4, 0.3), new THREE.MeshBasicMaterial({ color: 0xf5f5f5 }));
    dash.rotation.x = -Math.PI / 2; dash.position.set(x, 0.02, 0); scene.add(dash);
  }
  for (const z of [-9, 9]) {
    const sw = new THREE.Mesh(new THREE.BoxGeometry(1400, 0.3, 4), new THREE.MeshStandardMaterial({ color: 0xc9c2b2 }));
    sw.position.set(0, 0.15, z); sw.receiveShadow = true; scene.add(sw);
  }
  // park in front (south side) with trees, benches
  const park = new THREE.Mesh(new THREE.PlaneGeometry(1400, 60), new THREE.MeshStandardMaterial({ color: 0x7cc576 }));
  park.rotation.x = -Math.PI / 2; park.position.set(0, 0.03, 42); park.receiveShadow = true; scene.add(park);
  // buildings: front row (north of the road) + blocks behind; heights from small houses to towers
  const towers = [];
  for (let row = 0; row < 7; row++) {
    let x = -260;
    while (x < 260) {
      const w = 10 + R() * 12, d = 10 + R() * 10;
      let h;
      const r = R();
      if (row === 0) h = r < 0.45 ? 7 + R() * 6 : r < 0.85 ? 13 + R() * 14 : 30 + R() * 20;
      else h = r < 0.3 ? 8 + R() * 8 : r < 0.75 ? 16 + R() * 22 : r < 0.93 ? 38 + R() * 25 : 64 + R() * 18;
      const z = -(14 + d / 2 + row * 26 + R() * 4);
      building(x + w / 2, z, w, d, h, PALETTE[Math.floor(R() * PALETTE.length)], R);
      if (h > 60) towers.push([x + w / 2, z, h]);
      x += w + 2 + R() * 3;
    }
  }
  // three landmark skyscrapers: the only things still standing above the forest at the end
  for (const [x, z, h, col] of [[-45, -75, 150, '#4fc3f7'], [30, -100, 168, '#ba68c8'], [95, -62, 140, '#ff8a65']])
    building(x, z, 22, 22, h, col, R);
  // buildings on the far side of the park
  for (let x = -300; x < 300;) {
    const w = 12 + R() * 10, d = 12, h = 10 + R() * 30;
    building(x + w / 2, 90 + R() * 6, w, d, h, PALETTE[Math.floor(R() * PALETTE.length)], R);
    x += w + 3;
  }
  for (let x = -250; x < 250; x += 16 + R() * 6) tree(x, 13 + R() * 1.5, 1.0, R);
  for (let i = 0; i < 70; i++) tree(-250 + R() * 500, 24 + R() * 34, 0.9 + R() * 0.5, R);
  for (let x = -240; x < 240; x += 24) lamp(x, -11.5);
  for (let i = 0; i < 60; i++) tree(-240 + R() * 480, -7 + R() * 14, 0.7 + R() * 0.3, R, 2 + R() * 10);   // through the asphalt
  for (let i = 0; i < 40; i++) tree(-240 + R() * 480, -40 - R() * 120, 0.8, R, 4 + R() * 14);            // in back streets
  const cc = [0xe53935, 0x1e88e5, 0xfdd835, 0x43a047, 0xffffff, 0x212121, 0xfb8c00, 0x8e24aa];
  for (let i = 0; i < 46; i++) car(-240 + i * 10.5 + R() * 3, R() < 0.5 ? -3.4 : 3.4, 0, cc[Math.floor(R() * cc.length)]);
  for (let i = 0; i < 90; i++) {
    const g = person(R);
    people.push({ g, x0: -200 + R() * 400, z: R() < 0.5 ? -9 + R() * 1.6 - 0.8 : 9 + R() * 1.6 - 0.8,
      v: (R() < 0.5 ? -1 : 1) * (0.9 + R() * 0.8), ph: R() * 6 });
  }
  scene.add = sceneAdd0;
  snow = makeSnow();
  flakes = makeFlakes();
  window.TOWERS = towers;
  window.C = { THREE, scene, camera, world, renderer, sun, hemi, flakes, trees, vines, buildings, cars, people, caps, rng, lerp, clamp, smooth };
  if (ep.init) ep.init(window.C);
};

// ---------- per frame ----------
function camAt(shot, k, t) {
  // shot = {p:[x,y,z] start, p2:[...] end, look:[...], look2:[...], fov}
  const e = smooth(k);
  const p = shot.p.map((v, i) => lerp(v, (shot.p2 || shot.p)[i], e));
  const l = shot.look.map((v, i) => lerp(v, (shot.look2 || shot.look)[i], e));
  const wob = shot.wob ?? 1;                       // hand-held sway (m); tiny-scale shots turn it down
  camera.position.set(p[0] + 0.3 * wob * Math.sin(t * 0.7), p[1] + 0.2 * wob * Math.sin(t * 0.9), p[2]);
  camera.lookAt(l[0], l[1], l[2]);
  camera.fov = shot.fov || 50; camera.updateProjectionMatrix();
}

window.draw = function (st) {
  // st = {t, d (days of growth), shot, k (0..1 inside the shot), fall (0..1 petals)}
  const { t, d, fall } = st;
  snow.visible = false;
  camAt(st.shot, st.k, t);
  const cp0 = camera.position;
  for (const tr of trees) {
    if (!st.growTrees) {
      tr.g.scale.set(1, 1, 1);
      const ddx = cp0.x - tr.g.position.x, ddz = cp0.z - tr.g.position.z;
      tr.g.visible = tr.born === 0 && !(Math.hypot(ddx, ddz) < 4 && cp0.y < 9);
      continue;
    }
    if (d < tr.born) { tr.g.visible = false; continue; }
    tr.g.visible = true;
    const age = d - tr.born;
    const H = tr.born > 0 ? Math.min(tr.h0, 0.6 + age * 3) + Math.max(0, age - tr.h0 / 3) * tr.w : tr.h0 + d * tr.w;
    const sc = H / tr.h0;
    tr.g.scale.set(sc * (0.85 + 0.15 * Math.sin(tr.w * 9)), sc, sc);
    tr.g.rotation.y = 0.04 * Math.sin(t * 0.8 + tr.w * 20);
    const dx = cp0.x - tr.g.position.x, dz = cp0.z - tr.g.position.z;     // never let the camera sit inside a tree
    if (Math.hypot(dx, dz) < 0.5 * tr.s * sc + 1.2 && cp0.y < H + 3) tr.g.visible = false;
  }
  for (const v of vines) {
    if (!st.growTrees) { v.m.visible = false; continue; }
    const vh = Math.min(v.h + 0.4, Math.max(0, (d - 1) * 0.9));
    v.m.visible = vh > 0.05; v.m.scale.y = Math.max(0.001, vh); v.m.position.y = vh / 2;
    v.m.material.alphaMap.repeat.set(4, Math.max(1, vh / 3));
  }
  people.forEach((p, i) => {
    const keep = st.people ?? (d > 8 ? 0 : d > 4 ? 0.25 : 1);
    const gone = (i % 100) / 100 >= keep;
    p.g.visible = !gone;
    let x = p.x0 + p.v * t * (st.walkSpeed ?? 1);
    x = ((x + 260) % 520 + 520) % 520 - 260;
    p.g.position.set(x, Math.abs(Math.sin(t * 6 + p.ph)) * 0.08, p.z);
    p.g.rotation.y = p.v > 0 ? Math.PI / 2 : -Math.PI / 2;
  });
  const pos = flakes.pts.geometry.attributes.position.array, cp = camera.position;
  const n = Math.floor(flakes.N * fall), S = flakes.seed, box = 60;
  for (let i = 0; i < flakes.N; i++) {
    if (i >= n) { pos[i * 3 + 1] = -1e5; continue; }
    const yy = ((S[i * 3 + 1] * box - t * (st.fallSpeed ?? 1.6)) % box + box) % box;
    pos[i * 3] = cp.x + (S[i * 3] - 0.5) * box + (st.flutter ?? 2.2) * Math.sin(t * (st.flutterHz ?? 0.9) + i);
    pos[i * 3 + 1] = cp.y - box / 2 + yy;
    pos[i * 3 + 2] = cp.z + (S[i * 3 + 2] - 0.5) * box + 1.5 * Math.cos(t * 0.7 + i);
  }
  flakes.pts.geometry.attributes.position.needsUpdate = true;
  flakes.pts.material.size = st.flakeSize ?? 0.55;
  // under the canopy the light turns green and soft
  const shade = clamp((d - 25) / 60);
  scene.fog.color = new THREE.Color(0xb3e1ff).lerp(new THREE.Color(0xbdebd6), shade * 0.6);
  scene.background = scene.fog.color;
  const ch = Math.max(0, camera.position.y - 20) * 2.2;
  scene.fog.near = lerp(150, 60, shade) + ch; scene.fog.far = lerp(950, 600, shade) + ch * 2.5;
  sun.intensity = 2.5; hemi.intensity = 1.1;
  if (EP_.update) EP_.update(window.C, st);
  renderer.render(scene, camera);
};
