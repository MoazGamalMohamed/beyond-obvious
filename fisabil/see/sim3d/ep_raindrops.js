// FS-V «لو نقطة المطر كبرت الضعف كل يوم؟» — raindrops double in diameter every day, from 2 mm.
// Facts (USGS Water Science School, "The shape of a raindrop"): raindrops are not tear-shaped; small ones are round and
// bigger ones flatten underneath like a hamburger bun; drops bigger than ~4.5 mm break apart as they fall.
// Model: diameter D = 2 mm x 2^d; mass = water density x pi/6 x D^3 (a 1 m drop ~ 0.5 t).
// Comparisons: marble ~1.6 cm, ping-pong ball 4 cm, football ~22 cm, adult person ~70 kg.
import { makeEpisode, AR, ARN } from './story.js';
import { SHOTS } from './shots.js';
import { rain } from './mech.js';

let drops, streaks;
const D = d => 0.002 * Math.pow(2, d);
const MASS = d => 1000 * Math.PI / 6 * Math.pow(D(d), 3);       // kg
const fmtD = x => x < 0.01 ? AR(Math.round(x * 10000) / 10) + ' مم' : x < 1 ? AR(Math.round(x * 1000) / 10) + ' سم' : AR(Math.round(x * 10) / 10) + ' م';
const fmtM = m => m < 0.001 ? 'أقل من ١ جم' : m < 1 ? AR(Math.round(m * 1000)) + ' جم' : m < 1000 ? ARN(m) + ' كجم' : AR(Math.round(m / 100) / 10) + ' طن';
export default makeEpisode({
  title: 'لو نقطة المطر كبرت الضعف كل يوم؟',
  hook: 'ده شكل المطر بعد ٩ أيام!',
  end: 9, hookShot: 'STREET', sound: 'rain', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { RAINC: { p: [-30, 2.0, 9], p2: [-26, 2.1, 8.6], look: [0, 3, 2], fov: 55 } }),
  stages: [
    [4.3, 8.0, 'RAINC', 0, 0, 'النهارده: مطر عادي', 'نقطة المطر الكبيرة شكلها زي عيش البرجر'],
    [8.0, 11.5, 'STREET', 0, 3.2, 'النقطة بتكبر الضعف كل يوم…', 'في الحقيقة النقطة بتتفرتك لو عدت ٤.٥ مم'],
    [11.5, 15.0, 'RAINC', 3.2, 5, 'أكبر من البلية!', 'البلية حوالي ١.٦ سم'],
    [15.0, 18.5, 'ROAD', 5, 7, 'أكبر من كورة البينج بونج!', 'كورة البينج بونج ٤ سم'],
    [18.5, 22.0, 'RAINC', 7, 8, 'أكبر من كورة القدم!', 'كورة القدم حوالي ٢٢ سم'],
    [22.0, 26.0, 'STREET', 8, 9, 'نقطة واحدة وزنها قد بني آدم!', 'الإنسان البالغ حوالي ٧٠ كجم'],
    [26.0, 30.0, 'WIDE', 9, 9, 'نقطة مية قطرها متر!', 'وزنها أكتر من نص طن'],
    [30.0, 38.0, 'RAINC', 9, 9, 'محتاجين شمسية من حديد!', ''],
  ],
  num: d => fmtD(D(d)),
  lbl: 'قطر نقطة المطر',
  stats: d => ['وزن النقطة: ' + fmtM(MASS(d)), d < 4 ? 'الناس ماشية بالشمسية' : 'الناس جريت جوه'],
  ask: 'تحب المطر ولا لأ؟',
  state: d => ({ people: d < 4 ? 1 : 0, walkSpeed: 1.4 }),
  init(C) {
    const { THREE } = C;
    // unit-diameter drop, flattened underneath like a bun
    const g = new THREE.SphereGeometry(0.5, 20, 14), p = g.attributes.position;
    for (let i = 0; i < p.count; i++) { const y = p.getY(i); p.setY(i, y < 0 ? y * 0.55 : y * 0.85); }
    g.computeVertexNormals();
    drops = rain(C, { N: 1400, box: 22, height: 12, speed: 9, size: 1, noSpin: true, seed: 3, geo: g,
      mat: new THREE.MeshStandardMaterial({ color: 0x8fd0ff, roughness: 0.05, metalness: 0.2, transparent: true, opacity: 0.8, emissive: 0x2f78c4, emissiveIntensity: 0.45 }) });
    streaks = rain(C, { N: 2200, box: 26, height: 14, speed: 10, size: 1, noSpin: true, seed: 8,
      geo: new THREE.CylinderGeometry(0.006, 0.006, 0.5, 4), mat: new THREE.MeshBasicMaterial({ color: 0xdff1ff, transparent: true, opacity: 0.55 }) });
  },
  update(C, st) {
    const { THREE } = C, d = st.d, s = Math.max(0.03, D(d));               // never smaller than 3 cm on screen (else invisible)
    const rate = Math.max(0.1, 1 - d * 0.1);                               // fewer, bigger drops
    drops.set(d < 2.5 ? 0 : rate, st.t * (1 + d * 0.2), 0, s);
    streaks.set(Math.max(0, 1 - d / 3), st.t, 0, 1);
    C.sun.intensity = 1.2; C.hemi.intensity = 0.9;
    const sky = new THREE.Color(0x8a97a8); C.scene.fog.color.copy(sky); C.scene.background = sky; C.scene.fog.near = 80; C.scene.fog.far = 700;
  },
});
