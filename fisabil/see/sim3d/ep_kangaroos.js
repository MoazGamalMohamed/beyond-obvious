// FS-V «لو الكنغر اتضاعف كل يوم؟» — 2 kangaroos in the park today, twice as many every day.
// Facts: Australia has more kangaroos (~40 million+) than people (~26 million); a red kangaroo can cover ~8 m in one
// bound and reach ~55-70 km/h; it cannot walk backwards easily (its tail and feet).
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged, fill, canvasTex } from './mech.js';

let hd, pile, T0 = [-20, 40];
const N = d => 2 * Math.pow(2, d);
const CITY = 270000 * 1.5;                            // kangaroos that fit on the city's ground
function kangaGeo(C) {                                // red kangaroo ~1.5 m tall, facing +x
  const { THREE } = C, T = 0xc4703a, L = 0xe9c39b, K = 0x1a1a1a, W = 0xffffff, P = 0xe8a0a0;
  return merged(C, [
    [new THREE.SphereGeometry(0.3, 12, 9), T, { p: [-0.05, 0.62, 0], s: [1.0, 1.45, 0.85] }],
    [new THREE.SphereGeometry(0.2, 10, 8), L, { p: [0.12, 0.6, 0], s: [0.8, 1.4, 0.8] }],
    [new THREE.SphereGeometry(0.15, 10, 8), T, { p: [0.12, 1.2, 0], s: [1.3, 1, 0.9] }],
    [new THREE.ConeGeometry(0.06, 0.22, 5), T, { p: [0.05, 1.38, 0.08], r: [0.2, 0, 0] }], [new THREE.ConeGeometry(0.06, 0.22, 5), T, { p: [0.05, 1.38, -0.08], r: [-0.2, 0, 0] }],
    [new THREE.ConeGeometry(0.03, 0.12, 5), P, { p: [0.06, 1.38, 0.09], r: [0.2, 0, 0] }], [new THREE.ConeGeometry(0.03, 0.12, 5), P, { p: [0.06, 1.38, -0.09], r: [-0.2, 0, 0] }],
    [new THREE.SphereGeometry(0.035, 6, 5), W, { p: [0.24, 1.24, 0.07] }], [new THREE.SphereGeometry(0.035, 6, 5), W, { p: [0.24, 1.24, -0.07] }],
    [new THREE.SphereGeometry(0.02, 5, 4), K, { p: [0.262, 1.245, 0.08] }], [new THREE.SphereGeometry(0.02, 5, 4), K, { p: [0.262, 1.245, -0.08] }],
    [new THREE.SphereGeometry(0.03, 5, 4), K, { p: [0.31, 1.17, 0] }],
    [new THREE.CylinderGeometry(0.04, 0.03, 0.3, 5), T, { p: [0.2, 0.82, 0.1], r: [0, 0, -0.9] }], [new THREE.CylinderGeometry(0.04, 0.03, 0.3, 5), T, { p: [0.2, 0.82, -0.1], r: [0, 0, -0.9] }],
    [new THREE.SphereGeometry(0.17, 8, 6), T, { p: [-0.08, 0.32, 0.16], s: [1.5, 1.2, 0.7] }], [new THREE.SphereGeometry(0.17, 8, 6), T, { p: [-0.08, 0.32, -0.16], s: [1.5, 1.2, 0.7] }],
    [new THREE.BoxGeometry(0.4, 0.06, 0.1), T, { p: [0.12, 0.03, 0.14] }], [new THREE.BoxGeometry(0.4, 0.06, 0.1), T, { p: [0.12, 0.03, -0.14] }],
    [new THREE.CylinderGeometry(0.03, 0.1, 0.9, 6), T, { p: [-0.5, 0.3, 0], r: [0, 0, 1.15] }],
  ]);
}
const pileH = d => Math.max(0, N(d) / CITY - 1) * 1.0;    // extra layers of kangaroos (m)
export default makeEpisode({
  title: 'لو الكنغر اتضاعف كل يوم؟',
  hook: 'ده شكل المدينة بعد ٢٠ يوم!',
  end: 20, hookShot: 'AER_LOW', shots: Object.assign({}, SHOTS, { BUN2: { p: [-34, 4, 58], p2: [-32, 4.3, 55], look: [-20, 0.8, 40], fov: 55 } }), sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'BUN', 0, 0, 'النهارده: ٢ كنغر في الجنينة', 'الكنغر بينط حوالي ٨ متر في النطة الواحدة'],
    [8.0, 11.5, 'BUN2', 0, 7, 'كل يوم العدد بيتضاعف…', 'وبيجري لحد ٥٥ كم في الساعة'],
    [11.5, 15.0, 'PARK', 7, 12, 'الجنينة بقت ترامبولين!', 'في أستراليا الكنغر أكتر من الناس!'],
    [15.0, 18.5, 'ROAD', 12, 15, 'الكنغر نزل الشارع.', ''],
    [18.5, 22.0, 'AER_LOW', 15, 18, 'المدينة كلها بتنط.', ''],
    [22.0, 26.0, 'AER_MID', 18, 20, 'مفيش متر فاضي… بقوا طبقات!', ''],
    [26.0, 30.0, 'AER_MID', 20, 20, '٢ مليون كنغر!', ''],
    [30.0, 38.0, 'AER_LOW', 20, 20, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الكنغر',
  stats: d => {
    const s = [];
    s.push(pileH(d) > 0.05 ? 'ارتفاع الكنغر: ' + AR(pileH(d) < 1 ? Math.round(pileH(d) * 100) : Math.round(pileH(d))) + (pileH(d) < 1 ? ' سم' : ' م') : (d < 7 ? 'الحشيش بيخلص' : 'الأرض بتترج من النط'));
    if (d >= 12) s.push('الشبابيك بتتهز');
    if (d >= 15) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'لو تقدر تنط ٨ متر… هتنط فوق إيه؟',
  state: (d, t) => {
    const o = { people: d < 15 ? 1 : 0 };
    if (t >= 4.3 && t < 8.0) { const [x, z] = T0, k = (t - 4.3) / 3.7; o.shot = { p: [x + 4.0 - 0.4 * k, 1.3, z + 4.6 - 0.3 * k], look: [x - 0.3, 0.9, z - 0.2], fov: 55, wob: 0.2 }; o.k = 0; }
    return o;
  },
  init(C) {
    hd = herd(C, { geo: kangaGeo(C), N: 26000, gap: 0.9, cols: [0xffffff, 0xd9c2a8, 0xb8a08a], hop: 0.6, scale: 1, mix: 0.3 }); T0 = [hd.P[0][0], hd.P[0][1]]; hd.im.setColorAt(0, new C.THREE.Color(0xffffff)); hd.P[0][2] = -0.87; hd.P[1][2] = -0.6;
    pile = fill(C, {
      color: 0xffffff, rough: 0.95, amp: 0.15, wl: 0.25, speed: 0.6, mat: { transparent: true, opacity: 0, depthWrite: false },
      tex: () => canvasTex(C, 256, (g, n) => {
        g.fillStyle = '#9a5a2e'; g.fillRect(0, 0, n, n); const R = C.rng(3), cols = ['#c4703a', '#d0844e', '#b8652f', '#c4703a', '#e9c39b'];
        for (let i = 0; i < 380; i++) { const x = R() * n, y = R() * n, a = R() * 6.3; g.fillStyle = cols[i % 5];
          g.beginPath(); g.ellipse(x, y, 9, 6, a, 0, 6.3); g.fill();
          g.beginPath(); g.ellipse(x + Math.cos(a) * 9, y + Math.sin(a) * 9, 5, 5, 0, 0, 6.3); g.fill();
          g.fillStyle = '#1a1a1a'; for (const k of [1]) { g.beginPath(); g.ellipse(x + Math.cos(a) * 14 - Math.sin(a) * k * 2.5, y + Math.sin(a) * 14 + Math.cos(a) * k * 2.5, 4, 1.5, a, 0, 6.3); g.fill(); } }
      }), rep: 420,
    });
  },
  update(C, st) {
    const n = N(st.d), h = pileH(st.d);
    hd.set(Math.min(26000, Math.round(n)), st.t, h);
    pile.set(h + 1.0, st.t);
    pile.mesh.material.opacity = Math.max(0, Math.min(1, (n - CITY * 0.9) / (CITY * 0.5)));
    pile.mesh.material.depthWrite = pile.mesh.material.opacity > 0.9;
  },
});
