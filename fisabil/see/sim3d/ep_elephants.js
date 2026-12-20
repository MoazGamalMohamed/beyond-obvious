// FS-V «لو الأفيال اتضاعفت كل يوم؟» — 2 elephants in the park today, twice as many every day.
// Facts: an African elephant weighs up to ~6 t (largest land animal); elephants cannot jump; the trunk has tens of
// thousands of muscle bundles (often quoted ~40,000); about 415,000 elephants live in Africa (IUCN 2016 estimate).
import { makeEpisode, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged } from './mech.js';

let hd;
const NMAX = 6000, N = d => 2 * Math.pow(2, d);
function elephantGeo(C) {                              // ~3.2 m at the shoulder at scale 1, facing +x
  const { THREE } = C, G = 0x9aa0a8, D = 0x7d838c, P = 0xe8a3a3, W = 0xfffbe8, K = 0x1a1a1a;
  const parts = [
    [new THREE.SphereGeometry(1.3, 14, 10), G, { p: [0, 2.3, 0], s: [1.45, 1.0, 0.95] }],
    [new THREE.SphereGeometry(0.85, 12, 9), G, { p: [1.85, 2.85, 0] }],
    [new THREE.CylinderGeometry(0.28, 0.16, 1.8, 8), G, { p: [2.55, 1.85, 0], r: [0, 0, 0.18] }],
    [new THREE.CylinderGeometry(0.16, 0.12, 0.5, 8), D, { p: [2.65, 0.85, 0], r: [0, 0, -0.5] }],
    [new THREE.CylinderGeometry(0.06, 0.02, 0.8, 6), W, { p: [2.45, 2.05, 0.4], r: [0.25, 0, -1.0] }], [new THREE.CylinderGeometry(0.06, 0.02, 0.8, 6), W, { p: [2.45, 2.05, -0.4], r: [-0.25, 0, -1.0] }],
    [new THREE.SphereGeometry(0.75, 10, 8), D, { p: [1.6, 3.0, 0.78], s: [0.6, 1.1, 0.12] }], [new THREE.SphereGeometry(0.75, 10, 8), D, { p: [1.6, 3.0, -0.78], s: [0.6, 1.1, 0.12] }],
    [new THREE.SphereGeometry(0.55, 10, 8), P, { p: [1.62, 3.0, 0.82], s: [0.5, 0.9, 0.08] }], [new THREE.SphereGeometry(0.55, 10, 8), P, { p: [1.62, 3.0, -0.82], s: [0.5, 0.9, 0.08] }],
    [new THREE.SphereGeometry(0.11, 7, 6), W, { p: [2.4, 3.15, 0.38] }], [new THREE.SphereGeometry(0.11, 7, 6), W, { p: [2.4, 3.15, -0.38] }],
    [new THREE.SphereGeometry(0.06, 6, 5), K, { p: [2.49, 3.16, 0.42] }], [new THREE.SphereGeometry(0.06, 6, 5), K, { p: [2.49, 3.16, -0.42] }],
    [new THREE.CylinderGeometry(0.05, 0.03, 0.9, 5), D, { p: [-1.95, 2.2, 0], r: [0, 0, -0.5] }],
  ];
  for (const [x, z] of [[1.0, 0.55], [1.0, -0.55], [-1.0, 0.55], [-1.0, -0.55]]) {
    parts.push([new THREE.CylinderGeometry(0.42, 0.45, 1.6, 10), G, { p: [x, 0.8, z] }]);
    parts.push([new THREE.CylinderGeometry(0.47, 0.47, 0.12, 10), W, { p: [x, 0.06, z] }]);
  }
  return merged(C, parts);
}
export default makeEpisode({
  title: 'لو الأفيال اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ١٨ يوم!',
  end: 18, hookShot: 'AER_LOW', sound: 'birds', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { GIR: { p: [-25, 2.0, 50], p2: [-24.5, 2.0, 49], look: [-20, 1.8, 40], fov: 58 }, GIR2: { p: [-30, 3.2, 66], p2: [-27, 3.4, 61], look: [-20, 2.0, 40], fov: 55 },
    WIN: { p: [-42, 15, 32], p2: [-38, 14, 29], look: [-18, 3, 4], fov: 55 } }),
  stages: [
    [4.3, 8.0, 'GIR', 0, 0, 'النهارده: فيلين في الجنينة', 'الفيل الأفريقي وزنه لحد ٦ طن… قد ٥ عربيات'],
    [8.0, 11.5, 'GIR2', 0, 5, 'كل يوم العدد بيتضاعف…', 'الفيل مايقدرش ينط خالص!'],
    [11.5, 15.0, 'PARK', 5, 9, 'الجنينة بقت غابة أفيال!', 'خرطوم الفيل فيه حوالي ٤٠ ألف عضلة'],
    [15.0, 18.5, 'WIN', 9, 11, 'الأفيال نزلت الشارع.', ''],
    [18.5, 22.0, 'AER_LOW', 11, 15, 'الأرض بتترج مع كل خطوة.', ''],
    [22.0, 26.0, 'AER_MID', 15, 18, 'الأفيال مغطية كل حتة.', ''],
    [26.0, 30.0, 'AER_LOW', 18, 18, 'بقوا أكتر من كل أفيال أفريقيا!', 'في أفريقيا كلها حوالي ٤١٥ ألف فيل'],
    [30.0, 38.0, 'AER_LOW', 18, 18, 'وكل ده بدأ بفيلين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الأفيال',
  stats: d => {
    const s = [d < 5 ? 'ورق الشجر بيتاكل' : 'الشجر بيخلص'];
    if (d >= 9) s.push('الكباري بتتهز');
    if (d >= 11) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'لو عندك فيل… هتسميه إيه؟',
  askSub: 'اكتب الاسم في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: d < 10 ? 1 : 0 }),
  init(C) { hd = herd(C, { geo: elephantGeo(C), N: NMAX, gap: 4.2, cols: [0xffffff], hop: 0.0, scale: 1, mix: 0.25 }); },
  update(C, st) { hd.set(Math.min(NMAX, Math.round(N(st.d))), st.t, 0); },
});
