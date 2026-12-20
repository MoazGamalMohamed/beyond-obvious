// FS-V «لو البوم اتضاعف كل ليلة؟» — 2 owls on a lamp post tonight, twice as many every night.
// Facts: owls can turn their heads up to ~270 degrees (de Kok-Mercado et al., Science 339, 514, 2013, Johns Hopkins);
// soft, fringed feathers make owl flight almost silent (Jaworski & Peake, J. Fluid Mech./Bioinspiration studies);
// a barn owl eats about 3-4 rodents a night (Barn Owl Trust); there are about 250 owl species.
import { makeEpisode, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { merged, canvasTex } from './mech.js';

const NO = 32768, N = d => 2 * Math.pow(2, d);
let glow, owls, eyes, spots = [], hero, heroHead, stars, lit = [];
function owlGeo(C, mode = 'all') {                       // ~40 cm owl facing +x; mode 'body' / 'head' for the hero
  const { THREE } = C, W = 0xffffff, F = 0xf3e6cf, K = 0x2a1e14, B = 0xe0a030;
  const parts = [
    [new THREE.SphereGeometry(0.14, 9, 7), W, { p: [0, 0.16, 0], s: [0.9, 1.25, 1] }],
    [new THREE.SphereGeometry(0.12, 9, 7), W, { p: [0.01, 0.36, 0] }],
    [new THREE.CircleGeometry(0.1, 12), F, { p: [0.11, 0.36, 0], r: [0, Math.PI / 2, 0] }],
    [new THREE.ConeGeometry(0.02, 0.05, 4), B, { p: [0.125, 0.33, 0], r: [0, 0, -Math.PI / 2] }],
    [new THREE.ConeGeometry(0.03, 0.08, 4), W, { p: [0, 0.48, 0.06], r: [0.3, 0, 0] }], [new THREE.ConeGeometry(0.03, 0.08, 4), W, { p: [0, 0.48, -0.06], r: [-0.3, 0, 0] }],
    [new THREE.SphereGeometry(0.1, 8, 6), W, { p: [-0.01, 0.15, 0.1], s: [0.8, 1.3, 0.35] }], [new THREE.SphereGeometry(0.1, 8, 6), W, { p: [-0.01, 0.15, -0.1], s: [0.8, 1.3, 0.35] }],
    [new THREE.BoxGeometry(0.04, 0.03, 0.03), B, { p: [0.04, 0.0, 0.05] }], [new THREE.BoxGeometry(0.04, 0.03, 0.03), B, { p: [0.04, 0.0, -0.05] }],
    [new THREE.SphereGeometry(0.012, 5, 4), K, { p: [0.124, 0.375, 0.04] }], [new THREE.SphereGeometry(0.012, 5, 4), K, { p: [0.124, 0.375, -0.04] }],
  ];
  return merged(C, mode === 'all' ? parts : parts.filter(q => (q[2].p[1] > 0.3) === (mode === 'head')));
}
function eyeGeo(C) { const { THREE } = C;
  return merged(C, [[new THREE.CircleGeometry(0.028, 10), 0xffd23a, { p: [0.118, 0.375, 0.04], r: [0, Math.PI / 2, 0] }], [new THREE.CircleGeometry(0.028, 10), 0xffd23a, { p: [0.118, 0.375, -0.04], r: [0, Math.PI / 2, 0] }]]); }
export default makeEpisode({
  title: 'لو البوم اتضاعف كل ليلة؟',
  hook: 'ده شكل المدينة بعد ١٤ ليلة!',
  end: 14, hookShot: 'OW_WIDE', sound: 'wind', reveal: 22.0,
  day: d => 'الليلة ' + bigWords(Math.floor(d + 1e-6)),
  shots: Object.assign({}, SHOTS, {
    OW: { p: [-22.6, 6.9, -8.6], p2: [-22.8, 6.95, -8.9], look: [-24.2, 8.7, -11.5], fov: 50, wob: 0.03 },
    OW_ST: { p: [-60, 3, 7], p2: [-52, 3.2, 6.6], look: [20, 9, -8], fov: 58 },
    OW_CURB: { p: [-31, 1.3, 3], p2: [-29, 1.3, 2.6], look: [-18, 2.6, -7.6], fov: 55 },
    OW_WIDE: { p: [-32, 18, 46], p2: [-26, 17, 40], look: [-10, 18, -25], fov: 55 },
  }),
  stages: [
    [4.3, 8.0, 'OW', 0, 0, 'الليلة: بومتين على عمود النور', 'البومة بتلف راسها لحد ٢٧٠ درجة!'],
    [8.0, 11.5, 'OW_ST', 0, 5, 'كل ليلة العدد بيتضاعف…', 'ريشها الناعم بيخلي طيرانها من غير صوت تقريبًا'],
    [11.5, 15.0, 'OW_CURB', 5, 9, 'عيون بتلمع في كل حتة!', ''],
    [15.0, 18.5, 'OW_WIDE', 9, 12, 'الفيران بتختفي من المدينة!', 'البومة بتاكل حوالي ٣ فيران في الليلة'],
    [18.5, 22.0, 'AER_LOW', 12, 14, 'المدينة كلها بتبحلق فيك!', ''],
    [22.0, 26.0, 'OW_ST', 14, 14, '٣٢ ألف بومة!', 'في العالم حوالي ٢٥٠ نوع بوم'],
    [26.0, 30.0, 'OW_WIDE', 14, 14, 'ومحدش سامع صوت جناح.', ''],
    [30.0, 38.0, 'AER_LOW', 14, 14, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد البوم',
  stats: d => ['فيران بتتاكل كل ليلة: ' + bigWords(Math.round(N(d) * 3))],
  ask: 'بتحب البومة ولا بتخاف منها؟',
  state: d => ({ people: 0.35 }),
  init(C) {
    const { THREE } = C, R = C.rng(121);
    const n = 2000, sp = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { const th = R() * 6.283, ph = Math.acos(R() * 0.95), r = 2500;
      sp[i * 3] = r * Math.sin(ph) * Math.cos(th); sp[i * 3 + 1] = r * Math.cos(ph); sp[i * 3 + 2] = r * Math.sin(ph) * Math.sin(th); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(sp, 3));
    stars = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xffffff, size: 1.8, sizeAttenuation: false, fog: false })); C.scene.add(stars);
    const L = canvasTex(C, 512, (g2, s) => { g2.fillStyle = '#000'; g2.fillRect(0, 0, s, s);
      for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) if (R() < 0.35) { g2.fillStyle = R() < 0.7 ? '#ffd27a' : '#fff1c9'; g2.fillRect(i * 64 + 14, j * 64 + 14, 36, 34); } });
    L.wrapS = L.wrapT = THREE.RepeatWrapping; L.colorSpace = THREE.SRGBColorSpace;
    for (const b of C.buildings) for (const k of [0, 4]) {
      const m = b.m.material[k], t = L.clone(); t.needsUpdate = true;
      const src = k === 0 ? b.texD : b.tex; t.repeat.set(src.repeat.x / 8, src.repeat.y / 8); t.offset.set(R() * 0.5, R() * 0.5);
      m.emissiveMap = t; m.emissive.set(0xffffff); m.emissiveIntensity = 0.75; m.needsUpdate = true; lit.push(m);
    }
    // perches: lamp-post tops, then the front edges of roofs (nearest first), then tree crowns
    for (let x = -240; x < 240; x += 24) spots.push([x, 8.05, -11.5, Math.abs(x + 22) * 0.02 + R() * 0.3]);
    for (let x = -240; x < 240; x += 0.8) for (const z of [-7.6, 7.6]) spots.push([x, 0.3, z + (R() - 0.5) * 0.6, 0.3 + Math.abs(x + 22) * 0.008 + R() * 0.6]);
    for (let x = -240; x < 240; x += 1.1) for (let z = 14; z < 72; z += 1.1) spots.push([x + (R() - 0.5) * 0.5, 0.03, z + (R() - 0.5) * 0.5, 1.2 + Math.abs(x + 22) * 0.008 + Math.abs(z - 30) * 0.01 + R() * 1.2]);
    for (const b of C.buildings) { if (Math.abs(b.x + 10) > 200) continue;
      for (let x = b.x - b.w / 2 + 0.4; x < b.x + b.w / 2 - 0.3; x += 0.55) spots.push([x, b.h, b.z + b.d / 2 - 0.2, 0.5 + Math.abs(x + 20) * 0.012 + Math.abs(b.z) * 0.02 + b.h * 0.01 + R() * 1.5]);
      for (let x = b.x - b.w / 2 + 0.4; x < b.x + b.w / 2 - 0.3; x += 0.7) for (let z = b.z + b.d / 2 - 1; z > b.z - b.d / 2 + 0.5; z -= 1.4)
        spots.push([x, b.h, z, 4 + Math.abs(x + 20) * 0.012 + Math.abs(b.z) * 0.02 + R() * 2]); }
    spots.sort((a, b) => a[3] - b[3]);
    spots.length = Math.min(spots.length, NO); while (spots.length < NO) spots.push(spots[spots.length % 800]);
    spots.forEach(s => s.push(R()));
    const dot = canvasTex(C, 64, g2 => { const gr = g2.createRadialGradient(32, 32, 0, 32, 32, 32);
      gr.addColorStop(0, 'rgba(255,240,170,1)'); gr.addColorStop(0.25, 'rgba(255,210,80,0.8)'); gr.addColorStop(1, 'rgba(255,190,40,0)'); g2.fillStyle = gr; g2.fillRect(0, 0, 64, 64); });
    const gg = new THREE.BufferGeometry(); gg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(NO * 2 * 3), 3));
    glow = new THREE.Points(gg, new THREE.PointsMaterial({ map: dot, size: 0.22, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
    glow.frustumCulled = false; C.scene.add(glow);
    owls = new THREE.InstancedMesh(owlGeo(C), new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.9, flatShading: true }), NO); owls.frustumCulled = false; C.scene.add(owls);
    eyes = new THREE.InstancedMesh(eyeGeo(C), new THREE.MeshBasicMaterial({ vertexColors: true }), NO); eyes.frustumCulled = false; C.scene.add(eyes);
    const c = new THREE.Color(), PAL = [0x9a7a55, 0x8a6a48, 0xb08a60, 0x7a5d40, 0xc9b79a];
    for (let i = 0; i < NO; i++) owls.setColorAt(i, c.setHex(PAL[Math.floor(R() * PAL.length)]));
    // hero: the second owl on the first lamp, with a head that turns
    const lamp0 = spots[0];
    hero = new THREE.Group(); hero.position.set(lamp0[0] - 0.45, 8.05, -11.5);
    const body = new THREE.Mesh(owlGeo(C, 'body'), new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.9, flatShading: true, color: 0xb08a60 }));
    heroHead = new THREE.Group(); heroHead.position.set(0, 0.36, 0);
    const hg = owlGeo(C, 'head'); hg.translate(0, -0.36, 0); const hm = new THREE.Mesh(hg, body.material);
    const he = eyeGeo(C); he.translate(0, -0.36, 0); heroHead.add(hm, new THREE.Mesh(he, new THREE.MeshBasicMaterial({ vertexColors: true })));
    hero.add(body, heroHead); hero.scale.setScalar(1.6); hero.rotation.y = -Math.PI / 2 + 0.3; C.scene.add(hero);
    body.visible = true; hero.userData.head = heroHead;
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t, n = Math.min(NO, Math.round(N(d)));
    C.sun.intensity = 0.55; C.sun.color.set(0x9fb6ff); C.hemi.intensity = 0.7; C.hemi.color.set(0x7f96d9);
    const sky = new THREE.Color(0x070b1a); C.scene.fog.color.copy(sky); C.scene.background = sky; C.scene.fog.near = 200; C.scene.fog.far = 1600;
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s1 = new THREE.Vector3(2, 2, 2), up = new THREE.Vector3(0, 1, 0), GP = glow.geometry.attributes.position.array;
    for (let i = 0; i < NO; i++) { const s = spots[i];
      if (i >= n || i === 1) { m4.makeScale(0, 0, 0); owls.setMatrixAt(i, m4); eyes.setMatrixAt(i, m4); continue; }
      const th = -Math.PI / 2 + 0.6 * Math.sin(t * 0.4 + s[4] * 20) * (s[4] > 0.7 ? 1 : 0.2);      // facing the street (+z)
      q.setFromAxisAngle(up, th);
      m4.compose(v.set(s[0], s[1], s[2]), q, s1); owls.setMatrixAt(i, m4); eyes.setMatrixAt(i, m4);
      const c = Math.cos(th), sn = Math.sin(th), blink = Math.sin(t * 1.3 + s[4] * 40) > 0.97 ? 0 : 1;
      for (const ez of [0.04, -0.04]) { const lx = 0.13 * 2, lz = ez * 2, k = (i * 2 + (ez > 0 ? 0 : 1)) * 3;
        GP[k] = s[0] + lx * c + lz * sn; GP[k + 1] = blink ? s[1] + 0.375 * 2 : -99; GP[k + 2] = s[2] - lx * sn + lz * c; } }
    for (let k = n * 6; k < NO * 6; k++) GP[k] = -99;
    if (n > 1) { GP[3 * 3 + 1] = -99; GP[2 * 3 + 1] = -99; }
    glow.geometry.attributes.position.needsUpdate = true;
    glow.material.size = 0.5 + 0.6 * Math.min(1, Math.max(0, d - 4) / 6);
    owls.instanceMatrix.needsUpdate = eyes.instanceMatrix.needsUpdate = true;
    // the hero's head swivels: a slow look around, up to ~270 degrees
    const ph = (t % 6) / 6, sw = ph < 0.5 ? Math.sin(ph * 2 * Math.PI - Math.PI / 2) * 0.5 + 0.5 : 1 - (ph - 0.5) * 2;
    heroHead.rotation.y = -sw * 4.71 * 0.5; hero.visible = d < 9;
  },
});
