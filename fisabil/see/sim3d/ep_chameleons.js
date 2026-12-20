// FS-V «لو الحرباية اتضاعفت كل يوم؟» — 2 chameleons in the park today, twice as many every day.
// Facts: panther chameleons change colour by actively tuning a lattice of guanine nanocrystals in skin cells
// (iridophores), not only by pigment (Teyssier et al., Nature Communications 6, 6368, 2015); they change colour mainly
// to signal and to manage temperature; each eye moves on its own, so a chameleon can look in two directions at once;
// the tongue can shoot out to about twice the body length (Anderson, Scientific Reports 2016, small species).
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged } from './mech.js';

let hd, T0 = [-20, 40], cc, ca, cb;
const N = d => 2 * Math.pow(2, d);
function chamGeo(C) {                                  // chameleon ~30 cm long, facing +x, white for instance tint
  const { THREE } = C, W = 0xffffff, K = 0x111111, E = 0xf2f2e6, Y = 0xffe14a;
  return merged(C, [
    [new THREE.SphereGeometry(0.08, 10, 8), W, { p: [0, 0.09, 0], s: [1.4, 1.05, 0.7] }],
    [new THREE.ConeGeometry(0.045, 0.1, 4), W, { p: [0, 0.17, 0], r: [0, 0, 0], s: [1.6, 1, 0.3] }],   // back crest
    [new THREE.SphereGeometry(0.05, 9, 7), W, { p: [0.11, 0.11, 0], s: [1.2, 1, 0.85] }],
    [new THREE.ConeGeometry(0.04, 0.08, 4), W, { p: [0.09, 0.17, 0], r: [0, 0, 0.6], s: [1, 1, 0.5] }],   // casque
    [new THREE.SphereGeometry(0.032, 8, 6), W, { p: [0.125, 0.13, 0.05] }], [new THREE.SphereGeometry(0.032, 8, 6), W, { p: [0.125, 0.13, -0.05] }],
    [new THREE.SphereGeometry(0.013, 6, 5), E, { p: [0.135, 0.135, 0.078] }], [new THREE.SphereGeometry(0.013, 6, 5), E, { p: [0.135, 0.135, -0.078] }],
    [new THREE.SphereGeometry(0.007, 6, 5), K, { p: [0.14, 0.137, 0.09] }], [new THREE.SphereGeometry(0.007, 6, 5), K, { p: [0.14, 0.137, -0.09] }],
    [new THREE.ConeGeometry(0.03, 0.05, 6), W, { p: [0.175, 0.105, 0], r: [0, 0, -Math.PI / 2] }],
    [new THREE.TorusGeometry(0.045, 0.014, 6, 12, 5.2), W, { p: [-0.14, 0.08, 0], r: [0, 0, 0.6] }],      // curled tail
    ...[[0.06, 0.04], [0.06, -0.04], [-0.06, 0.04], [-0.06, -0.04]].map(([x, z]) => [new THREE.CylinderGeometry(0.01, 0.01, 0.09, 5), W, { p: [x, 0.04, z], r: [z * 6, 0, 0] }]),
    [new THREE.BoxGeometry(0.05, 0.006, 0.012), Y, { p: [0.03, 0.085, 0.055] }], [new THREE.BoxGeometry(0.05, 0.006, 0.012), Y, { p: [0.03, 0.085, -0.055] }],
  ]);
}
const PAL = [0x2fbf4a, 0x19a7d8, 0xff8a1e, 0xe8345a, 0xffd23a, 0x8b4dd8, 0x34d1b0];
export default makeEpisode({
  title: 'لو الحرباية اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ١٥ يوم!',
  end: 15, hookShot: 'LAWN', shots: Object.assign({}, SHOTS, { LAWN: { p: [12, 7, 76], p2: [6, 6.5, 72], look: [-14, 1, 34], fov: 55 }, BUN2: { p: [-26, 2.0, 47.5], p2: [-25, 2.0, 46.5], look: [-20, 0.2, 40], fov: 55 } }), sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'BUN', 0, 0, 'النهارده: ٢ حرباية في الجنينة', 'كل عين بتلف لوحدها… بتبص في اتجاهين مرة واحدة'],
    [8.0, 11.5, 'BUN2', 0, 6, 'كل يوم العدد بيتضاعف…', 'بتغير لونها بكريستالات صغيرة جدًا جوه جلدها'],
    [11.5, 15.0, 'LAWN', 6, 10, 'بقوا أكتر من ١٠٠!', ''],
    [15.0, 18.5, 'ROAD', 10, 13, 'الحرابي نزلت الشارع.', ''],
    [18.5, 22.0, 'ROAD', 13, 14, 'الشارع بيغير لونه!', ''],
    [22.0, 26.0, 'LAWN', 14, 15, 'الجنينة بقت قوس قزح!', ''],
    [26.0, 30.0, 'BUN2', 15, 15, '٦٥ ألف حرباية!', 'لسانها بيطلع لحد ضعف طول جسمها'],
    [30.0, 38.0, 'LAWN', 15, 15, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الحرابي',
  stats: d => {
    const s = [d < 6 ? 'بتاكل حشرات' : 'ألوان: كتير جدًا'];
    if (d >= 10) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'تحب تبقى حرباية يوم واحد؟',
  state: (d, t) => {
    const o = { people: d < 13 ? 1 : 0 };
    if (t >= 4.3 && t < 8.0) { const [x, z] = T0, k = (t - 4.3) / 3.7; o.shot = { p: [x + 0.8 - 0.1 * k, 0.36, z + 0.65 - 0.08 * k], look: [x - 0.1, 0.22, z - 0.1], fov: 50, wob: 0.015 }; o.k = 0; }
    return o;
  },
  init(C) {
    hd = herd(C, { geo: chamGeo(C), N: 65536, gap: 0.7, cols: [0x2fbf4a], hop: 0.0, scale: 1.3, mix: 0.3 });
    T0 = [hd.P[0][0], hd.P[0][1]]; hd.P[0][2] = 0.88; hd.P[1][2] = 1.4; hd.P[1][0] = T0[0] + 0.3; hd.P[1][1] = T0[1] - 0.35;
    cc = new C.THREE.Color(); ca = new C.THREE.Color(); cb = new C.THREE.Color();
  },
  update(C, st) {
    const n = Math.min(65536, Math.round(N(st.d))), c = cc, a = ca, b = cb;
    hd.set(n, st.t, 0);
    for (let i = 0; i < n; i++) {                       // slow colour waves rolling across the crowd
      const p = hd.P[i], w = st.t * 0.35 + p[0] * 0.02 + p[1] * 0.03 + p[3] * 7, k = Math.floor(w), f = w - k;
      const e = f < 0.7 ? 0 : (f - 0.7) / 0.3;
      a.setHex(PAL[((k % 7) + 7) % 7]); b.setHex(PAL[((k + 1) % 7 + 7) % 7]);
      hd.im.setColorAt(i, c.copy(a).lerp(b, e * e * (3 - 2 * e)));
    }
    hd.im.instanceColor.needsUpdate = true;
  },
});
