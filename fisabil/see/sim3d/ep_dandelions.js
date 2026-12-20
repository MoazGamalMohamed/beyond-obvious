// FS-V «لو بذور زهرة الأمنيات اتضاعفت كل يوم؟» — one dandelion clock today; its seeds double every day.
// Facts: a dandelion (Taraxacum officinale) seed head carries roughly 150-200 seeds; each seed hangs under a porous
// "parachute" (pappus) of ~100 bristles that holds a separated vortex ring of air above it, which keeps it aloft
// (Cummins et al., Nature 562, 414-418, 2018); seeds can drift for kilometres.
// Visual flowers: one instance stands for a small clump; numbers on screen are seeds (150 x 2^d).
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex, merged } from './mech.js';

const NS = 22000, NF = 9000, N = d => 150 * Math.pow(2, d);
let park, seeds, sS = [], flowers, fS = [], hero, heroSeeds;
const ramp = (d, a, b) => Math.max(0, Math.min(1, (d - a) / (b - a)));
export default makeEpisode({
  title: 'لو بذور زهرة الأمنيات اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ٢٠ يوم!',
  end: 20, hookShot: 'DN_UP', sound: 'wind', reveal: 22.0,
  shots: Object.assign({}, SHOTS, {
    DN: { p: [-19.3, 0.42, 40.75], p2: [-19.38, 0.42, 40.65], look: [-20, 0.5, 40], fov: 45, wob: 0.02 },
    DN_LAWN: { p: [12, 5, 76], p2: [6, 4.6, 72], look: [-14, 2, 34], fov: 55 },
    DN_UP: { p: [-20, 2.5, 36], p2: [-17, 2.6, 33], look: [0, 50, -30], fov: 70 },
    DN_ST: { p: [-60, 3, 11], p2: [-52, 3, 10.6], look: [20, 3, 0], fov: 58 },
  }),
  stages: [
    [4.3, 8.0, 'DN', 0, 0, 'النهارده: زهرة واحدة في الجنينة', 'اسمها الهندباء… فيها حوالي ١٥٠ بذرة'],
    [8.0, 11.5, 'DN_LAWN', 0, 6, 'كل يوم البذور بتتضاعف…', 'كل بذرة ليها باراشوت مخرّم بيعمل دوامة هوا تشيلها'],
    [11.5, 15.0, 'DN_UP', 6, 10, 'البذور طايرة في كل حتة!', ''],
    [15.0, 18.5, 'DN_LAWN', 10, 14, 'الجنينة بقت صفرا!', ''],
    [18.5, 22.0, 'DN_ST', 14, 17, 'الزهور طلعت من شقوق الشارع!', ''],
    [22.0, 26.0, 'AER_LOW', 17, 20, 'السما مليانة باراشوتات!', ''],
    [26.0, 30.0, 'DN_UP', 20, 20, '١٥٧ مليون بذرة!', 'البذرة ممكن تطير كيلومترات بعيد عن أمها'],
    [30.0, 38.0, 'AER_LOW', 20, 20, 'وكل ده بدأ بزهرة واحدة.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد البذور',
  stats: d => ['عدد الزهور: ' + bigWords(Math.max(1, Math.round(N(d) / 150)))],
  ask: 'نفخت في زهرة الأمنيات قبل كده؟ اتمنيت إيه؟',
  state: d => ({ people: d < 17 ? 1 : 0.6 }),
  init(C) {
    const { THREE } = C, R = C.rng(111);
    const fluff = canvasTex(C, 64, g => { g.clearRect(0, 0, 64, 64); g.strokeStyle = 'rgba(255,255,255,0.95)'; g.lineWidth = 1.4;
      for (let k = 0; k < 18; k++) { const a = k / 18 * 6.283; g.beginPath(); g.moveTo(32, 40); g.lineTo(32 + Math.cos(a) * 26, 26 + Math.sin(a) * 14); g.stroke(); }
      g.strokeStyle = 'rgba(240,240,230,0.9)'; g.lineWidth = 1.2; g.beginPath(); g.moveTo(32, 40); g.lineTo(32, 62); g.stroke();
      g.fillStyle = '#8a6a3a'; g.fillRect(30, 56, 4, 7); });
    const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(NS * 3), 3));
    seeds = new THREE.Points(sg, new THREE.PointsMaterial({ map: fluff, size: 0.35, transparent: true, depthWrite: false, alphaTest: 0.05 }));
    seeds.frustumCulled = false; C.scene.add(seeds);
    for (let i = 0; i < NS; i++) sS.push([R(), R(), R(), R(), R()]);
    // flowers: yellow heads and white clocks on stems (one instance = a small clump)
    const fgeo = merged(C, [
      [new THREE.CylinderGeometry(0.012, 0.015, 0.3, 4), 0x4f9a3a, { p: [0, 0.15, 0] }],
      [new THREE.CylinderGeometry(0.06, 0.04, 0.03, 10), 0xffffff, { p: [0, 0.31, 0] }],
      [new THREE.CylinderGeometry(0.012, 0.015, 0.24, 4), 0x4f9a3a, { p: [0.12, 0.12, 0.05], r: [0, 0, -0.2] }],
      [new THREE.CylinderGeometry(0.055, 0.035, 0.03, 10), 0xffffff, { p: [0.145, 0.245, 0.05] }],
      [new THREE.ConeGeometry(0.09, 0.05, 5), 0x3f8f3a, { p: [0, 0.025, 0], r: [Math.PI, 0, 0] }],
    ]);
    flowers = new THREE.InstancedMesh(fgeo, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.8 }), NF); flowers.frustumCulled = false; C.scene.add(flowers);
    const c = new THREE.Color();
    for (let i = 0; i < NF; i++) {
      const road = i % 5 === 4;
      const x = -20 + (R() - 0.5) * 460 * Math.min(1, 0.02 + i / NF * 1.3), z = road ? (R() - 0.5) * 18 : 14 + R() * 56;
      fS.push([x, z, R() * 6.3, R(), road ? 1 : 0]); flowers.setColorAt(i, c.setHex(R() < 0.75 ? 0xffd21f : 0xf6f6ee));
    }
    // the hero clock: a white sphere of seeds on a stem
    hero = new THREE.Group(); hero.position.set(-20, 0, 40);
    const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.006, 0.008, 0.36, 6), new THREE.MeshStandardMaterial({ color: 0x4f9a3a })); stem.position.y = 0.18; hero.add(stem);
    const core = new THREE.Mesh(new THREE.SphereGeometry(0.012, 8, 6), new THREE.MeshStandardMaterial({ color: 0x9a7a4a })); core.position.y = 0.37; hero.add(core);
    const hp = new Float32Array(150 * 3);
    for (let i = 0; i < 150; i++) { const z = R() * 2 - 1, a = R() * 6.283, q = Math.sqrt(1 - z * z); hp[i * 3] = q * Math.cos(a) * 0.045; hp[i * 3 + 1] = 0.37 + z * 0.045; hp[i * 3 + 2] = q * Math.sin(a) * 0.045; }
    const hg = new THREE.BufferGeometry(); hg.setAttribute('position', new THREE.BufferAttribute(hp, 3));
    heroSeeds = new THREE.Points(hg, new THREE.PointsMaterial({ map: fluff, size: 0.03, transparent: true, depthWrite: false, alphaTest: 0.05 })); hero.add(heroSeeds);
    const leaf = new THREE.Mesh(new THREE.ConeGeometry(0.12, 0.05, 6), new THREE.MeshStandardMaterial({ color: 0x3f8f3a, flatShading: true })); leaf.rotation.x = Math.PI; leaf.position.y = 0.03; hero.add(leaf);
    C.scene.add(hero);
    for (const t of C.trees) if (Math.hypot(t.g.position.x + 20, t.g.position.z - 40) < 4) t.g.position.y = -80;
    park = C.scene.children.find(o => o.isMesh && Math.abs(o.position.z - 42) < 0.01 && Math.abs(o.position.y - 0.03) < 0.001);
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t, n = N(d);
    // seeds in the air: drift with the breeze, slowly sinking and rising in gusts; spread from the park to the city
    const show = Math.min(NS, Math.round(NS * Math.min(1, Math.log2(n / 150 + 1) / 18) ** 1.1)), spread = Math.min(1, Math.log2(n / 150 + 1) / 14);
    const P = seeds.geometry.attributes.position.array;
    for (let i = 0; i < NS; i++) { const r = sS[i];
      if (i >= show || d < 0.3) { P[i * 3 + 1] = -99; continue; }
      const L = 40 + 420 * spread, x = -20 - L / 2 + (((r[0] * L + t * (1.2 + r[3])) % L) + L) % L;
      P[i * 3] = x; P[i * 3 + 1] = 0.5 + r[1] * (3 + 60 * spread * spread) + Math.sin(t * 0.8 + r[4] * 20) * 0.8;
      P[i * 3 + 2] = 40 - 60 * spread * r[2] + (r[2] - 0.3) * (20 + 120 * spread) + Math.cos(t * 0.6 + r[3] * 9) * 0.6; }
    seeds.geometry.attributes.position.needsUpdate = true;
    seeds.material.size = 0.3 + 1.6 * spread;
    // flowers on the ground: one per 150 seeds, drawn as clumps; road ones only after day 14
    const nf = Math.min(NF, Math.round(n / 150 * 3));
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0);
    for (let i = 0; i < NF; i++) { const f = fS[i];
      const ok = i < nf && i > 0 && (!f[4] || d >= 14);
      if (!ok) { m4.makeScale(0, 0, 0); flowers.setMatrixAt(i, m4); continue; }
      q.setFromAxisAngle(up, f[2] + 0.1 * Math.sin(t + f[3] * 9)); const sc = 2.2 + f[3] * 1.4;
      m4.compose(v.set(f[0], f[4] ? 0.02 : 0.03, f[1]), q, s.set(sc, sc, sc)); flowers.setMatrixAt(i, m4); }
    flowers.instanceMatrix.needsUpdate = true;
    // the hero clock loses its seeds on day 0 → 1
    if (park) park.material.color.set(0x7cc576).lerp(new THREE.Color(0xd8cf3c), ramp(d, 8, 11.5) * 0.8);
    heroSeeds.material.opacity = 1 - ramp(d, 0.1, 0.8);
  },
});
