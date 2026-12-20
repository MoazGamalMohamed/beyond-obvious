// FS-V «لو الزرافات اتضاعفت كل يوم؟» — 2 giraffes in the park today, twice as many every day.
// Facts: a giraffe stands up to ~5.5 m (the tallest animal); its neck has 7 vertebrae, like ours; its heart weighs
// about 11 kg; about 117,000 giraffes live in the wild in all of Africa (Giraffe Conservation Foundation, 2021).
import { makeEpisode, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged } from './mech.js';

let hd;
const NMAX = 9000, N = d => 2 * Math.pow(2, d);
function giraffeGeo(C) {                               // ~5.2 m tall at scale 1, facing +x
  const { THREE } = C, Y = 0xf2b544, B = 0x8a4b1c, K = 0x1a1a1a, W = 0xffffff, L = 0xe7a63a;
  const parts = [
    [new THREE.BoxGeometry(1.9, 0.95, 0.8), Y, { p: [0, 2.35, 0] }],
    [new THREE.BoxGeometry(0.32, 2.4, 0.3), Y, { p: [1.15, 3.85, 0], r: [0, 0, -0.42] }],
    [new THREE.BoxGeometry(0.62, 0.34, 0.32), Y, { p: [1.85, 5.05, 0] }],
    [new THREE.BoxGeometry(0.25, 0.22, 0.26), L, { p: [2.2, 4.97, 0] }],
    [new THREE.CylinderGeometry(0.04, 0.05, 0.32, 5), Y, { p: [1.68, 5.35, 0.1] }], [new THREE.CylinderGeometry(0.04, 0.05, 0.32, 5), Y, { p: [1.68, 5.35, -0.1] }],
    [new THREE.SphereGeometry(0.07, 6, 5), B, { p: [1.68, 5.52, 0.1] }], [new THREE.SphereGeometry(0.07, 6, 5), B, { p: [1.68, 5.52, -0.1] }],
    [new THREE.BoxGeometry(0.22, 0.08, 0.06), Y, { p: [1.6, 5.15, 0.2], r: [0, 0, 0.3] }], [new THREE.BoxGeometry(0.22, 0.08, 0.06), Y, { p: [1.6, 5.15, -0.2], r: [0, 0, 0.3] }],
    [new THREE.SphereGeometry(0.06, 6, 5), W, { p: [1.95, 5.12, 0.16] }], [new THREE.SphereGeometry(0.06, 6, 5), W, { p: [1.95, 5.12, -0.16] }],
    [new THREE.SphereGeometry(0.03, 5, 4), K, { p: [1.99, 5.13, 0.2] }], [new THREE.SphereGeometry(0.03, 5, 4), K, { p: [1.99, 5.13, -0.2] }],
    [new THREE.BoxGeometry(0.08, 1.2, 0.08), B, { p: [0.75, 3.95, 0], r: [0, 0, -0.42] }],
    [new THREE.BoxGeometry(0.06, 0.7, 0.06), Y, { p: [-1.0, 2.2, 0], r: [0, 0, 0.35] }], [new THREE.SphereGeometry(0.08, 5, 4), K, { p: [-1.12, 1.88, 0] }],
  ];
  for (const [x, z] of [[0.75, 0.28], [0.75, -0.28], [-0.75, 0.28], [-0.75, -0.28]]) {
    parts.push([new THREE.BoxGeometry(0.2, 1.9, 0.2), Y, { p: [x, 0.95, z] }]);
    parts.push([new THREE.BoxGeometry(0.22, 0.15, 0.22), K, { p: [x, 0.07, z] }]);
  }
  const R = C.rng(8);                                  // brown patches on body and neck
  for (let i = 0; i < 18; i++) parts.push([new THREE.BoxGeometry(0.36, 0.3, 0.02), B, { p: [-0.75 + R() * 1.5, 2.05 + R() * 0.6, 0.41] }]);
  for (let i = 0; i < 18; i++) parts.push([new THREE.BoxGeometry(0.36, 0.3, 0.02), B, { p: [-0.75 + R() * 1.5, 2.05 + R() * 0.6, -0.41] }]);
  for (let i = 0; i < 6; i++) { const u = 0.15 + i * 0.15; parts.push([new THREE.BoxGeometry(0.2, 0.22, 0.34), B, { p: [0.55 + u * 1.25, 2.95 + u * 2.3, 0], r: [0, 0, -0.42] }]); }
  return merged(C, parts);
}
export default makeEpisode({
  title: 'لو الزرافات اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ١٦ يوم!',
  end: 16, hookShot: 'AER_LOW', sound: 'birds', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { GIR: { p: [-26, 3.4, 64], p2: [-24, 3.6, 60], look: [-20, 4.2, 40], fov: 52 },
    WIN: { p: [-42, 15, 32], p2: [-38, 14, 29], look: [-18, 5, 4], fov: 55 } }),
  stages: [
    [4.3, 8.0, 'GIR', 0, 0, 'النهارده: زرافتين في الجنينة', 'الزرافة طولها لحد ٥.٥ م… قد دورين'],
    [8.0, 11.5, 'GIR', 0, 5, 'كل يوم العدد بيتضاعف…', 'رقبتها فيها ٧ فقرات بس… زيك بالظبط'],
    [11.5, 15.0, 'PARK', 5, 9, 'الجنينة بقت غابة رقاب!', 'قلب الزرافة وزنه حوالي ١١ كيلو'],
    [15.0, 18.5, 'WIN', 9, 11, 'الرقاب وصلت للدور التاني!', ''],
    [18.5, 22.0, 'AER_LOW', 11, 14, 'الشوارع مقفولة… برقاب طويلة.', ''],
    [22.0, 26.0, 'AER_MID', 14, 16, 'بقوا أكتر من كل زرافات أفريقيا!', 'في أفريقيا كلها حوالي ١١٧ ألف زرافة بس'],
    [26.0, 30.0, 'AER_LOW', 16, 16, 'وكل ده بدأ بزرافتين.', ''],
    [30.0, 38.0, 'AER_LOW', 16, 16, 'وكل ده بدأ بزرافتين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الزرافات',
  stats: d => {
    const s = [d < 5 ? 'ورق الشجر بيخلص' : 'مفيش ورقة شجر باقية'];
    if (d >= 9) s.push('الناس بتقفل الشبابيك');
    if (d >= 11) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'لو عندك زرافة… هتسميها إيه؟',
  askSub: 'اكتب الاسم في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: d < 10 ? 1 : 0 }),
  init(C) { hd = herd(C, { geo: giraffeGeo(C), N: NMAX, gap: 2.4, cols: [0xffffff], hop: 0.0, scale: 1, mix: 0.25 }); },
  update(C, st) { hd.set(Math.min(NMAX, Math.round(N(st.d))), st.t, 0); },
});
