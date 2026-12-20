// FS-V «لو الكوالا اتضاعفت كل يوم؟» — 2 koalas in the park today, twice as many every day.
// Facts (Australian Koala Foundation; Australian Museum): koalas sleep up to 18-22 hours a day because eucalyptus leaves
// give very little energy; an adult eats roughly 0.5-1 kg of eucalyptus leaves a day; koala fingerprints are so like
// human ones that they are hard to tell apart even under a microscope (Henneberg, Lambert & Leigh, "Fingerprint homoplasy:
// koalas and humans", Natural Science 1997); koalas are marsupials (joey in the pouch), adults ~60-85 cm, 4-15 kg.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged, fill, canvasTex } from './mech.js';

let hd, pile, T0 = [-20, 40];
const N = d => 2 * Math.pow(2, d);
function koalaGeo(C) {                                 // koala sitting, ~60 cm tall, facing +x, grey (white base for tint)
  const { THREE } = C, W = 0xffffff, K = 0x1b1b1f, L = 0xf3f0ea, P = 0xe8c9c9;
  return merged(C, [
    [new THREE.SphereGeometry(0.2, 10, 8), W, { p: [0, 0.22, 0], s: [1.0, 1.15, 1.0] }],
    [new THREE.SphereGeometry(0.13, 9, 7), L, { p: [0.1, 0.2, 0], s: [0.55, 1.0, 0.9] }],
    [new THREE.SphereGeometry(0.15, 10, 8), W, { p: [0.05, 0.5, 0], s: [0.95, 0.9, 1.05] }],
    [new THREE.SphereGeometry(0.085, 9, 7), W, { p: [0.0, 0.6, 0.14], s: [0.5, 1, 1] }], [new THREE.SphereGeometry(0.085, 9, 7), W, { p: [0.0, 0.6, -0.14], s: [0.5, 1, 1] }],
    [new THREE.SphereGeometry(0.06, 8, 6), L, { p: [0.03, 0.6, 0.15], s: [0.4, 1, 1] }], [new THREE.SphereGeometry(0.06, 8, 6), L, { p: [0.03, 0.6, -0.15], s: [0.4, 1, 1] }],
    [new THREE.SphereGeometry(0.038, 8, 6), K, { p: [0.19, 0.48, 0], s: [0.8, 1.2, 0.9] }],
    [new THREE.SphereGeometry(0.018, 6, 5), K, { p: [0.165, 0.54, 0.06] }], [new THREE.SphereGeometry(0.018, 6, 5), K, { p: [0.165, 0.54, -0.06] }],
    [new THREE.SphereGeometry(0.06, 7, 5), W, { p: [0.15, 0.27, 0.11], s: [1.3, 0.7, 0.8] }], [new THREE.SphereGeometry(0.06, 7, 5), W, { p: [0.15, 0.27, -0.11], s: [1.3, 0.7, 0.8] }],
    [new THREE.SphereGeometry(0.07, 7, 5), W, { p: [0.12, 0.05, 0.11], s: [1.4, 0.6, 0.9] }], [new THREE.SphereGeometry(0.07, 7, 5), W, { p: [0.12, 0.05, -0.11], s: [1.4, 0.6, 0.9] }],
  ]);
}
const CITY = 1e9;                                      // never layered here
const pileH = d => Math.max(0, N(d) / CITY - 1) * 0.45;   // extra layers of quokkas (m)
export default makeEpisode({
  title: 'لو الكوالا اتضاعفت كل يوم؟',
  hook: 'ده شكل الجنينة بعد ١٤ يوم!',
  end: 14, hookShot: 'LAWN', shots: Object.assign({}, SHOTS, { LAWN: { p: [12, 7, 76], p2: [6, 6.5, 72], look: [-14, 1, 34], fov: 55 }, BUN2: { p: [-27, 2.4, 49], p2: [-26, 2.4, 47.5], look: [-20, 0.4, 40], fov: 55 },
    HG_ST: { p: [-40, 2.2, 9], p2: [-34, 2.1, 8.5], look: [0, 0.5, 0], fov: 55 } }), sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'BUN', 0, 0, 'النهارده: ٢ كوالا في الجنينة', 'بينام لحد ٢٠ ساعة في اليوم!'],
    [8.0, 11.5, 'BUN2', 0, 6, 'كل يوم العدد بيتضاعف…', 'بصمة صوابعه شبه بصمة الإنسان جدًا'],
    [11.5, 15.0, 'LAWN', 6, 10, 'بقوا أكتر من ١٠٠!', ''],
    [15.0, 18.5, 'ROAD', 10, 13, 'الكوالا نزلت الشارع.', ''],
    [18.5, 22.0, 'HG_ST', 13, 14, 'الشارع كله كوالا!', ''],
    [22.0, 26.0, 'LAWN', 14, 14, '٣٢ ألف كوالا!', 'بياكل ورق كافور بس… حوالي نص كيلو في اليوم'],
    [26.0, 30.0, 'HG_ST', 14, 14, 'والعربيات واقفة مستنية.', ''],
    [30.0, 38.0, 'LAWN', 14, 14, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الكوالا',
  stats: d => {
    const kg = N(d) * 0.5, s = ['ورق كافور في اليوم: ' + (kg < 1000 ? AR(Math.round(kg)) + ' كيلو' : bigWords(Math.round(kg / 1000)) + ' طن')];
    if (d >= 10) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'تنام ٢٠ ساعة زي الكوالا؟',
  state: (d, t) => {
    const o = { people: d < 13 ? 1 : 0.3 };
    if (t >= 4.3 && t < 8.0) { const [x, z] = T0, k = (t - 4.3) / 3.7; o.shot = { p: [x + 1.6 - 0.15 * k, 0.75, z + 1.3 - 0.12 * k], look: [x - 0.2, 0.9, z - 0.25], fov: 50, wob: 0.03 }; o.k = 0; }
    return o;
  },
  init(C) {
    const { THREE } = C;
    hd = herd(C, { geo: koalaGeo(C), N: 16384 * 2, gap: 1.0, cols: [0xbfc2c8, 0xb2b5bc, 0xc9cbd0, 0xa9adb4], hop: 0.0, scale: 1, mix: 0.3 });
    T0 = [hd.P[0][0], hd.P[0][1]]; hd.P[0][2] = -0.75; hd.P[1][2] = -0.3; hd.P[1][0] = T0[0] - 0.5; hd.P[1][1] = T0[1] - 1.5;
    pile = fill(C, {
      color: 0xffffff, rough: 0.95, amp: 0.08, wl: 0.25, speed: 0.6, mat: { transparent: true, opacity: 0, depthWrite: false },
      tex: () => canvasTex(C, 256, (g, n) => {
        g.fillStyle = '#4a3422'; g.fillRect(0, 0, n, n); const R = C.rng(3);
        for (let i = 0; i < 240; i++) { const x = R() * n, y = R() * n;
          g.fillStyle = ['#8a6a4a', '#7d5e40', '#957555'][i % 3]; g.beginPath(); g.arc(x, y, 9, 0, 6.3); g.fill();
          g.fillStyle = '#1d1410'; g.fillRect(x + 3, y - 2, 2, 2); g.fillRect(x - 4, y - 2, 2, 2); }
      }), rep: 420,
    });
  },
  update(C, st) {
    const n = N(st.d), h = pileH(st.d);
    hd.set(Math.min(32768, Math.round(n)), st.t, 0);
    pile.set(-5, st.t);
    pile.mesh.material.opacity = Math.max(0, Math.min(1, (n - CITY * 0.9) / (CITY * 0.5)));
    pile.mesh.material.depthWrite = pile.mesh.material.opacity > 0.9;
  },
});
