// FS-V «لو المناطيد اتضاعفت كل يوم؟» — one hot-air balloon over the city today, twice as many every day.
// Facts: the first hot-air balloon passengers (Montgolfier brothers, Versailles, Sept 1783) were a sheep, a duck and
// a rooster; over Cappadocia (Turkey) up to ~150 balloons can take off at sunrise; a balloon envelope ~20 m tall.
import { makeEpisode, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { merged } from './mech.js';

let bl, bS = [];
const NB = 16384, N = d => Math.pow(2, d);
export default makeEpisode({
  title: 'لو المناطيد اتضاعفت كل يوم؟',
  hook: 'ده شكل السما بعد ١٤ يوم!',
  end: 14, hookShot: 'UPV', sound: 'wind', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { UPV: { p: [-20, 3, 30], p2: [-16, 3, 28], look: [10, 110, -40], fov: 70 },
    ONE: { p: [-60, 60, 70], p2: [-56, 62, 66], look: [-20, 75, 0], fov: 50 }, SKY2: { p: [80, 40, 140], p2: [70, 42, 128], look: [-20, 130, -40], fov: 62 }, ST2: { p: [-70, 1.7, 7.5], p2: [-60, 1.7, 7.0], look: [30, 45, -2], fov: 62 } }),
  stages: [
    [4.3, 8.0, 'ONE', 0, 0, 'النهارده: منطاد واحد فوق المدينة', 'أول ركاب منطاد سنة ١٧٨٣: خروف وبطة وديك!'],
    [8.0, 11.5, 'ONE', 0, 5, 'كل يوم العدد بيتضاعف…', ''],
    [11.5, 15.0, 'UPV', 5, 8, 'السما بقت ألوان!', 'في تركيا لحد ١٥٠ منطاد بيطيروا مع الشروق'],
    [15.0, 18.5, 'SKY2', 8, 10, 'السما بقت مهرجان!', ''],
    [18.5, 22.0, 'ST2', 10, 12, 'الشمس بقت بتطل من بينهم.', 'المنطاد طوله حوالي ٢٠ م… قد ٦ أدوار'],
    [22.0, 26.0, 'UPV', 12, 14, 'مفيش حتة سما فاضية!', ''],
    [26.0, 30.0, 'SKY2', 14, 14, '١٦ ألف منطاد!', ''],
    [30.0, 38.0, 'UPV', 14, 14, 'وكل ده بدأ بمنطاد واحد.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد المناطيد',
  stats: d => {
    const s = [d < 5 ? 'الناس بتتصور' : 'كل الناس باصة لفوق'];
    if (d >= 8) s.push('الطيارات بتلف بعيد');
    if (d >= 12) s.push('الضل في كل حتة');
    return s;
  },
  ask: 'تركب منطاد ولا تخاف؟',
  state: d => ({ people: 1 }),
  init(C) {
    const { THREE } = C, W = 0xffffff, G = 0xb8b8b8, Bk = 0x8d5a2b, R = 0x333333;
    const parts = [];
    for (let i = 0; i < 12; i++) parts.push([new THREE.SphereGeometry(8, 3, 12, i * Math.PI / 6, Math.PI / 6, 0, Math.PI * 0.78), i % 2 ? W : G, { p: [0, 14, 0], s: [1, 1.15, 1] }]);
    parts.push([new THREE.CylinderGeometry(5.0, 1.6, 6, 12, 1, true), W, { p: [0, 3.9, 0] }]);
    parts.push([new THREE.BoxGeometry(1.6, 1.2, 1.6), Bk, { p: [0, 0, 0] }]);
    for (const [x, z] of [[0.7, 0.7], [-0.7, 0.7], [0.7, -0.7], [-0.7, -0.7]]) parts.push([new THREE.CylinderGeometry(0.04, 0.04, 2.4, 4), R, { p: [x, 1.6, z] }]);
    const geo = merged(C, parts);
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.7, side: THREE.DoubleSide, emissive: 0x111111 });
    bl = new THREE.InstancedMesh(geo, mat, NB); bl.frustumCulled = false; bl.castShadow = true; C.scene.add(bl);
    const PAL = [0xff3b3b, 0xffd60a, 0x2ec4f1, 0xff4fa3, 0x9b5de5, 0x37d67a, 0xff8c00, 0x1e88e5], c = new THREE.Color(), R2 = C.rng(17);
    for (let i = 0; i < NB; i++) { bS.push([R2(), R2(), R2(), R2()]); bl.setColorAt(i, c.setHex(PAL[i % PAL.length])); }
    bS[0] = [0.5, 0.5, 0.35, 0.3];
  },
  update(C, st) {
    const { THREE } = C, n = Math.min(NB, Math.round(N(st.d))), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3(1, 1, 1);
    const spread = Math.min(1, Math.log2(Math.max(1, n)) / 14);
    for (let i = 0; i < NB; i++) {
      const r = bS[i];
      if (i >= n) { m4.makeScale(0, 0, 0); bl.setMatrixAt(i, m4); continue; }
      const rad = 25 + 600 * spread * Math.sqrt(r[1]), a = r[0] * 6.283;
      v.set(-20 + Math.cos(a) * rad + st.t * (1.5 + r[3]), 45 + r[2] * (60 + 260 * spread) + 2 * Math.sin(st.t * 0.6 + r[3] * 9), -20 + Math.sin(a) * rad * 0.8);
      if (i === 0) v.set(-20 + st.t * 0.8, 68, 0);
      q.setFromAxisAngle(new THREE.Vector3(0, 1, 0), r[3] * 6.3 + st.t * 0.05);
      m4.compose(v, q, s); bl.setMatrixAt(i, m4);
    }
    bl.instanceMatrix.needsUpdate = true;
  },
});
