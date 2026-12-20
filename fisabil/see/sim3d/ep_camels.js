// FS-V «لو الجمال اتضاعفت كل يوم؟» — 2 camels in the park today, twice as many every day.
// Facts: a camel's hump stores fat, not water; a thirsty camel can drink ~100 L in ~10 minutes; Australia has the
// world's largest herd of wild camels (~300,000, descendants of 1800s imports).
import { makeEpisode, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged } from './mech.js';

let hd;
const NMAX = 9000, N = d => 2 * Math.pow(2, d);
function camelGeo(C) {                                 // dromedary ~2.1 m at the hump, facing +x
  const { THREE } = C, T = 0xd4a35a, D = 0xb07f3c, K = 0x1a1a1a, W = 0xffffff;
  const p = [
    [new THREE.SphereGeometry(0.55, 12, 9), T, { p: [0, 1.45, 0], s: [1.6, 0.75, 0.8] }],
    [new THREE.SphereGeometry(0.42, 12, 9), D, { p: [0, 1.85, 0], s: [1.1, 0.9, 0.8] }],
    [new THREE.CylinderGeometry(0.13, 0.18, 0.95, 8), T, { p: [0.95, 1.75, 0], r: [0, 0, -0.75] }],
    [new THREE.SphereGeometry(0.16, 10, 8), T, { p: [1.32, 2.12, 0], s: [1.5, 0.9, 0.9] }],
    [new THREE.SphereGeometry(0.045, 6, 5), W, { p: [1.36, 2.2, 0.12] }], [new THREE.SphereGeometry(0.045, 6, 5), W, { p: [1.36, 2.2, -0.12] }],
    [new THREE.SphereGeometry(0.025, 5, 4), K, { p: [1.39, 2.21, 0.14] }], [new THREE.SphereGeometry(0.025, 5, 4), K, { p: [1.39, 2.21, -0.14] }],
    [new THREE.ConeGeometry(0.05, 0.1, 4), D, { p: [1.2, 2.28, 0.08] }], [new THREE.ConeGeometry(0.05, 0.1, 4), D, { p: [1.2, 2.28, -0.08] }],
    [new THREE.CylinderGeometry(0.03, 0.02, 0.5, 5), D, { p: [-0.9, 1.3, 0], r: [0, 0, -0.4] }],
  ];
  for (const [x, z] of [[0.55, 0.22], [0.55, -0.22], [-0.55, 0.22], [-0.55, -0.22]]) {
    p.push([new THREE.CylinderGeometry(0.09, 0.07, 1.2, 7), T, { p: [x, 0.6, z] }]);
    p.push([new THREE.CylinderGeometry(0.11, 0.11, 0.08, 7), D, { p: [x, 0.04, z] }]);
  }
  return merged(C, p);
}
export default makeEpisode({
  title: 'لو الجمال اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ١٨ يوم!',
  end: 18, hookShot: 'AER_LOW', sound: 'wind', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { GIR: { p: [-24, 1.9, 46.5], p2: [-23.6, 1.9, 45.8], look: [-20, 1.4, 40], fov: 58 }, GIR2: { p: [-32, 3.4, 64], p2: [-29, 3.6, 59], look: [-20, 1.6, 40], fov: 55 },
    WIN: { p: [-42, 15, 32], p2: [-38, 14, 29], look: [-18, 3, 4], fov: 55 } }),
  stages: [
    [4.3, 8.0, 'GIR', 0, 0, 'النهارده: جملين في الجنينة', 'سنام الجمل فيه دهون… مش مية!'],
    [8.0, 11.5, 'GIR2', 0, 5, 'كل يوم العدد بيتضاعف…', 'الجمل العطشان ممكن يشرب حوالي ١٠٠ لتر في ١٠ دقايق'],
    [11.5, 15.0, 'PARK', 5, 9, 'الجنينة بقت صحرا!', ''],
    [15.0, 18.5, 'WIN', 9, 11, 'الجمال نزلت الشارع.', ''],
    [18.5, 22.0, 'AER_LOW', 11, 15, 'كل المدينة بقت قافلة.', 'أكبر قطيع جمال بري في العالم عايش في أستراليا!'],
    [22.0, 26.0, 'AER_MID', 15, 18, 'الجمال مغطية كل حتة.', ''],
    [26.0, 30.0, 'AER_LOW', 18, 18, 'نص مليون جمل!', ''],
    [30.0, 38.0, 'AER_LOW', 18, 18, 'وكل ده بدأ بجملين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الجمال',
  stats: d => {
    const s = [d < 5 ? 'الجمال بتاكل الشجر' : 'مفيش ورقة خضرا'];
    if (d >= 9) s.push('العربيات مش بتتحرك');
    if (d >= 11) s.push('محطات المية فاضية');
    return s;
  },
  ask: 'ركبت جمل قبل كده؟',
  state: d => ({ people: d < 10 ? 1 : 0 }),
  init(C) { hd = herd(C, { geo: camelGeo(C), N: NMAX, gap: 2.8, cols: [0xffffff], hop: 0.0, scale: 1, mix: 0.25 }); },
  update(C, st) { hd.set(Math.min(NMAX, Math.round(N(st.d))), st.t, 0); },
});
