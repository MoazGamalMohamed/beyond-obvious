// FS-V «لو الكابوريا الحمرا اتضاعفت كل يوم؟» — 2 red crabs in the park today, twice as many every day.
// Facts: on Christmas Island (Australia) ~40 million red crabs march from the forest to the sea each year to breed;
// roads are closed and "crab bridges" are built over them (Parks Australia).
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged, fill, canvasTex } from './mech.js';

let hd, pile, T0 = [-20, 40];
const N = d => 2 * Math.pow(2, d);
const CITY = 270000 * 30;                             // crabs that fit on the city's ground (~30 per m²)
function crabGeo(C) {                                  // ~12 cm wide red crab, facing +x
  const { THREE } = C, R = 0xe0301e, D = 0xa81e12, W = 0xffffff, K = 0x111111;
  const p = [
    [new THREE.SphereGeometry(0.05, 12, 8), R, { p: [0, 0.035, 0], s: [0.9, 0.55, 1.2] }],
    [new THREE.SphereGeometry(0.011, 6, 5), W, { p: [0.035, 0.075, 0.018] }], [new THREE.SphereGeometry(0.011, 6, 5), W, { p: [0.035, 0.075, -0.018] }],
    [new THREE.SphereGeometry(0.006, 5, 4), K, { p: [0.043, 0.077, 0.02] }], [new THREE.SphereGeometry(0.006, 5, 4), K, { p: [0.043, 0.077, -0.02] }],
    [new THREE.CylinderGeometry(0.004, 0.004, 0.03, 4), D, { p: [0.03, 0.06, 0.018] }], [new THREE.CylinderGeometry(0.004, 0.004, 0.03, 4), D, { p: [0.03, 0.06, -0.018] }],
    [new THREE.SphereGeometry(0.02, 8, 6), R, { p: [0.06, 0.04, 0.05], s: [1.3, 0.8, 0.9] }], [new THREE.SphereGeometry(0.02, 8, 6), R, { p: [0.06, 0.04, -0.05], s: [1.3, 0.8, 0.9] }],
  ];
  for (const z of [1, -1]) for (const x of [-0.03, 0, 0.025]) p.push([new THREE.BoxGeometry(0.008, 0.008, 0.06), D, { p: [x, 0.02, z * 0.07], r: [z * 0.6, 0, 0] }]);
  return merged(C, p);
}
const pileH = d => Math.max(0, N(d) / CITY - 1) * 0.08;   // extra layers of crabs (m)
export default makeEpisode({
  title: 'لو الكابوريا الحمرا اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ٢٥ يوم!',
  end: 25, hookShot: 'AER_LOW', shots: Object.assign({}, SHOTS, { BUN2: { p: [-26, 1.8, 50], p2: [-25, 1.9, 48], look: [-20, 0.0, 40], fov: 55 } }), sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'BUN', 0, 0, 'النهارده: ٢ كابوريا في الجنينة', 'في جزيرة الكريسماس حوالي ٤٠ مليون كابوريا حمرا'],
    [8.0, 11.5, 'BUN2', 0, 10, 'كل يوم العدد بيتضاعف…', 'كل سنة بيمشوا من الغابة للبحر عشان يبيضوا'],
    [11.5, 15.0, 'PARK', 10, 15, 'الجنينة بقت حمرا!', 'هناك بيقفلوا الطرق ويبنوا كباري مخصوص للكابوريا'],
    [15.0, 18.5, 'ROAD', 15, 18, 'الكابوريا نزلت الشارع.', ''],
    [18.5, 22.0, 'AER_LOW', 18, 21, 'المدينة كلها سجادة حمرا.', ''],
    [22.0, 26.0, 'AER_MID', 21, 24, 'الكابوريا بقت طبقات فوق بعض!', ''],
    [26.0, 30.0, 'AER_MID', 25, 25, 'أكتر من كابوريا جزيرة الكريسماس!', ''],
    [30.0, 38.0, 'AER_LOW', 25, 25, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الكابوريا',
  stats: d => {
    const s = [];
    s.push(pileH(d) > 0.05 ? 'ارتفاع الكابوريا: ' + AR(pileH(d) < 1 ? Math.round(pileH(d) * 100) : Math.round(pileH(d))) + (pileH(d) < 1 ? ' سم' : ' م') : (d < 10 ? 'الناس بتتفرج' : 'الناس ماشية على طراطيف صوابعها'));
    if (d >= 15) s.push('الطرق مقفولة');
    if (d >= 18) s.push('صوت طقطقة في كل حتة');
    return s;
  },
  ask: 'كنت هتعدي الشارع إزاي؟',
  state: (d, t) => {
    const o = { people: d < 16 ? 1 : 0 };
    if (t >= 4.3 && t < 8.0) { const [x, z] = T0, k = (t - 4.3) / 3.7; o.shot = { p: [x + 0.35 - 0.05 * k, 0.16, z + 0.42 - 0.04 * k], look: [x - 0.05, 0.04, z - 0.03], fov: 55, wob: 0.03 }; o.k = 0; }
    return o;
  },
  init(C) {
    C.camera.near = 0.01; hd = herd(C, { geo: crabGeo(C), N: 30000, gap: 0.18, cols: [0xffffff, 0xffd0c0, 0xffffff], hop: 0.0, scale: 1.4, mix: 0.25 }); T0 = [hd.P[0][0], hd.P[0][1]];
    pile = fill(C, {
      color: 0xffffff, rough: 0.95, amp: 0.15, wl: 0.25, speed: 0.6, mat: { transparent: true, opacity: 0, depthWrite: false },
      tex: () => canvasTex(C, 256, (g, n) => {
        g.fillStyle = '#8a1a10'; g.fillRect(0, 0, n, n); const R = C.rng(3), cols = ['#e0301e', '#ff4a2e', '#c62414', '#e0301e', '#ff5a3c'];
        for (let i = 0; i < 380; i++) { const x = R() * n, y = R() * n, a = R() * 6.3; g.fillStyle = cols[i % 5];
          g.beginPath(); g.ellipse(x, y, 9, 6, a, 0, 6.3); g.fill();
          g.beginPath(); g.ellipse(x + Math.cos(a) * 9, y + Math.sin(a) * 9, 5, 5, 0, 0, 6.3); g.fill();
          g.fillStyle = '#111111'; for (const k of [1]) { g.beginPath(); g.ellipse(x + Math.cos(a) * 14 - Math.sin(a) * k * 2.5, y + Math.sin(a) * 14 + Math.cos(a) * k * 2.5, 4, 1.5, a, 0, 6.3); g.fill(); } }
      }), rep: 420,
    });
  },
  update(C, st) {
    const n = N(st.d), h = pileH(st.d);
    hd.set(Math.min(30000, Math.round(n)), st.t, h);
    pile.set(h + 0.08, st.t);
    pile.mesh.material.opacity = Math.max(0, Math.min(1, (n - CITY * 0.9) / (CITY * 0.5)));
    pile.mesh.material.depthWrite = pile.mesh.material.opacity > 0.9;
  },
});
