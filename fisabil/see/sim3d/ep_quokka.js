// FS-V «لو الكوكا اتضاعفت كل يوم؟» — 2 quokkas in the park today, twice as many every day.
// Facts: the quokka (Setonix brachyurus) is a cat-sized marsupial (~2.5-5 kg, ~40-54 cm) from south-west Australia,
// most famous on Rottnest Island, home to roughly 10,000 of them (Rottnest Island Authority); its upturned mouth makes it
// look like it is smiling, which made "quokka selfies" famous; females carry their joey in a pouch; quokkas can climb
// small trees and shrubs (Australian Museum / WA Department of Biodiversity, Conservation and Attractions).
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged, fill, canvasTex } from './mech.js';

let hd, pile, T0 = [-20, 40];
const N = d => 2 * Math.pow(2, d);
function quokkaGeo(C) {                                // quokka sitting up, ~45 cm tall, facing +x
  const { THREE } = C, W = 0xffffff, K = 0x1d1410, P = 0x5a3a24, L = 0xe8d4b8;
  return merged(C, [
    [new THREE.SphereGeometry(0.15, 10, 8), W, { p: [0, 0.17, 0], s: [1.1, 1.2, 1] }],
    [new THREE.SphereGeometry(0.1, 9, 7), L, { p: [0.08, 0.17, 0], s: [0.6, 1.0, 0.9] }],
    [new THREE.SphereGeometry(0.1, 10, 8), W, { p: [0.05, 0.38, 0] }],
    [new THREE.SphereGeometry(0.06, 8, 6), L, { p: [0.12, 0.35, 0], s: [1, 0.8, 1.1] }],
    [new THREE.SphereGeometry(0.018, 6, 5), K, { p: [0.18, 0.37, 0] }],
    [new THREE.TorusGeometry(0.022, 0.006, 4, 8, Math.PI), K, { p: [0.172, 0.33, 0], r: [0, Math.PI / 2, Math.PI] }],
    [new THREE.SphereGeometry(0.014, 6, 5), K, { p: [0.13, 0.42, 0.05] }], [new THREE.SphereGeometry(0.014, 6, 5), K, { p: [0.13, 0.42, -0.05] }],
    [new THREE.SphereGeometry(0.045, 7, 5), W, { p: [0.0, 0.48, 0.07], s: [0.6, 1, 1] }], [new THREE.SphereGeometry(0.045, 7, 5), W, { p: [0.0, 0.48, -0.07], s: [0.6, 1, 1] }],
    [new THREE.SphereGeometry(0.025, 6, 5), P, { p: [0.015, 0.48, 0.075], s: [0.5, 1, 1] }], [new THREE.SphereGeometry(0.025, 6, 5), P, { p: [0.015, 0.48, -0.075], s: [0.5, 1, 1] }],
    [new THREE.BoxGeometry(0.06, 0.12, 0.04), W, { p: [0.14, 0.2, 0.07], r: [0, 0, -0.5] }], [new THREE.BoxGeometry(0.06, 0.12, 0.04), W, { p: [0.14, 0.2, -0.07], r: [0, 0, -0.5] }],
    [new THREE.BoxGeometry(0.22, 0.05, 0.07), W, { p: [0.06, 0.025, 0.07] }], [new THREE.BoxGeometry(0.22, 0.05, 0.07), W, { p: [0.06, 0.025, -0.07] }],
    [new THREE.CylinderGeometry(0.025, 0.012, 0.24, 5), W, { p: [-0.18, 0.08, 0], r: [0, 0, 1.2] }],
  ]);
}
const CITY = 40000;                                    // quokkas that fit on the park + road
const pileH = d => Math.max(0, N(d) / CITY - 1) * 0.45;   // extra layers of quokkas (m)
export default makeEpisode({
  title: 'لو الكوكا اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ١٥ يوم!',
  end: 15, hookShot: 'AER_LOW', shots: Object.assign({}, SHOTS, { LAWN: { p: [12, 7, 76], p2: [6, 6.5, 72], look: [-14, 1, 34], fov: 55 }, BUN2: { p: [-27, 2.4, 49], p2: [-26, 2.4, 47.5], look: [-20, 0.3, 40], fov: 55 } }), sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'BUN', 0, 0, 'النهارده: ٢ كوكا في الجنينة', 'أسعد حيوان في العالم… شكل بُقه كأنه بيضحك'],
    [8.0, 11.5, 'BUN2', 0, 6, 'كل يوم العدد بيتضاعف…', 'حيوان جرابي من أستراليا… زي الكنغر بس قد القطة'],
    [11.5, 15.0, 'LAWN', 6, 10, 'الجنينة كلها ضحك!', ''],
    [15.0, 18.5, 'ROAD', 10, 13, 'الكوكا نزلت الشارع.', ''],
    [18.5, 22.0, 'AER_LOW', 13, 14, 'المدينة كلها كوكا!', ''],
    [22.0, 26.0, 'AER_MID', 14, 15, 'مفيش متر فاضي… بقوا طبقات!', ''],
    [26.0, 30.0, 'AER_MID', 15, 15, '٦٥ ألف كوكا!', 'في جزيرة روتنست بأستراليا عايش حوالي ١٠ آلاف'],
    [30.0, 38.0, 'AER_LOW', 15, 15, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الكوكا',
  stats: d => {
    const s = [];
    s.push(pileH(d) > 0.05 ? 'ارتفاع الكوكا: ' + AR(Math.round(pileH(d) * 100)) + ' سم' : (d < 6 ? 'بياكلوا ورق الشجر' : 'السيلفي في كل حتة'));
    if (d >= 10) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'تاخد سيلفي مع كوكا؟',
  state: (d, t) => {
    const o = { people: d < 13 ? 1 : 0 };
    if (t >= 4.3 && t < 8.0) { const [x, z] = T0, k = (t - 4.3) / 3.7; o.shot = { p: [x + 1.4 - 0.15 * k, 0.75, z + 1.2 - 0.15 * k], look: [x - 0.2, 0.68, z - 0.25], fov: 50, wob: 0.03 }; o.k = 0; }
    return o;
  },
  init(C) {
    const { THREE } = C;
    hd = herd(C, { geo: quokkaGeo(C), N: 40000, gap: 0.9, cols: [0x8a6a4a, 0x7d5e40, 0x957555, 0x6f5238], hop: 0.06, scale: 1, mix: 0.3 });
    T0 = [hd.P[0][0], hd.P[0][1]]; hd.P[0][2] = -0.75; hd.P[1][2] = -0.3; hd.P[1][0] = T0[0] + 0.55; hd.P[1][1] = T0[1] - 0.5;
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
    hd.set(Math.min(40000, Math.round(n)), st.t, h);
    pile.set(h + 0.45, st.t);
    pile.mesh.material.opacity = Math.max(0, Math.min(1, (n - CITY * 0.9) / (CITY * 0.5)));
    pile.mesh.material.depthWrite = pile.mesh.material.opacity > 0.9;
  },
});
