// FS-V «لو الميركات اتضاعفت كل يوم؟» — 2 meerkats in the park today, twice as many every day.
// Facts (Kalahari Meerkat Project, Cambridge; San Diego Zoo Wildlife Alliance): a meerkat stands about 30 cm tall on its
// back legs; while the group digs for food, one meerkat stands guard and calls out when it sees an eagle or a jackal;
// a group ("mob") is usually 20-50 animals living in burrows; meerkats eat scorpions and resist some of their venom.
import { makeEpisode, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged } from './mech.js';

let hd, T0 = [-20, 40];
const N = d => 2 * Math.pow(2, d);
function meerGeo(C) {                                   // standing meerkat ~32 cm, facing +x; white parts take the instance tint
  const { THREE } = C, W = 0xffffff, K = 0x2a1d14, P = 0xc79c72;
  return merged(C, [
    [new THREE.CylinderGeometry(0.045, 0.06, 0.2, 9), W, { p: [0, 0.14, 0] }],
    [new THREE.SphereGeometry(0.06, 9, 7), W, { p: [0, 0.05, 0], s: [1, 0.8, 1] }],
    [new THREE.SphereGeometry(0.045, 9, 7), W, { p: [0.005, 0.26, 0] }],
    [new THREE.ConeGeometry(0.022, 0.06, 7), P, { p: [0.06, 0.255, 0], r: [0, 0, -Math.PI / 2] }],
    [new THREE.SphereGeometry(0.007, 5, 4), K, { p: [0.09, 0.256, 0] }],
    [new THREE.SphereGeometry(0.014, 6, 5), K, { p: [0.03, 0.27, 0.022], s: [1, 1, 0.6] }],
    [new THREE.SphereGeometry(0.014, 6, 5), K, { p: [0.03, 0.27, -0.022], s: [1, 1, 0.6] }],
    [new THREE.SphereGeometry(0.012, 5, 4), K, { p: [-0.01, 0.295, 0.035] }],
    [new THREE.SphereGeometry(0.012, 5, 4), K, { p: [-0.01, 0.295, -0.035] }],
    [new THREE.CylinderGeometry(0.01, 0.012, 0.07, 5), W, { p: [0.04, 0.17, 0.03], r: [0, 0, 0.5] }],
    [new THREE.CylinderGeometry(0.01, 0.012, 0.07, 5), W, { p: [0.04, 0.17, -0.03], r: [0, 0, 0.5] }],
    [new THREE.CylinderGeometry(0.006, 0.014, 0.16, 5), W, { p: [-0.08, 0.04, 0], r: [0, 0, 1.2] }],
    [new THREE.SphereGeometry(0.01, 5, 4), K, { p: [-0.15, 0.01, 0] }],
    [new THREE.CylinderGeometry(0.03, 0.045, 0.1, 8), P, { p: [0.012, 0.14, 0], s: [0.8, 1, 0.9] }],
  ]);
}
export default makeEpisode({
  title: 'لو الميركات اتضاعفت كل يوم؟',
  hook: 'ده شكل الشارع بعد ١٤ يوم!',
  end: 14, hookShot: 'MK_ST', sound: 'birds', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { LAWN: { p: [12, 7, 76], p2: [6, 6.5, 72], look: [-14, 1, 34], fov: 55 },
    MK2: { p: [-24.2, 0.5, 45.6], p2: [-23.8, 0.48, 45.2], look: [-20, 0.25, 40], fov: 50, wob: 0.02 },
    LAWN2: { p: [28, 4.5, 64], p2: [22, 4.2, 60], look: [-14, 0.4, 36], fov: 55 },
    MK_ST: { p: [-40, 2.2, 9], p2: [-34, 2.1, 8.5], look: [0, 0.5, 0], fov: 55 } }),
  stages: [
    [4.3, 8.0, 'MK1', 0, 0, 'النهارده: ٢ ميركات في الجنينة', 'واقف على رجليه طوله حوالي ٣٠ سم'],
    [8.0, 11.5, 'MK2', 0, 6, 'كل يوم العدد بيتضاعف…', 'واحد بيقف حارس… والباقي بيدور على أكل'],
    [11.5, 15.0, 'LAWN', 6, 10, 'الجنينة كلها حراس!', 'العيلة الواحدة من ٢٠ لـ ٥٠ ميركات'],
    [15.0, 18.5, 'ROAD', 10, 13, 'الميركات نزلت الشارع.', ''],
    [18.5, 22.0, 'MK_ST', 13, 14, 'كله واقف بيبص على العربيات.', ''],
    [22.0, 26.0, 'LAWN2', 14, 14, '٣٢ ألف ميركات!', 'بياكل العقارب… وسمها مش بيأثر فيه قوي'],
    [26.0, 30.0, 'LAWN', 14, 14, 'ومفيش عقرب في المدينة.', ''],
    [30.0, 38.0, 'MK_ST', 14, 14, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الميركات',
  stats: d => { const s = ['حراس واقفين: ' + bigWords(Math.max(1, Math.round(N(d) / 30)))]; if (d >= 10) s.push('العربيات مش بتتحرك'); return s; },
  ask: 'تحب تبقى الحارس ولا اللي بياكل؟',
  state: (d, t) => {
    const o = { people: d < 13 ? 1 : 0.3 };
    if (t >= 4.3 && t < 8.0) { const [x, z] = T0, k = (t - 4.3) / 3.7; o.shot = { p: [x + 0.95 - 0.1 * k, 0.3, z + 0.7 - 0.08 * k], look: [x - 0.1, 0.22, z - 0.1], fov: 50, wob: 0.015 }; o.k = 0; }
    if (t >= 8.0 && t < 11.5) { const [x, z] = T0, k = (t - 8) / 3.5; o.shot = { p: [x + 2.2 - 0.4 * k, 0.7 + 0.2 * k, z + 1.8 - 0.3 * k], look: [x - 0.3, 0.2, z - 0.3], fov: 55, wob: 0.03 }; o.k = 0; }
    return o;
  },
  init(C) {
    hd = herd(C, { geo: meerGeo(C), N: 32768, gap: 0.5, cols: [0xd9b48a, 0xcfa679, 0xe2bf97, 0xc69c6d], hop: 0.0, scale: 1.25, mix: 0.3 });
    T0 = [hd.P[0][0], hd.P[0][1]]; hd.P[0][2] = -0.6; hd.P[1][2] = -0.2; hd.P[1][0] = T0[0] + 0.32; hd.P[1][1] = T0[1] - 0.3;
  },
  update(C, st) { hd.set(Math.min(32768, Math.round(N(st.d))), st.t * 0.6, 0); },
});
