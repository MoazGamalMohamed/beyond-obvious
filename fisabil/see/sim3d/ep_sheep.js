// FS-V «لو الخرفان اتضاعفت كل يوم؟» — 2 sheep in the park today, twice as many every day.
// Facts: New Zealand has about 5 sheep for every person (Stats NZ / Beef + Lamb NZ, ~25 million vs ~5 million);
// "Chris", a merino found in Australia in 2015, carried a 41.1 kg fleece (Guinness World Records); a sheep ~1 m².
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged, fill, canvasTex } from './mech.js';

let hd, pile, T0 = [-20, 40];
const N = d => 2 * Math.pow(2, d);
const CITY = 270000 * 1.2;                            // sheep that fit on the city's ground (~1.2 per m²)
function sheepGeo(C) {                                 // ~0.9 m tall, woolly white body, facing +x
  const { THREE } = C, W = 0xffffff, K = 0x2b2b2b, E = 0xffffff, P = 0x111111;
  const p = [
    [new THREE.IcosahedronGeometry(0.42, 1), W, { p: [0, 0.62, 0], s: [1.35, 0.95, 0.95] }],
    [new THREE.IcosahedronGeometry(0.22, 1), W, { p: [0.35, 0.85, 0.18] }], [new THREE.IcosahedronGeometry(0.22, 1), W, { p: [-0.3, 0.88, -0.15] }],
    [new THREE.IcosahedronGeometry(0.2, 1), W, { p: [0.05, 0.95, 0.05] }],
    [new THREE.SphereGeometry(0.17, 10, 8), K, { p: [0.62, 0.72, 0], s: [1.3, 1, 0.9] }],
    [new THREE.BoxGeometry(0.16, 0.05, 0.08), K, { p: [0.58, 0.78, 0.17], r: [0.4, 0, 0] }], [new THREE.BoxGeometry(0.16, 0.05, 0.08), K, { p: [0.58, 0.78, -0.17], r: [-0.4, 0, 0] }],
    [new THREE.SphereGeometry(0.04, 6, 5), E, { p: [0.75, 0.78, 0.08] }], [new THREE.SphereGeometry(0.04, 6, 5), E, { p: [0.75, 0.78, -0.08] }],
    [new THREE.SphereGeometry(0.02, 5, 4), P, { p: [0.785, 0.785, 0.085] }], [new THREE.SphereGeometry(0.02, 5, 4), P, { p: [0.785, 0.785, -0.085] }],
    [new THREE.IcosahedronGeometry(0.1, 0), W, { p: [0.55, 0.88, 0] }],
  ];
  for (const [x, z] of [[0.3, 0.2], [0.3, -0.2], [-0.3, 0.2], [-0.3, -0.2]]) p.push([new THREE.CylinderGeometry(0.05, 0.045, 0.4, 6), K, { p: [x, 0.2, z] }]);
  return merged(C, p);
}
const pileH = d => Math.max(0, N(d) / CITY - 1) * 0.9;    // extra layers of sheep (m)
export default makeEpisode({
  title: 'لو الخرفان اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ٢٠ يوم!',
  end: 20, hookShot: 'AER_LOW', shots: Object.assign({}, SHOTS, { BUN: { p: [-16.5, 1.1, 44.5], p2: [-16.8, 1.1, 44], look: [-20, 0.6, 40], fov: 55 }, BUN2: { p: [-34, 4, 58], p2: [-32, 4.3, 55], look: [-20, 0.4, 40], fov: 55 } }), sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'BUN', 0, 0, 'النهارده: خروفين في الجنينة', 'في نيوزيلندا حوالي ٥ خرفان لكل واحد!'],
    [8.0, 11.5, 'BUN2', 0, 7, 'كل يوم العدد بيتضاعف…', 'خروف اسمه كريس كان شايل ٤١ كيلو صوف!'],
    [11.5, 15.0, 'PARK', 7, 12, 'الجنينة بقت سحاب أبيض!', ''],
    [15.0, 18.5, 'ROAD', 12, 15, 'الخرفان نزلت الشارع.', ''],
    [18.5, 22.0, 'AER_LOW', 15, 18, 'مفيش متر فاضي في المدينة.', ''],
    [22.0, 26.0, 'AER_MID', 18, 20, 'الخرفان بقت طبقات فوق بعض!', ''],
    [26.0, 30.0, 'AER_MID', 20, 20, 'جبل صوف بيغطي العمارات.', ''],
    [30.0, 38.0, 'AER_LOW', 20, 20, 'وكل ده بدأ بخروفين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الخرفان',
  stats: d => {
    const s = [];
    s.push(pileH(d) > 0.05 ? 'ارتفاع الخرفان: ' + AR(pileH(d) < 1 ? Math.round(pileH(d) * 100) : Math.round(pileH(d))) + (pileH(d) < 1 ? ' سم' : ' م') : (d < 7 ? 'الحشيش بيخلص' : 'مفيش ورقة خضرا'));
    if (d >= 12) s.push('الكل بيعد خرفان… وصاحي');
    if (d >= 15) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'لو عديت الخرفان دي… هتنام إمتى؟',
  state: (d, t) => {
    const o = { people: d < 15 ? 1 : 0 };
    if (t >= 4.3 && t < 8.0) { const [x, z] = T0, k = (t - 4.3) / 3.7; o.shot = { p: [x + 2.6 - 0.4 * k, 1.2, z + 3.2 - 0.3 * k], look: [x - 0.5, 0.55, z - 0.3], fov: 55, wob: 0.2 }; o.k = 0; }
    return o;
  },
  init(C) {
    hd = herd(C, { geo: sheepGeo(C), N: 26000, gap: 1.0, cols: [0xffffff, 0xf3efe6, 0xe9e2d4, 0xffffff, 0x8a7f74], hop: 0.04, scale: 1, mix: 0.3 }); T0 = [hd.P[0][0], hd.P[0][1]]; hd.im.setColorAt(0, new C.THREE.Color(0xffffff)); hd.im.setColorAt(1, new C.THREE.Color(0xffffff));
    pile = fill(C, {
      color: 0xffffff, rough: 0.95, amp: 0.15, wl: 0.25, speed: 0.6, mat: { transparent: true, opacity: 0, depthWrite: false },
      tex: () => canvasTex(C, 256, (g, n) => {
        g.fillStyle = '#d8d2c6'; g.fillRect(0, 0, n, n); const R = C.rng(3), cols = ['#ffffff', '#f6f2ea', '#ece6da', '#ffffff', '#ffffff'];
        for (let i = 0; i < 380; i++) { const x = R() * n, y = R() * n, a = R() * 6.3; g.fillStyle = cols[i % 5];
          g.beginPath(); g.ellipse(x, y, 9, 6, a, 0, 6.3); g.fill();
          g.beginPath(); g.ellipse(x + Math.cos(a) * 9, y + Math.sin(a) * 9, 5, 5, 0, 0, 6.3); g.fill();
          g.fillStyle = '#2b2b2b'; for (const k of [1]) { g.beginPath(); g.ellipse(x + Math.cos(a) * 14 - Math.sin(a) * k * 2.5, y + Math.sin(a) * 14 + Math.cos(a) * k * 2.5, 4, 1.5, a, 0, 6.3); g.fill(); } }
      }), rep: 420,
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
