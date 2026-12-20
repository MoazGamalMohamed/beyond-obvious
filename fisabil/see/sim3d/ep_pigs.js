// FS-V «لو الخنازير اتضاعفت كل يوم؟» — 2 pigs in the park today, twice as many every day.
// Facts: pigs learned to steer a cursor with a joystick using their snouts in a video-game task (Croney & Boysen,
// Frontiers in Psychology 2021); pigs have very few working sweat glands, so they cool off in mud; there are roughly
// a billion pigs on Earth (FAO).
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged, fill, canvasTex } from './mech.js';

let hd, pile, T0 = [-20, 40];
const N = d => 2 * Math.pow(2, d);
const CITY = 100000;                                  // pigs that fit on the city's ground
function pigGeo(C) {                                   // pig ~0.8 m tall, facing +x
  const { THREE } = C, P = 0xffb3c1, D = 0xf28aa0, K = 0x1d1d1d;
  return merged(C, [
    [new THREE.SphereGeometry(0.45, 14, 10), P, { p: [0, 0.6, 0], s: [1.5, 1, 1] }],
    [new THREE.SphereGeometry(0.3, 12, 9), P, { p: [0.62, 0.72, 0] }],
    [new THREE.CylinderGeometry(0.13, 0.14, 0.14, 12), D, { p: [0.9, 0.68, 0], r: [0, 0, Math.PI / 2] }],
    [new THREE.SphereGeometry(0.03, 6, 5), K, { p: [0.975, 0.7, 0.05] }], [new THREE.SphereGeometry(0.03, 6, 5), K, { p: [0.975, 0.7, -0.05] }],
    [new THREE.SphereGeometry(0.04, 6, 5), K, { p: [0.84, 0.84, 0.13] }], [new THREE.SphereGeometry(0.04, 6, 5), K, { p: [0.84, 0.84, -0.13] }],
    [new THREE.ConeGeometry(0.1, 0.2, 4), D, { p: [0.55, 1.0, 0.17], r: [0.5, 0, -0.3] }], [new THREE.ConeGeometry(0.1, 0.2, 4), D, { p: [0.55, 1.0, -0.17], r: [-0.5, 0, -0.3] }],
    [new THREE.TorusGeometry(0.06, 0.018, 6, 10), D, { p: [-0.7, 0.75, 0], r: [0, Math.PI / 2, 0] }],
    ...[[0.35, 0.2], [0.35, -0.2], [-0.35, 0.2], [-0.35, -0.2]].map(([x, z]) => [new THREE.CylinderGeometry(0.09, 0.08, 0.3, 8), P, { p: [x, 0.15, z] }]),
  ]);
}
const pileH = d => Math.max(0, N(d) / CITY - 1) * 0.8;    // extra layers of pigs (m)
export default makeEpisode({
  title: 'لو الخنازير اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ١٨ يوم!',
  end: 18, hookShot: 'AER_LOW', shots: Object.assign({}, SHOTS, { BUN2: { p: [-34, 4, 58], p2: [-32, 4.3, 55], look: [-20, 0.5, 40], fov: 55 } }), sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'BUN', 0, 0, 'النهارده: ٢ خنزير في الجنينة', 'الخنزير اتعلم يلعب لعبة فيديو بجويستيك!'],
    [8.0, 11.5, 'BUN2', 0, 6, 'كل يوم العدد بيتضاعف…', 'الخنزير تقريبًا مابيعرقش… عشان كده بيحب الطين'],
    [11.5, 15.0, 'PARK', 6, 11, 'الجنينة بقت وردي!', ''],
    [15.0, 18.5, 'ROAD', 11, 14, 'الخنازير نزلت الشارع.', ''],
    [18.5, 22.0, 'AER_LOW', 14, 16, 'المدينة كلها بتشخر.', ''],
    [22.0, 26.0, 'AER_MID', 16, 18, 'مفيش متر فاضي… بقوا طبقات!', ''],
    [26.0, 30.0, 'AER_MID', 18, 18, 'أكتر من نص مليون خنزير!', ''],
    [30.0, 38.0, 'AER_LOW', 18, 18, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الخنازير',
  stats: d => {
    const s = [];
    s.push(pileH(d) > 0.05 ? 'ارتفاع الخنازير: ' + AR(pileH(d) < 1 ? Math.round(pileH(d) * 100) : Math.round(pileH(d))) + (pileH(d) < 1 ? ' سم' : ' م') : (d < 6 ? 'الخنازير بتدور على طين' : 'الجنينة بقت طين'));
    if (d >= 11) s.push('الدوشة مش بتخلص');
    if (d >= 14) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'تفتكر الخنزير ذكي ولا لأ؟',
  state: (d, t) => {
    const o = { people: d < 15 ? 1 : 0 };
    if (t >= 4.3 && t < 8.0) { const [x, z] = T0, k = (t - 4.3) / 3.7; o.shot = { p: [x + 2.8 - 0.4 * k, 1.1, z + 3.0 - 0.3 * k], look: [x - 0.3, 0.55, z - 0.3], fov: 55, wob: 0.15 }; o.k = 0; }
    return o;
  },
  init(C) {
    hd = herd(C, { geo: pigGeo(C), N: 26000, gap: 1.8, cols: [0xffffff, 0xffffff, 0xffe3e8, 0xe8c4a0], hop: 0.04, scale: 1, mix: 0.3 }); T0 = [hd.P[0][0], hd.P[0][1]]; hd.im.setColorAt(0, new C.THREE.Color(0xffffff)); hd.im.setColorAt(1, new C.THREE.Color(0xffffff)); hd.P[0][2] = -0.87; hd.P[1][2] = -0.6;
    pile = fill(C, {
      color: 0xffffff, rough: 0.95, amp: 0.15, wl: 0.25, speed: 0.6, mat: { transparent: true, opacity: 0, depthWrite: false },
      tex: () => canvasTex(C, 256, (g, n) => {
        g.fillStyle = '#b5707e'; g.fillRect(0, 0, n, n); const R = C.rng(3);
        for (let i = 0; i < 260; i++) { const x = R() * n, y = R() * n, a = R() * 6.3;
          g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = i % 6 ? '#ffb3c1' : '#e8c4a0'; g.beginPath(); g.ellipse(0, 0, 13, 8, 0, 0, 6.3); g.fill();
          g.fillStyle = '#f28aa0'; g.beginPath(); g.arc(14, 0, 3.5, 0, 6.3); g.fill(); g.restore(); }
      }), rep: 420,
    });
  },
  update(C, st) {
    const n = N(st.d), h = pileH(st.d);
    hd.set(Math.min(26000, Math.round(n)), st.t, h);
    pile.set(h + 0.8, st.t);
    pile.mesh.material.opacity = Math.max(0, Math.min(1, (n - CITY * 0.9) / (CITY * 0.5)));
    pile.mesh.material.depthWrite = pile.mesh.material.opacity > 0.9;
  },
});
