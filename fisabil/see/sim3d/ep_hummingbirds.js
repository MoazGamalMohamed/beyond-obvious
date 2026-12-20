// FS-V «لو الطيور الطنانة اتضاعفت كل يوم؟» — 10 hummingbirds in the park today, twice as many every day.
// Facts (Smithsonian's National Zoo & Conservation Biology Institute; Audubon): hummingbird wings beat ~50-80 times a
// second; they are the only birds that can fly backwards in sustained flight; the heart of some species beats over
// 1,200 times a minute; a hummingbird eats roughly half its body weight in sugar a day (~2 g for a ~4 g bird);
// the smallest bird is the bee hummingbird of Cuba (~5 cm, ~2 g).
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { merged } from './mech.js';

const NB = 26000, N = d => 10 * Math.pow(2, d);
let birds, bS = [], hero;
const PAL = [0x1fbf6a, 0xe0115f, 0x7b3fe4, 0x19c3c9, 0xff7a1a, 0x2ad46f, 0xf2c200];
function birdGeo(C) {                                  // ~10 cm hummingbird facing +x, wings as a pale blur
  const { THREE } = C, W = 0xffffff, K = 0x1a1a1a, G = 0xdfe6ee;
  return merged(C, [
    [new THREE.SphereGeometry(0.025, 8, 6), W, { p: [0, 0, 0], s: [1.7, 1, 1] }],
    [new THREE.SphereGeometry(0.017, 8, 6), W, { p: [0.04, 0.012, 0] }],
    [new THREE.ConeGeometry(0.004, 0.045, 5), K, { p: [0.075, 0.008, 0], r: [0, 0, -Math.PI / 2 - 0.15] }],
    [new THREE.ConeGeometry(0.012, 0.04, 4), W, { p: [-0.055, -0.005, 0], r: [0, 0, Math.PI / 2 + 0.3], s: [1, 1, 0.4] }],
    [new THREE.SphereGeometry(0.035, 8, 4), G, { p: [0, 0.02, 0.04], s: [0.9, 0.15, 1.1], r: [0.5, 0, 0] }],
    [new THREE.SphereGeometry(0.035, 8, 4), G, { p: [0, 0.02, -0.04], s: [0.9, 0.15, 1.1], r: [-0.5, 0, 0] }],
    [new THREE.SphereGeometry(0.0045, 5, 4), K, { p: [0.05, 0.02, 0.013] }], [new THREE.SphereGeometry(0.0045, 5, 4), K, { p: [0.05, 0.02, -0.013] }],
  ]);
}
export default makeEpisode({
  title: 'لو الطيور الطنانة اتضاعفت كل يوم؟',
  hook: 'ده شكل السما بعد ٢٠ يوم!',
  end: 20, hookShot: 'HB_UP', sound: 'birds', reveal: 22.0,
  shots: Object.assign({}, SHOTS, {
    HB: { p: [-20.5, 1.1, 40.9], p2: [-20.45, 1.1, 40.84], look: [-20.07, 1.12, 40.38], fov: 45, wob: 0.015 },
    HB_PARK: { p: [-38, 4, 62], p2: [-33, 4, 58], look: [-18, 3, 38], fov: 55 },
    HB_UP: { p: [-20, 3, 34], p2: [-17, 3.2, 31], look: [0, 60, -30], fov: 70 },
    LAWN: { p: [12, 7, 76], p2: [6, 6.5, 72], look: [-14, 3, 34], fov: 55 },
  }),
  stages: [
    [4.3, 8.0, 'HB', 0, 0, 'النهارده: ١٠ طيور طنانة في الجنينة', 'جناحه بيرفرف حوالي ٥٠ مرة في الثانية!'],
    [8.0, 11.5, 'HB_PARK', 0, 6, 'كل يوم العدد بيتضاعف…', 'الطائر الوحيد اللي يقدر يطير لورا'],
    [11.5, 15.0, 'LAWN', 6, 10, 'الجنينة كلها ألوان بتطير!', ''],
    [15.0, 18.5, 'STREET', 10, 14, 'بيدوروا على رحيق في الشارع!', ''],
    [18.5, 22.0, 'HB_UP', 14, 18, 'سحابة ألوان فوق المدينة!', ''],
    [22.0, 26.0, 'AER_LOW', 18, 20, 'السما بقت قوس قزح!', ''],
    [26.0, 30.0, 'HB_UP', 20, 20, '١٠ مليون طائر طنان!', 'قلبه ممكن يدق أكتر من ١٢٠٠ مرة في الدقيقة'],
    [30.0, 38.0, 'AER_LOW', 20, 20, 'وكل ده بدأ بـ ١٠.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الطيور الطنانة',
  stats: d => {
    const kg = N(d) * 0.002;
    return ['سكر في اليوم: ' + (kg < 1 ? AR(Math.round(kg * 1000)) + ' جم' : kg < 1000 ? AR(Math.round(kg)) + ' كيلو' : bigWords(Math.round(kg / 1000)) + ' طن')];
  },
  ask: 'شفت طائر طنان قبل كده؟',
  state: d => ({ people: d < 14 ? 1 : 0.5 }),
  init(C) {
    const { THREE } = C, geo = birdGeo(C);
    const mat = new THREE.MeshLambertMaterial({ vertexColors: true });
    birds = new THREE.InstancedMesh(geo, mat, NB); birds.frustumCulled = false; C.scene.add(birds);
    const R = C.rng(71), c = new THREE.Color();
    for (let i = 0; i < NB; i++) { bS.push([R(), R(), R(), R(), R()]); birds.setColorAt(i, c.setHex(PAL[i % PAL.length])); }
    // the hero: one ruby-throated bird hovering at a pink flower in front of the camera
    hero = new THREE.Group();
    const hb = new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ vertexColors: true, color: 0x1fbf6a })); hero.add(hb);
    const throat = new THREE.Mesh(new THREE.SphereGeometry(0.012, 8, 6), new THREE.MeshLambertMaterial({ color: 0xe0115f })); throat.position.set(0.045, -0.004, 0); hero.add(throat);
    C.scene.add(hero);
    const fl = new THREE.Group(); fl.position.set(-20.12, 1.0, 40.32);
    for (let k = 0; k < 6; k++) { const pe = new THREE.Mesh(new THREE.SphereGeometry(0.03, 8, 6), new THREE.MeshLambertMaterial({ color: 0xff5fa2 }));
      const a = k / 6 * 6.283; pe.position.set(Math.cos(a) * 0.03, 0, Math.sin(a) * 0.03); pe.scale.set(1, 0.35, 1); fl.add(pe); }
    const cen = new THREE.Mesh(new THREE.SphereGeometry(0.014, 8, 6), new THREE.MeshLambertMaterial({ color: 0xffd23f })); cen.position.y = 0.01; fl.add(cen);
    const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.004, 0.005, 1.0, 5), new THREE.MeshLambertMaterial({ color: 0x3f8f3a })); stem.position.y = -0.5; fl.add(stem);
    fl.rotation.z = 0.25; C.scene.add(fl);
  },
  update(C, st) {
    const { THREE } = C, n = N(st.d), t = st.t, d = st.d;
    hero.position.set(-20.03 + 0.01 * Math.sin(t * 3), 1.03 + 0.006 * Math.sin(t * 7), 40.43 + 0.008 * Math.cos(t * 2));
    hero.rotation.set(0.05 * Math.sin(t * 40), Math.PI * 0.75, -0.35);
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3(), e = new THREE.Euler();
    const show = Math.min(NB, Math.round(n));
    // spread: hovering low around the park first, then the street, then a swirling flock high over the city
    const up = Math.max(0, Math.min(1, (d - 13) / 6)), spread = Math.min(1, Math.log2(Math.max(1, n / 10)) / 13);
    for (let i = 0; i < NB; i++) {
      const r = bS[i];
      if (i >= show) { m4.makeScale(0, 0, 0); birds.setMatrixAt(i, m4); continue; }
      const a = r[0] * 6.283 + t * (0.15 + 0.2 * r[3]) * (r[4] < 0.5 ? 1 : -1), rad = 3 + 230 * spread * r[1];
      const lowY = 1.2 + r[2] * (2 + 10 * spread), highY = 10 + r[2] * 150;
      const x = -20 + Math.cos(a) * rad, z = (spread < 0.55 ? 40 : 40 - 70 * (spread - 0.55)) + Math.sin(a) * rad * (0.25 + 0.6 * spread);
      const y = lowY + (highY - lowY) * up + 0.4 * Math.sin(t * 2 + r[3] * 20);
      e.set(0.1 * Math.sin(t * 50 + i), -a - Math.PI / 2 * (r[4] < 0.5 ? 1 : -1), 0); q.setFromEuler(e);
      const sc = 4 + 6 * up;
      m4.compose(v.set(x, y, z), q, s.set(sc, sc, sc)); birds.setMatrixAt(i, m4);
    }
    birds.instanceMatrix.needsUpdate = true;
  },
});
