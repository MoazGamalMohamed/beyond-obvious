// FS-V «لو الكسلان اتضاعف كل يوم؟» — 2 sloths hanging in the park trees today, twice as many every day.
// Facts (WWF; Smithsonian's National Zoo; Sloth Conservation Foundation): a three-toed sloth moves only about 40 m a
// day; green algae grow in its fur and help camouflage it (Pauli et al., Proc. R. Soc. B 2014); it climbs down to
// the ground only about once a week, to go to the toilet; it spends almost all its life hanging upside down.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { merged } from './mech.js';

const N = d => 2 * Math.pow(2, d), NMAX = 4096;
let hang, crawl, branches, HS = [], GS = [], HERO = null;
const COLS = [0xa8916c, 0x9c9068, 0xb09a72, 0x98956a, 0xa48e6a];
function face(C, x, y, z) {
  const { THREE } = C, F = 0xe9dcc2, K = 0x2a1d14, D = 0x4a3426;
  return [
    [new THREE.SphereGeometry(0.11, 10, 8), 0xffffff, { p: [x, y, z] }],
    [new THREE.SphereGeometry(0.085, 10, 8), F, { p: [x + 0.04, y, z], s: [0.7, 1, 1.05] }],
    [new THREE.SphereGeometry(0.03, 6, 5), D, { p: [x + 0.085, y + 0.015, z + 0.04], s: [0.6, 0.8, 1.6], r: [0.5, 0, 0] }],
    [new THREE.SphereGeometry(0.03, 6, 5), D, { p: [x + 0.085, y + 0.015, z - 0.04], s: [0.6, 0.8, 1.6], r: [-0.5, 0, 0] }],
    [new THREE.SphereGeometry(0.012, 6, 5), K, { p: [x + 0.1, y + 0.02, z + 0.04] }], [new THREE.SphereGeometry(0.012, 6, 5), K, { p: [x + 0.1, y + 0.02, z - 0.04] }],
    [new THREE.SphereGeometry(0.016, 6, 5), K, { p: [x + 0.12, y - 0.02, z] }],
    [new THREE.TorusGeometry(0.025, 0.005, 4, 8, Math.PI), K, { p: [x + 0.115, y - 0.04, z], r: [0, Math.PI / 2, Math.PI] }],
  ];
}
function hangGeo(C) {                                   // hanging under a branch (branch at y=0), body along x, face looking out (+x, down)
  const { THREE } = C, W = 0xffffff, H = 0xd9cdb0;
  const limb = (x, z) => [new THREE.CylinderGeometry(0.035, 0.04, 0.3, 6), W, { p: [x, -0.14, z], r: [z * 1.2, 0, 0] }];
  const claw = (x, z) => [new THREE.TorusGeometry(0.035, 0.008, 4, 6, Math.PI), H, { p: [x, 0.01, z], r: [0, Math.PI / 2, 0] }];
  return merged(C, [
    [new THREE.CapsuleGeometry(0.14, 0.32, 4, 10), W, { p: [0, -0.3, 0], r: [0, 0, Math.PI / 2] }],
    limb(0.17, 0.06), limb(0.17, -0.06), limb(-0.17, 0.06), limb(-0.17, -0.06),
    claw(0.17, 0.0), claw(-0.17, 0.0),
    ...face(C, 0.34, -0.36, 0),
  ]);
}
function crawlGeo(C) {                                  // crawling on the ground, facing +x
  const { THREE } = C, W = 0xffffff;
  const leg = (x, z) => [new THREE.CylinderGeometry(0.035, 0.03, 0.32, 6), W, { p: [x, 0.1, z * 1.4], r: [Math.sign(z) * 1.1, 0, -x * 1.5] }];
  return merged(C, [
    [new THREE.CapsuleGeometry(0.14, 0.3, 4, 10), W, { p: [0, 0.2, 0], r: [0, 0, Math.PI / 2] }],
    leg(0.2, 0.13), leg(0.2, -0.13), leg(-0.17, 0.13), leg(-0.17, -0.13),
    ...face(C, 0.33, 0.27, 0),
  ]);
}
export default makeEpisode({
  title: 'لو الكسلان اتضاعف كل يوم؟',
  hook: 'ده شكل الجنينة بعد ١١ يوم!',
  end: 11, hookShot: 'SL_PARK', sound: 'birds', reveal: 26.0,
  shots: Object.assign({}, SHOTS, {
    SL_PARK: { p: [0, 2.6, 42], p2: [-2, 2.6, 43], look: [-14, 3.2, 49], fov: 55 },
    SL_LAMP: { p: [-33, 5.5, -2], p2: [-32, 5.6, -2.4], look: [-23.1, 7.3, -11.5], fov: 32 },
    SL_GR: { p: [12, 1.4, 64], p2: [8, 1.4, 61], look: [-14, 0.6, 40], fov: 55 },
  }),
  stages: [
    [4.3, 8.0, 'SL0', 0, 0, 'النهارده: ٢ كسلان في الجنينة', 'بيتحرك حوالي ٤٠ متر بس في اليوم'],
    [8.0, 11.5, 'SL0', 0, 6, 'كل يوم العدد بيتضاعف…', 'في فروه طحالب خضرا بتعيش معاه'],
    [11.5, 15.0, 'SL_PARK', 6, 8, 'كل شجرة عليها كسلان!', ''],
    [15.0, 18.5, 'SL_LAMP', 8, 9.2, 'وعلى أعمدة النور كمان!', ''],
    [18.5, 22.0, 'SL_GR', 9.2, 10, 'مفيش فرع فاضي… نزلوا الأرض!', ''],
    [22.0, 26.0, 'SL_PARK', 10, 11, 'الجنينة بقت زحمة… بالراحة.', ''],
    [26.0, 30.0, 'SL_GR', 11, 11, '٤ آلاف كسلان!', 'بينزل من الشجرة مرة في الأسبوع بس… عشان الحمام!'],
    [30.0, 38.0, 'SL_PARK', 11, 11, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الكسالى',
  stats: d => ['سرعته: حوالي ٤٠ متر في اليوم'],
  ask: 'مين فيهم شبهك يوم الجمعة؟',
  state: (d, t) => {
    const o = { people: 1 };
    if (HERO && t >= 4.3 && t < 11.5) { const [x, y, z] = HERO, k = (t - 4.3) / 7.2; const ux = Math.cos(0.4), uz = Math.sin(0.4), D = 2.6 - 0.4 * k; o.shot = { p: [x + ux * D - uz * 0.8, y - 0.75, z + uz * D + ux * 0.8], look: [x + ux * 0.3, y - 0.62, z + uz * 0.3], fov: 40, wob: 0.02 }; o.k = 0; }
    return o;
  },
  init(C) {
    const { THREE } = C, R = C.rng(12);
    const park = C.trees.filter(T => T.born === 0);
    park.sort((a, b) => Math.hypot(a.g.position.x + 20, a.g.position.z - 40) - Math.hypot(b.g.position.x + 20, b.g.position.z - 40));
    const bG = [];
    // 4 branches per tree; 2 hanging spots per branch, filled round-robin: one sloth per tree first
    const per = park.map((T, ti) => {
      const { x, z } = T.g.position, s = T.s, y = 2.0 * s, a0 = ti === 0 ? 0.4 : R() * 6.28, sp = [];
      for (let b = 0; b < 4; b++) { const a = a0 + b * 1.5708, L = 1.9 * s;
        bG.push([x + Math.cos(a) * L / 2, y, z + Math.sin(a) * L / 2, a, L, s]);
        for (const f of [0.5, 0.88]) sp.push([x + Math.cos(a) * L * f, y - 0.07 * s, z + Math.sin(a) * L * f, -a + (f > 0.7 ? 0 : Math.PI)]); }
      return sp;
    });
    const lamps = []; for (let lx = -240; lx < 240; lx += 24) lamps.push([lx + 0.9, 7.82, -11.5, 0.3 * (R() - 0.5)]);
    for (let r = 0; r < 8; r++) { per.forEach(sp => HS.push(sp[r])); if (r === 2) HS.push(...lamps); }
    // the hero: nearest tree, turned so its face looks at the camera side (+x,+z)
    const hs = per[0][1]; HS.splice(HS.indexOf(hs), 1); HS.splice(0, 0, hs);   // hero = outer spot of the nearest tree's first branch
    HERO = [hs[0], hs[1], hs[2]];
    for (let i = HS.length; i < NMAX; i++) {             // the rest crawl on the park grass around the trees
      const a = i * 2.39996, r = 1.0 * Math.sqrt(i - HS.length + 30);
      GS.push([-20 + Math.cos(a) * r * 1.6, 40 + Math.sin(a) * r * 0.75, R() * 6.28, R()]);
    }
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.95, flatShading: true });
    hang = new THREE.InstancedMesh(hangGeo(C), mat, HS.length); hang.frustumCulled = false; C.scene.add(hang);
    crawl = new THREE.InstancedMesh(crawlGeo(C), mat, GS.length); crawl.frustumCulled = false; C.scene.add(crawl);
    const c = new THREE.Color();
    for (let i = 0; i < HS.length; i++) hang.setColorAt(i, c.setHex(COLS[i % COLS.length]));
    for (let i = 0; i < GS.length; i++) crawl.setColorAt(i, c.setHex(COLS[(i * 3) % COLS.length]));
    branches = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.07, 0.11, 1, 6).rotateZ(Math.PI / 2), new THREE.MeshStandardMaterial({ color: 0x7a5230, flatShading: true }), bG.length);
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0);
    bG.forEach(([x, y, z, a, L, s], i) => { m4.compose(new THREE.Vector3(x, y, z), q.setFromAxisAngle(up, -a), new THREE.Vector3(L, s, s)); branches.setMatrixAt(i, m4); });
    C.scene.add(branches);
  },
  update(C, st) {
    const { THREE } = C, t = st.t, n = Math.min(NMAX, Math.round(N(st.d))), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), v = new THREE.Vector3(), s = new THREE.Vector3(1, 1, 1), Z = new THREE.Matrix4().makeScale(0, 0, 0);
    for (let i = 0; i < HS.length; i++) {
      if (i >= n) { hang.setMatrixAt(i, Z); continue; }
      const [x, y, z, a] = HS[i];
      m4.compose(v.set(x, y, z), q.setFromAxisAngle(up, a + 0.06 * Math.sin(t * 0.3 + i)), s.setScalar(1.4)); hang.setMatrixAt(i, m4);
    }
    for (let i = 0; i < GS.length; i++) {
      if (i + HS.length >= n) { crawl.setMatrixAt(i, Z); continue; }
      const [x, z, a, r] = GS[i], mv = 0.02 * t;            // ~40 m a day → barely moves on screen
      m4.compose(v.set(x + Math.cos(a) * mv, 0.03, z - Math.sin(a) * mv), q.setFromAxisAngle(up, a), s); crawl.setMatrixAt(i, m4);
    }
    hang.instanceMatrix.needsUpdate = crawl.instanceMatrix.needsUpdate = true;
  },
});
