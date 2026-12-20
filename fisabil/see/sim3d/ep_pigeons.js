// FS-V «لو الحمام اتضاعف كل يوم؟» — 50 pigeons in the square today, twice as many every day.
// Facts: passenger pigeons once flew in flocks of billions; in 1866 one flock over Ontario was reported to take
// about 14 hours to pass (Smithsonian); the last one, Martha, died in 1914. A pigeon weighs ~300 g.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { merged } from './mech.js';

let birds, sitting, bS = [];
const NB = 24000, NS = 6000;
const N = d => 50 * Math.pow(2, d);
export default makeEpisode({
  title: 'لو الحمام اتضاعف كل يوم؟',
  hook: 'ده شكل السما بعد ٢٥ يوم!',
  end: 25, hookShot: 'UPV', sound: 'birds', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { UPV: { p: [-20, 3, 30], p2: [-16, 3, 28], look: [10, 90, -40], fov: 70 } }),
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: ٥٠ حمامة في الشارع', 'الحمامة وزنها حوالي ٣٠٠ جرام'],
    [8.0, 11.5, 'STREET', 0, 6, 'كل يوم العدد بيتضاعف…', ''],
    [11.5, 15.0, 'ROAD', 6, 11, 'الشارع اتملى حمام!', ''],
    [15.0, 18.5, 'UPV', 11, 15, 'وطاروا كلهم مرة واحدة!', ''],
    [18.5, 22.0, 'AER_LOW', 15, 20, 'السما اتقفلت.', 'سنة ١٨٦٦: سرب حمام فضل يعدي ١٤ ساعة!'],
    [22.0, 26.0, 'UPV', 20, 25, 'الضهر بقى ضلمة!', ''],
    [26.0, 30.0, 'UPV', 25, 25, 'أكتر من مليار ونص حمامة!', 'حمام أمريكا المهاجر انقرض سنة ١٩١٤'],
    [30.0, 38.0, 'AER_LOW', 25, 25, 'وكل ده بدأ بـ ٥٠ حمامة.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الحمام',
  stats: d => {
    const s = [];
    if (d >= 6) s.push('مفيش مكان تمشي فيه');
    if (d >= 15) s.push('الشمس بتختفي');
    if (d >= 20) s.push('الأكل بيخلص');
    return s;
  },
  ask: 'كنت هتعمل إيه بكل الحمام ده؟',
  state: d => ({ people: d < 9 ? 1 : 0.3 }),
  init(C) {
    const { THREE } = C, G = 0x8e96a3, W = 0xd7dce3, K = 0x4b5563, O = 0xff9f43;
    const geo = merged(C, [
      [new THREE.SphereGeometry(0.1, 8, 6), G, { s: [1.6, 0.8, 0.9] }],
      [new THREE.SphereGeometry(0.06, 8, 6), K, { p: [0.15, 0.06, 0] }],
      [new THREE.ConeGeometry(0.015, 0.05, 4), O, { p: [0.21, 0.06, 0], r: [0, 0, -Math.PI / 2] }],
      [new THREE.BoxGeometry(0.16, 0.01, 0.34), W, { p: [0, 0.04, 0.2], r: [0.35, 0, 0] }],
      [new THREE.BoxGeometry(0.16, 0.01, 0.34), W, { p: [0, 0.04, -0.2], r: [-0.35, 0, 0] }],
      [new THREE.BoxGeometry(0.12, 0.01, 0.1), K, { p: [-0.18, 0, 0] }],
    ]);
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.8, flatShading: true });
    birds = new THREE.InstancedMesh(geo, mat, NB); birds.frustumCulled = false; C.scene.add(birds);
    sitting = new THREE.InstancedMesh(geo, mat, NS); sitting.frustumCulled = false; C.scene.add(sitting);
    const R = C.rng(12); for (let i = 0; i < NB; i++) bS.push([R(), R(), R(), R()]);
  },
  update(C, st) {
    const { THREE } = C, n = N(st.d), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3(), e = new THREE.Euler();
    const fly = st.d >= 11 ? Math.min(1, (st.d - 11) / 0.6) : 0;
    const nSit = fly > 0 ? 0 : Math.min(NS, Math.round(n)), nFly = fly > 0 ? Math.min(NB, Math.round(n)) : 0;
    for (let i = 0; i < NS; i++) {
      const r = bS[i];
      if (i >= nSit) { m4.makeScale(0, 0, 0); sitting.setMatrixAt(i, m4); continue; }
      const peck = Math.max(0, Math.sin(st.t * 4 + r[3] * 9)) * 0.4;
      e.set(0, r[2] * 6.3, -peck); q.setFromEuler(e);
      m4.compose(v.set(-70 + (r[0] - 0.5) * 120 * Math.min(1, 0.15 + i / 1500), 0.09, (r[1] - 0.5) * 20), q, s.setScalar(1.5)); sitting.setMatrixAt(i, m4);
    }
    // flying: a thick swirling flock above the city; denser and lower as numbers grow
    const top = 25 + 160 * Math.min(1, (st.d - 11) / 10);
    for (let i = 0; i < NB; i++) {
      const r = bS[i];
      if (i >= nFly) { m4.makeScale(0, 0, 0); birds.setMatrixAt(i, m4); continue; }
      const a = r[0] * 6.283 + st.t * (0.25 + 0.1 * r[3]), rad = 15 + r[1] * 230;
      const y = 8 + r[2] * top + 3 * Math.sin(st.t * 2 + r[3] * 9);
      v.set(-20 + Math.cos(a) * rad, y, -30 + Math.sin(a) * rad * 0.7);
      e.set(0.4 * Math.sin(st.t * 14 + r[3] * 20), -a - Math.PI / 2, 0); q.setFromEuler(e);
      const flap = 0.6 + 0.4 * Math.abs(Math.sin(st.t * 14 + r[3] * 20));
      m4.compose(v, q, s.set(3, 3 * flap, 3)); birds.setMatrixAt(i, m4);
    }
    sitting.instanceMatrix.needsUpdate = birds.instanceMatrix.needsUpdate = true;
    const k = Math.max(0, Math.min(1, (st.d - 15) / 8)) * 0.7;        // the flock blocks the Sun
    C.sun.intensity = 2.5 * (1 - k); C.hemi.intensity = 1.1 * (1 - 0.6 * k);
    const sky = new THREE.Color(0xb3e1ff).lerp(new THREE.Color(0x5b6170), k); C.scene.fog.color.copy(sky); C.scene.background = sky;
  },
});
