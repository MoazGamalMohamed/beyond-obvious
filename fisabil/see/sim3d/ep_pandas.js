// FS-V «لو الباندا اتضاعفت كل يوم؟» — 2 giant pandas in the park today, twice as many every day.
// Facts: China's 4th national survey (2014) counted 1,864 giant pandas in the wild; a panda eats ~12-38 kg of bamboo
// a day and spends up to ~14 hours eating; a newborn panda is ~100 g, about 1/900 of its mother (WWF).
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged, fill, canvasTex } from './mech.js';

let hd, pile;
const N = d => 2 * Math.pow(2, d);
const CITY = 270000 * 0.7;                             // pandas that fit on the city's ground
const pileH = d => Math.max(0, N(d) / CITY - 1) * 0.9;  // extra layers of pandas (m)
function pandaGeo(C) {                                 // sitting giant panda ~0.9 m tall, facing +x
  const { THREE } = C, W = 0xf7f5ef, K = 0x1c1c1e, G = 0x5fae3c, E = 0xffffff;
  return merged(C, [
    [new THREE.SphereGeometry(0.36, 12, 10), W, { p: [0, 0.36, 0], s: [1, 1.05, 1] }],
    [new THREE.SphereGeometry(0.27, 12, 10), W, { p: [0.12, 0.78, 0] }],
    [new THREE.SphereGeometry(0.09, 8, 6), K, { p: [0.05, 1.0, 0.18] }], [new THREE.SphereGeometry(0.09, 8, 6), K, { p: [0.05, 1.0, -0.18] }],
    [new THREE.SphereGeometry(0.07, 8, 6), K, { p: [0.33, 0.82, 0.1], s: [0.5, 1.2, 1] }], [new THREE.SphereGeometry(0.07, 8, 6), K, { p: [0.33, 0.82, -0.1], s: [0.5, 1.2, 1] }],
    [new THREE.SphereGeometry(0.025, 6, 5), E, { p: [0.37, 0.84, 0.1] }], [new THREE.SphereGeometry(0.025, 6, 5), E, { p: [0.37, 0.84, -0.1] }],
    [new THREE.SphereGeometry(0.04, 6, 5), K, { p: [0.38, 0.72, 0] }],
    [new THREE.SphereGeometry(0.37, 12, 10), K, { p: [0.02, 0.55, 0], s: [0.75, 0.35, 1.05] }],
    [new THREE.CylinderGeometry(0.09, 0.1, 0.42, 8), K, { p: [0.25, 0.5, 0.25], r: [0.3, 0, -0.9] }], [new THREE.CylinderGeometry(0.09, 0.1, 0.42, 8), K, { p: [0.25, 0.5, -0.25], r: [-0.3, 0, -0.9] }],
    [new THREE.SphereGeometry(0.13, 8, 6), K, { p: [0.28, 0.1, 0.22], s: [1.3, 0.7, 1] }], [new THREE.SphereGeometry(0.13, 8, 6), K, { p: [0.28, 0.1, -0.22], s: [1.3, 0.7, 1] }],
    [new THREE.CylinderGeometry(0.02, 0.02, 0.7, 6), G, { p: [0.42, 0.6, 0.05], r: [0.2, 0, 0.4] }],
    [new THREE.BoxGeometry(0.1, 0.02, 0.05), G, { p: [0.5, 0.86, 0.1], r: [0.5, 0, 0.3] }],
  ]);
}
export default makeEpisode({
  title: 'لو الباندا اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ٢٠ يوم!',
  end: 20, hookShot: 'AER_LOW',
  shots: Object.assign({}, SHOTS, { PEN: { p: [-16, 1.3, 46.5], p2: [-15.5, 1.3, 45.5], look: [-20, 0.5, 41], fov: 55 } }),
  sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'PEN', 0, 0, 'النهارده: ٢ باندا في الجنينة', 'الباندا بتاكل لحد ٣٨ كيلو بامبو في اليوم'],
    [8.0, 11.5, 'PEN', 0, 5, 'كل يوم العدد بيتضاعف…', 'وبتقضي حوالي ١٤ ساعة في اليوم بتاكل!'],
    [11.5, 15.0, 'PARK', 5, 10, 'الجنينة بقت غابة باندا!', 'في الغابات كلها حوالي ١٨٦٤ باندا بس'],
    [15.0, 18.5, 'ROAD', 10, 14, 'بقوا أكتر من كل باندا الغابات!', ''],
    [18.5, 22.0, 'AER_LOW', 14, 17, 'المدينة كلها أبيض وأسود.', 'الباندا لما تتولد وزنها حوالي ١٠٠ جرام بس'],
    [22.0, 26.0, 'AER_MID', 17, 20, 'مفيش متر فاضي… بقوا طبقات!', ''],
    [26.0, 30.0, 'AER_MID', 20, 20, 'جبل باندا بيغطي العمارات.', ''],
    [30.0, 38.0, 'AER_LOW', 20, 20, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الباندا',
  stats: d => {
    const s = [];
    s.push(pileH(d) > 0.05 ? 'ارتفاع الباندا: ' + AR(pileH(d) < 1 ? Math.round(pileH(d) * 100) : Math.round(pileH(d))) + (pileH(d) < 1 ? ' سم' : ' م') : 'البامبو بيخلص');
    if (d >= 10) s.push('محلات الخضار فاضية');
    if (d >= 14) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'تختار الباندا ولا البطريق؟',
  state: d => ({ people: d < 12 ? 1 : 0 }),
  init(C) {
    hd = herd(C, { geo: pandaGeo(C), N: 26000, gap: 1.2, cols: [0xffffff], hop: 0.0, scale: 1, mix: 0.3 });
    pile = fill(C, {
      color: 0xffffff, rough: 0.8, amp: 0.3, wl: 0.6, speed: 0.4, mat: { transparent: true, opacity: 0, depthWrite: false },
      tex: () => canvasTex(C, 256, (g, n) => {
        g.fillStyle = '#d9d6cd'; g.fillRect(0, 0, n, n); const R = C.rng(4);
        for (let i = 0; i < 260; i++) { const x = R() * n, y = R() * n;
          g.fillStyle = '#1b1e26'; g.beginPath(); g.ellipse(x, y, 11, 11, 0, 0, 6.3); g.fill();
          g.fillStyle = '#f7f5ef'; g.beginPath(); g.ellipse(x, y, 9, 9, 0, 0, 6.3); g.fill(); g.fillStyle = '#1c1c1e'; g.beginPath(); g.arc(x - 6, y - 7, 3, 0, 6.3); g.arc(x + 6, y - 7, 3, 0, 6.3); g.fill(); g.beginPath(); g.ellipse(x - 3, y - 1, 2, 2.6, 0, 0, 6.3); g.ellipse(x + 3, y - 1, 2, 2.6, 0, 0, 6.3); g.fill();
          }
      }), rep: 70,
    });
  },
  update(C, st) {
    const n = N(st.d), h = pileH(st.d);
    hd.set(Math.min(26000, Math.round(n)), st.t, h);
    pile.set(h + 0.9, st.t);
    pile.mesh.material.opacity = Math.max(0, Math.min(1, (n - CITY * 0.9) / (CITY * 0.5)));
    pile.mesh.material.depthWrite = pile.mesh.material.opacity > 0.9;
  },
});
