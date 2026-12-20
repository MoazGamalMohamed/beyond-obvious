// FS-V «لو الدعسوقة اتضاعفت كل يوم؟» — 100 ladybugs in the park today, twice as many every day.
// Facts: in June 2019 a ladybug swarm over Southern California showed up on National Weather Service radar (a blob
// ~130 km across; the bugs were spread through it); one ladybug can eat ~50 aphids a day, ~5,000 in its life;
// ladybugs' bright red warns birds that they taste bad.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { merged } from './mech.js';

let birds, sitting, bS = [];
const NB = 24000, NS = 6000;
const N = d => 100 * Math.pow(2, d);
export default makeEpisode({
  title: 'لو الدعسوقة اتضاعفت كل يوم؟',
  hook: 'ده شكل السما بعد ٢٢ يوم!',
  end: 22, hookShot: 'UPV', sound: 'birds', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { UPV: { p: [-20, 3, 30], p2: [-16, 3, 28], look: [10, 90, -40], fov: 70 }, LB: { p: [-15, 1.3, 47], p2: [-16, 1.2, 45.5], look: [-20, 0, 39], fov: 55 } }),
  stages: [
    [4.3, 8.0, 'LB', 0, 0, 'النهارده: ١٠٠ دعسوقة في الجنينة', 'الدعسوقة الواحدة بتاكل حوالي ٥٠ حشرة في اليوم'],
    [8.0, 11.5, 'STREET', 0, 6, 'كل يوم العدد بيتضاعف…', 'لونها الأحمر بيقول للطيور: طعمي وحش!'],
    [11.5, 15.0, 'ROAD', 6, 10, 'الشارع بقى أحمر بنقط سودا!', ''],
    [15.0, 18.5, 'UPV', 10, 14, 'وطاروا كلهم مرة واحدة!', ''],
    [18.5, 22.0, 'AER_LOW', 14, 18, 'سحابة حمرا فوق المدينة!', 'سنة ٢٠١٩ سرب دعسوقة ظهر على رادار الأرصاد في أمريكا'],
    [22.0, 26.0, 'UPV', 18, 22, 'مش شايف الشمس من الدعسوقة!', ''],
    [26.0, 30.0, 'UPV', 22, 22, '٤٠٠ مليون دعسوقة!', ''],
    [30.0, 38.0, 'AER_LOW', 22, 22, 'وكل ده بدأ بـ ١٠٠ دعسوقة.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الدعسوقة',
  stats: d => {
    const s = [];
    if (d >= 6) s.push('مفيش حشرة ضارة باقية');
    if (d >= 15) s.push('الشمس بتختفي');
    if (d >= 18) s.push('الناس بتتصور');
    return s;
  },
  ask: 'شفت دعسوقة قبل كده؟ عدّيت نقطها؟',
  state: d => ({ people: d < 9 ? 1 : 0.3 }),
  init(C) {
    const { THREE } = C, W = 0xffffff, K = 0x222222;
    const R0 = 0xffffff, K2 = 0x111111;
    const geo = merged(C, [
      [new THREE.SphereGeometry(0.06, 10, 7, 0, 6.3, 0, 1.57), R0, { s: [1.2, 0.75, 1] }],
      [new THREE.SphereGeometry(0.03, 8, 6), K2, { p: [0.07, 0.01, 0], s: [0.8, 0.7, 1] }],
      [new THREE.BoxGeometry(0.14, 0.047, 0.006), K2, { p: [0, 0.0, 0] , r: [0, 0, 0] }],
      ...[[0.025, 0.03], [0.025, -0.03], [-0.03, 0.035], [-0.03, -0.035], [0.0, 0.0]].map(([x, z]) => [new THREE.CylinderGeometry(0.012, 0.012, 0.01, 8), K2, { p: [x, 0.042, z] }]),
    ]);
    const mat = new THREE.MeshLambertMaterial({ vertexColors: true, emissive: 0x330000 });
    birds = new THREE.InstancedMesh(geo, mat, NB); birds.frustumCulled = false; C.scene.add(birds);
    sitting = new THREE.InstancedMesh(geo, mat, NS); sitting.frustumCulled = false; C.scene.add(sitting);
    const R = C.rng(12); for (let i = 0; i < NB; i++) bS.push([R(), R(), R(), R()]);
    const PAL = [0xe8141e, 0xff2a1a, 0xd90f1c, 0xff5a1f, 0xe8141e, 0xffc400], c = new THREE.Color();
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
    const k = Math.max(0, Math.min(1, (st.d - 15) / 7)) * 0.45;        // the flock blocks the Sun
    C.sun.intensity = 2.5 * (1 - k); C.hemi.intensity = 1.1 * (1 - 0.6 * k);
    const sky = new THREE.Color(0xb3e1ff).lerp(new THREE.Color(0xf2a08f), k); C.scene.fog.color.copy(sky); C.scene.background = sky;
  },
});
