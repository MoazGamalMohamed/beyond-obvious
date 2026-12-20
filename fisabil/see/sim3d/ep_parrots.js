// FS-V «لو الببغاوات اتضاعفت كل يوم؟» — 10 macaws in the park trees today, twice as many every day.
// Facts: a sulphur-crested cockatoo named Snowball moves in time with the beat of music, the first clear case of
// beat-keeping in an animal (Patel et al., Current Biology 19, 827-830, 2009); the African grey parrot Alex learned
// more than 100 English words (Pepperberg, Harvard/Brandeis); large macaws can live 50 years or more (Smithsonian's
// National Zoo; Animal Diversity Web). Species shown: scarlet, blue-and-yellow, green-winged and hyacinth macaws.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { merged } from './mech.js';

const N = d => 10 * Math.pow(2, d), NMAX = 40960;
let sp = [], ims = [], HERO = null, branches;
function macaw(C, body, wing, belly, face, tail) {    // perched macaw ~85 cm, facing +x, tail hanging down behind
  const { THREE } = C, K = 0x111111, W = 0xf4f1ea, B = 0x2a2a2a;
  return merged(C, [
    [new THREE.CapsuleGeometry(0.075, 0.16, 4, 10), body, { p: [0, 0.19, 0], r: [0, 0, -0.25] }],
    [new THREE.SphereGeometry(0.07, 10, 8), belly, { p: [0.04, 0.15, 0], s: [0.8, 1.3, 1] }],
    [new THREE.SphereGeometry(0.065, 10, 8), body, { p: [0.05, 0.34, 0] }],
    [new THREE.SphereGeometry(0.04, 8, 6), face, { p: [0.08, 0.33, 0.035], s: [0.6, 0.9, 0.6] }], [new THREE.SphereGeometry(0.04, 8, 6), face, { p: [0.08, 0.33, -0.035], s: [0.6, 0.9, 0.6] }],
    [new THREE.SphereGeometry(0.011, 6, 5), K, { p: [0.095, 0.35, 0.05] }], [new THREE.SphereGeometry(0.011, 6, 5), K, { p: [0.095, 0.35, -0.05] }],
    [new THREE.ConeGeometry(0.03, 0.07, 6), B, { p: [0.12, 0.31, 0], r: [0, 0, -2.3] }],
    [new THREE.SphereGeometry(0.075, 8, 6), wing, { p: [-0.02, 0.2, 0.06], s: [1.5, 0.9, 0.35], r: [0, 0, -0.35] }],
    [new THREE.SphereGeometry(0.075, 8, 6), wing, { p: [-0.02, 0.2, -0.06], s: [1.5, 0.9, 0.35], r: [0, 0, -0.35] }],
    [new THREE.BoxGeometry(0.05, 0.38, 0.03), tail, { p: [-0.11, -0.06, 0], r: [0, 0, -0.32] }],
    [new THREE.CylinderGeometry(0.012, 0.012, 0.05, 5), 0x555555, { p: [0.01, 0.03, 0.03] }], [new THREE.CylinderGeometry(0.012, 0.012, 0.05, 5), 0x555555, { p: [0.01, 0.03, -0.03] }],
  ]);
}
export default makeEpisode({
  title: 'لو الببغاوات اتضاعفت كل يوم؟',
  hook: 'ده شكل الشارع بعد ١٢ يوم!',
  end: 12, hookShot: 'PR_ST', sound: 'birds', reveal: 26.0,
  shots: Object.assign({}, SHOTS, {
    PR_TREE: { p: [0, 2.6, 42], p2: [-2, 2.6, 43], look: [-14, 2.6, 49], fov: 55 },
    PR_LAMP: { p: [-33, 5.5, -2], p2: [-32, 5.6, -2.4], look: [-23.1, 7.6, -11.5], fov: 34 },
    PR_ROOF: { p: [-36, 6, 6], p2: [-31, 6.5, 5], look: [-14, 9, -16], fov: 55 },
    PR_ST: { p: [-6, 2.5, 9], p2: [-12, 2.8, 8.5], look: [-26, 15, -16], fov: 62 },
  }),
  stages: [
    [4.3, 8.0, 'PR0', 0, 0, 'النهارده: ١٠ ببغاوات في الجنينة', 'الببغاء بيرقص على الإيقاع… زي الإنسان!'],
    [8.0, 11.5, 'PR0', 0, 5, 'كل يوم العدد بيتضاعف…', 'ببغاء اسمه أليكس اتعلم أكتر من ١٠٠ كلمة'],
    [11.5, 15.0, 'PR_TREE', 5, 7, 'الشجر كله ألوان!', ''],
    [15.0, 18.5, 'PR_LAMP', 7, 9, 'وقفوا على أعمدة النور!', ''],
    [18.5, 22.0, 'PR_ROOF', 9, 11, 'الببغاوات طلعت على العمارات!', ''],
    [22.0, 26.0, 'PR_ST', 11, 12, 'العمارات بقت ملونة!', ''],
    [26.0, 30.0, 'PR_ROOF', 12, 12, '٤٠ ألف ببغاء!', 'الماكاو ممكن يعيش أكتر من ٥٠ سنة'],
    [30.0, 38.0, 'PR_ST', 12, 12, 'وكل ده بدأ بـ ١٠.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الببغاوات',
  stats: d => ['بيعيش: ٥٠ سنة وأكتر'],
  ask: 'لو عندك ببغاء… هتعلمه يقول إيه؟',
  state: (d, t) => {
    const o = { people: 1 };
    if (HERO && t >= 4.3 && t < 11.5) { const [x, y, z] = HERO, k = (t - 4.3) / 7.2, ux = Math.cos(0.4), uz = Math.sin(0.4), D = 1.9 - 0.3 * k;
      o.shot = { p: [x + ux * D - uz * 0.6, y + 0.15, z + uz * D + ux * 0.6], look: [x, y + 0.05, z], fov: 40, wob: 0.02 }; o.k = 0; }
    return o;
  },
  init(C) {
    const { THREE } = C, R = C.rng(19);
    const park = C.trees.filter(T => T.born === 0);
    park.sort((a, b) => Math.hypot(a.g.position.x + 20, a.g.position.z - 40) - Math.hypot(b.g.position.x + 20, b.g.position.z - 40));
    const bG = [], per = park.map((T, ti) => {
      const { x, z } = T.g.position, s = T.s, y = 2.0 * s, a0 = ti === 0 ? 0.4 : R() * 6.28, out = [];
      for (let b = 0; b < 4; b++) { const a = a0 + b * 1.5708, L = 1.9 * s;
        bG.push([x + Math.cos(a) * L / 2, y, z + Math.sin(a) * L / 2, a, L, s]);
        for (const f of [0.45, 0.65, 0.88]) out.push([x + Math.cos(a) * L * f, y + 0.08 * s, z + Math.sin(a) * L * f, -a + (R() < 0.5 ? 1.57 : -1.57) + (R() - 0.5) * 0.8]); }
      return out;
    });
    for (let r = 0; r < 12; r++) per.forEach(p => sp.push(p[r]));
    const hero = per[0][11]; sp.splice(sp.indexOf(hero), 1); sp.unshift(hero); hero[3] = -0.4 + 0.2; HERO = hero.slice(0, 3);
    for (let lx = -240; lx < 240; lx += 24) for (const f of [0.2, 0.6, 1.0]) sp.push([lx + f, 8.17, -11.5, (R() < 0.5 ? 1.57 : -1.57) + (R() - 0.5) * 0.4]);
    // window ledges on the street-facing walls: nearest buildings first, low floors first
    const fr = C.buildings.filter(b => (b.z < 0 && b.z + b.d / 2 > -40) || (b.z > 80 && b.z - b.d / 2 < 100))
      .sort((a, b) => Math.abs(a.x + 20) * (a.z > 0 ? 1.6 : 1) - Math.abs(b.x + 20) * (b.z > 0 ? 1.6 : 1));
    const ledges = [];
    for (const b of fr) {
      const north = b.z < 0, zf = north ? b.z + b.d / 2 + 0.25 : b.z - b.d / 2 - 0.25, yaw = north ? -1.57 : 1.57;
      for (let f = 1; f < Math.floor(b.h / 3); f++) { const y = 3 * f + 0.35; ledges.push([b.x, y - 0.06, zf, b.w]);
        for (let x = -b.w / 2 + 0.4; x <= b.w / 2 - 0.4; x += 0.7) sp.push([b.x + x, y, zf, yaw + (R() - 0.5) * 0.5]); }
      if (sp.length > NMAX) break;
    }
    const lm = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 0.12, 0.5), new THREE.MeshStandardMaterial({ color: 0xe9e4da }), ledges.length);
    ledges.forEach(([x, y, z, w], i) => lm.setMatrixAt(i, new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion(), new THREE.Vector3(w, 1, 1))));
    C.scene.add(lm);
    sp.length = Math.min(sp.length, NMAX);
    const species = [
      macaw(C, 0xe0201b, 0xe0201b, 0xe0201b, 0xf4f1ea, 0xe0201b), macaw(C, 0x1f7fe0, 0x1f6fd0, 0xffc21a, 0xf4f1ea, 0x1f6fd0),
      macaw(C, 0xc8161d, 0x23a35a, 0xc8161d, 0xf4f1ea, 0x1f6fd0), macaw(C, 0x2a3fb8, 0x2a3fb8, 0x2a3fb8, 0xffd21a, 0x2a3fb8),
    ];
    // scarlet wings carry a yellow band + blue tips: paint them in by recolouring the wing vertices of species 0
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.55, flatShading: true });
    ims = species.map(g => { const im = new THREE.InstancedMesh(g, mat, Math.ceil(NMAX / 4) + 4); im.frustumCulled = false; C.scene.add(im); return im; });
    branches = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.07, 0.11, 1, 6).rotateZ(Math.PI / 2), new THREE.MeshStandardMaterial({ color: 0x7a5230, flatShading: true }), bG.length);
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0);
    bG.forEach(([x, y, z, a, L, s], i) => { m4.compose(new THREE.Vector3(x, y, z), q.setFromAxisAngle(up, -a), new THREE.Vector3(L, s, s)); branches.setMatrixAt(i, m4); });
    C.scene.add(branches);
  },
  update(C, st) {
    const { THREE } = C, t = st.t, n = Math.min(sp.length, Math.round(N(st.d))), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s = new THREE.Vector3(1, 1, 1), Z = new THREE.Matrix4().makeScale(0, 0, 0);
    const cnt = [0, 0, 0, 0];
    for (let i = 0; i < sp.length; i++) {
      const k = i % 4, j = cnt[k]++;
      if (i >= n) { ims[k].setMatrixAt(j, Z); continue; }
      const [x, y, z, a] = sp[i], sc = i < 1600 ? 1 : 1.3, bob = Math.max(0, Math.sin(t * 2.2 + i * 1.7)) * 0.12;   // head-bobbing to the beat
      m4.compose(v.set(x, y, z), q.setFromEuler(e.set(0, a + 0.15 * Math.sin(t * 0.8 + i), -bob)), s.setScalar(sc)); ims[k].setMatrixAt(j, m4);
    }
    ims.forEach(im => { im.instanceMatrix.needsUpdate = true; });
  },
});
