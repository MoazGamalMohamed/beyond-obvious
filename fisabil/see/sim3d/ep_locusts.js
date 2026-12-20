// FS-V «لو الجراد اتضاعف كل يوم؟» — 100 locusts in the park today, twice as many every day.
// Facts (FAO Locust Watch): a desert-locust swarm can hold 40-80 million locusts per km²; a 1 km² swarm eats in one
// day about as much food as 35,000 people; swarms can fly ~150 km in a day with the wind.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { merged } from './mech.js';

let birds, sitting, bS = [];
const NB = 24000, NS = 6000;
const N = d => 100 * Math.pow(2, d);
export default makeEpisode({
  title: 'لو الجراد اتضاعف كل يوم؟',
  hook: 'ده شكل السما بعد ٢٢ يوم!',
  end: 22, hookShot: 'UPV', sound: 'wind', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { UPV: { p: [-20, 3, 30], p2: [-16, 3, 28], look: [10, 90, -40], fov: 70 }, LB: { p: [-15, 1.3, 47], p2: [-16, 1.2, 45.5], look: [-20, 0, 39], fov: 55 } }),
  stages: [
    [4.3, 8.0, 'LB', 0, 0, 'النهارده: ١٠٠ جرادة في الجنينة', 'سرب الجراد ممكن يطير حوالي ١٥٠ كم في اليوم'],
    [8.0, 11.5, 'STREET', 0, 6, 'كل يوم العدد بيتضاعف…', ''],
    [11.5, 15.0, 'ROAD', 6, 10, 'الشارع اتغطى جراد!', ''],
    [15.0, 18.5, 'UPV', 10, 14, 'وطاروا كلهم مرة واحدة!', 'كيلو متر مربع من السرب فيه لحد ٨٠ مليون جرادة'],
    [18.5, 22.0, 'AER_LOW', 14, 18, 'السما بقت ضلمة.', 'والسرب ده بياكل في يوم قد أكل ٣٥ ألف إنسان!'],
    [22.0, 26.0, 'UPV', 18, 22, 'مش شايف الشمس من الجراد!', ''],
    [26.0, 30.0, 'UPV', 22, 22, '٤٠٠ مليون جرادة!', ''],
    [30.0, 38.0, 'AER_LOW', 22, 22, 'وكل ده بدأ بـ ١٠٠ جرادة.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الجراد',
  stats: d => {
    const s = [];
    if (d >= 6) s.push('الزرع بيختفي');
    if (d >= 15) s.push('الشمس بتختفي');
    if (d >= 18) s.push('مفيش ورقة خضرا');
    return s;
  },
  ask: 'تفتكر نقدر نوقف سرب جراد إزاي؟',
  state: d => ({ people: d < 9 ? 1 : 0.3 }),
  init(C) {
    const { THREE } = C, W = 0xffffff, K = 0x222222;
    const Bd = 0xffffff, Wg = 0xf2e6c4, K2 = 0x111111;
    const geo = merged(C, [
      [new THREE.CylinderGeometry(0.012, 0.009, 0.12, 6), Bd, { r: [0, 0, Math.PI / 2] }],
      [new THREE.SphereGeometry(0.016, 8, 6), Bd, { p: [0.065, 0.006, 0] }],
      [new THREE.SphereGeometry(0.005, 5, 4), K2, { p: [0.075, 0.014, 0.011] }], [new THREE.SphereGeometry(0.005, 5, 4), K2, { p: [0.075, 0.014, -0.011] }],
      [new THREE.BoxGeometry(0.11, 0.003, 0.05), Wg, { p: [-0.01, 0.016, 0.028], r: [0.25, 0.15, 0] }], [new THREE.BoxGeometry(0.11, 0.003, 0.05), Wg, { p: [-0.01, 0.016, -0.028], r: [-0.25, -0.15, 0] }],
      [new THREE.BoxGeometry(0.09, 0.006, 0.006), Bd, { p: [-0.01, 0.0, 0.02], r: [0, 0, -0.5] }], [new THREE.BoxGeometry(0.09, 0.006, 0.006), Bd, { p: [-0.01, 0.0, -0.02], r: [0, 0, -0.5] }],
    ]);
    const mat = new THREE.MeshLambertMaterial({ vertexColors: true, emissive: 0x221500 });
    birds = new THREE.InstancedMesh(geo, mat, NB); birds.frustumCulled = false; C.scene.add(birds);
    sitting = new THREE.InstancedMesh(geo, mat, NS); sitting.frustumCulled = false; C.scene.add(sitting);
    const R = C.rng(12); for (let i = 0; i < NB; i++) bS.push([R(), R(), R(), R()]);
    const PAL = [0xd8a73a, 0xc89234, 0xe7c04a, 0x9a7a36, 0xd8a73a, 0xb98a2e], c = new THREE.Color();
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
      e.set(0, r[2] * 6.3 + st.t * 0.3 * (r[3] - 0.5), 0); q.setFromEuler(e);
      m4.compose(v.set(-20 + (r[0] - 0.5) * 160 * Math.min(1, 0.12 + i / 1500), 0.03, i % 2 ? 40 + (r[1] - 0.5) * 50 : (r[1] - 0.5) * 22), q, s.set(2.5, 2.5, 2.5)); sitting.setMatrixAt(i, m4);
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
      m4.compose(v, q, s.set(4, 4, 4)); birds.setMatrixAt(i, m4);
    }
    sitting.instanceMatrix.needsUpdate = birds.instanceMatrix.needsUpdate = true;
    const k = Math.max(0, Math.min(1, (st.d - 14) / 6)) * 0.7;        // the flock blocks the Sun
    C.sun.intensity = 2.5 * (1 - k); C.hemi.intensity = 1.1 * (1 - 0.6 * k);
    const sky = new THREE.Color(0xb3e1ff).lerp(new THREE.Color(0x8a7a5a), k); C.scene.fog.color.copy(sky); C.scene.background = sky;
  },
});
