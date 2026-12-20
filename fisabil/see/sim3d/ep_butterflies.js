// FS-V «لو الفراشات اتضاعفت كل يوم؟» — 100 butterflies in the park today, twice as many every day.
// Facts: monarch butterflies migrate up to ~4,800 km from Canada to Mexico (US Forest Service); butterflies taste
// with sensors on their feet; in Mexico's winter forests millions of monarchs cover whole trees.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { merged } from './mech.js';

let birds, sitting, bS = [];
const NB = 24000, NS = 6000;
const N = d => 100 * Math.pow(2, d);
export default makeEpisode({
  title: 'لو الفراشات اتضاعفت كل يوم؟',
  hook: 'ده شكل السما بعد ٢٢ يوم!',
  end: 22, hookShot: 'UPV', sound: 'birds', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { UPV: { p: [-20, 3, 30], p2: [-16, 3, 28], look: [10, 90, -40], fov: 70 } }),
  stages: [
    [4.3, 8.0, 'PARK', 0, 0, 'النهارده: ١٠٠ فراشة في الجنينة', 'الفراشة بتدوق الأكل برجليها!'],
    [8.0, 11.5, 'STREET', 0, 6, 'كل يوم العدد بيتضاعف…', ''],
    [11.5, 15.0, 'ROAD', 6, 10, 'الشارع بقى ألوان!', ''],
    [15.0, 18.5, 'UPV', 10, 14, 'وطاروا كلهم مرة واحدة!', 'فراشة المونارك بتهاجر لحد ٤٨٠٠ كم'],
    [18.5, 22.0, 'AER_LOW', 14, 18, 'السما بقت قوس قزح!', 'في المكسيك ملايين الفراشات بتغطي الشجر'],
    [22.0, 26.0, 'UPV', 18, 22, 'مش شايف الشمس من الفراشات!', ''],
    [26.0, 30.0, 'UPV', 22, 22, '٤٠٠ مليون فراشة!', ''],
    [30.0, 38.0, 'AER_LOW', 22, 22, 'وكل ده بدأ بـ ١٠٠ فراشة.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الفراشات',
  stats: d => {
    const s = [];
    if (d >= 6) s.push('الورد بيخلص');
    if (d >= 15) s.push('الشمس بتختفي');
    if (d >= 18) s.push('الناس بتتصور');
    return s;
  },
  ask: 'أنهي لون فراشة بتحبه؟',
  state: d => ({ people: d < 9 ? 1 : 0.3 }),
  init(C) {
    const { THREE } = C, W = 0xffffff, K = 0x222222;
    const wing = (x, z, sx, sz, ry) => [new THREE.CircleGeometry(0.1, 10), W, { p: [x, 0.01, z], s: [sx, sz, 1], r: [-Math.PI / 2, 0, ry] }];
    const geo = merged(C, [
      [new THREE.CylinderGeometry(0.012, 0.01, 0.16, 6), K, { r: [0, 0, Math.PI / 2] }],
      wing(0.03, 0.1, 1, 1.1, 0.3), wing(0.03, -0.1, 1, 1.1, -0.3), wing(-0.06, 0.08, 0.75, 0.8, -0.4), wing(-0.06, -0.08, 0.75, 0.8, 0.4),
    ]);
    const mat = new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.DoubleSide });   // unlit: wings stay bright against the sky
    birds = new THREE.InstancedMesh(geo, mat, NB); birds.frustumCulled = false; C.scene.add(birds);
    sitting = new THREE.InstancedMesh(geo, mat, NS); sitting.frustumCulled = false; C.scene.add(sitting);
    const R = C.rng(12); for (let i = 0; i < NB; i++) bS.push([R(), R(), R(), R()]);
    const PAL = [0xff8c00, 0xffd60a, 0x2ec4f1, 0xff4fa3, 0x9b5de5, 0x37d67a, 0xff3b3b, 0xffffff], c = new THREE.Color();
    for (let i = 0; i < NB; i++) birds.setColorAt(i, c.setHex(PAL[i % PAL.length]));
    for (let i = 0; i < NS; i++) sitting.setColorAt(i, c.setHex(PAL[(i * 3) % PAL.length]));
  },
  update(C, st) {
    const { THREE } = C, n = N(st.d), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3(), e = new THREE.Euler();
    const fly = st.d >= 10 ? Math.min(1, (st.d - 10) / 0.6) : 0;
    const nSit = fly > 0 ? 0 : Math.min(NS, Math.round(n)), nFly = fly > 0 ? Math.min(NB, Math.round(n)) : 0;
    for (let i = 0; i < NS; i++) {
      const r = bS[i];
      if (i >= nSit) { m4.makeScale(0, 0, 0); sitting.setMatrixAt(i, m4); continue; }
      const peck = Math.max(0, Math.sin(st.t * 4 + r[3] * 9)) * 0.4;
      e.set(0, r[2] * 6.3, -peck); q.setFromEuler(e);
      m4.compose(v.set(-20 + (r[0] - 0.5) * 160 * Math.min(1, 0.12 + i / 1500), 0.25 + 0.15 * Math.abs(Math.sin(st.t * 3 + r[3] * 9)), i % 2 ? 40 + (r[1] - 0.5) * 50 : (r[1] - 0.5) * 22), q, s.set(2, 2, 2 * (0.3 + 0.7 * Math.abs(Math.sin(st.t * 5 + r[3] * 9))))); sitting.setMatrixAt(i, m4);
    }
    // flying: a thick swirling flock above the city; denser and lower as numbers grow
    const top = 25 + 160 * Math.min(1, (st.d - 10) / 10);
    for (let i = 0; i < NB; i++) {
      const r = bS[i];
      if (i >= nFly) { m4.makeScale(0, 0, 0); birds.setMatrixAt(i, m4); continue; }
      const a = r[0] * 6.283 + st.t * (0.25 + 0.1 * r[3]), rad = 15 + r[1] * 230;
      const y = 8 + r[2] * top + 3 * Math.sin(st.t * 2 + r[3] * 9);
      v.set(-20 + Math.cos(a) * rad, y, -30 + Math.sin(a) * rad * 0.7);
      e.set(0.4 * Math.sin(st.t * 14 + r[3] * 20), -a - Math.PI / 2, 0); q.setFromEuler(e);
      const flap = 0.6 + 0.4 * Math.abs(Math.sin(st.t * 14 + r[3] * 20));
      m4.compose(v, q, s.set(3, 3, 3 * (0.25 + 0.75 * Math.abs(Math.sin(st.t * 12 + r[3] * 20))))); birds.setMatrixAt(i, m4);
    }
    sitting.instanceMatrix.needsUpdate = birds.instanceMatrix.needsUpdate = true;
    const k = Math.max(0, Math.min(1, (st.d - 15) / 7)) * 0.45;        // the flock blocks the Sun
    C.sun.intensity = 2.5 * (1 - k); C.hemi.intensity = 1.1 * (1 - 0.6 * k);
    const sky = new THREE.Color(0xb3e1ff).lerp(new THREE.Color(0xf3c6e6), k); C.scene.fog.color.copy(sky); C.scene.background = sky;
  },
});
