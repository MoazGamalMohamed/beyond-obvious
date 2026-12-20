// FS-V «لو الكلاب اتضاعفت كل يوم؟» — 2 dogs in the park today, twice as many every day.
// Facts: there are an estimated ~700-900 million dogs on Earth; a dog's nose has up to ~300 million smell receptors
// against ~6 million in ours; average dogs can learn ~165 words (Stanley Coren).
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged, fill, canvasTex } from './mech.js';

let hd, pile, T0 = [-20, 40];
const N = d => 2 * Math.pow(2, d);
const CITY = 270000 * 2;                              // dogs that fit on the city's ground
function dogGeo(C) {                                   // ~55 cm at the shoulder, white body tinted per instance, facing +x
  const { THREE } = C, W = 0xffffff, K = 0x1a1a1a, P = 0xff6b8a, E = 0xffffff;
  return merged(C, [
    [new THREE.SphereGeometry(0.2, 12, 9), W, { p: [0, 0.45, 0], s: [1.6, 0.85, 0.8] }],
    [new THREE.SphereGeometry(0.15, 12, 9), W, { p: [0.33, 0.66, 0] }],
    [new THREE.SphereGeometry(0.08, 10, 8), W, { p: [0.46, 0.62, 0], s: [1.3, 0.8, 0.9] }],
    [new THREE.SphereGeometry(0.035, 6, 5), K, { p: [0.56, 0.65, 0] }],
    [new THREE.SphereGeometry(0.075, 8, 6), 0xcfcfcf, { p: [0.28, 0.72, 0.15], s: [0.6, 1.4, 0.4], r: [0.3, 0, 0] }], [new THREE.SphereGeometry(0.075, 8, 6), 0xcfcfcf, { p: [0.28, 0.72, -0.15], s: [0.6, 1.4, 0.4], r: [-0.3, 0, 0] }],
    [new THREE.SphereGeometry(0.03, 6, 5), E, { p: [0.44, 0.72, 0.07] }], [new THREE.SphereGeometry(0.03, 6, 5), E, { p: [0.44, 0.72, -0.07] }],
    [new THREE.SphereGeometry(0.017, 5, 4), K, { p: [0.465, 0.725, 0.075] }], [new THREE.SphereGeometry(0.017, 5, 4), K, { p: [0.465, 0.725, -0.075] }],
    [new THREE.BoxGeometry(0.05, 0.08, 0.04), P, { p: [0.5, 0.53, 0], r: [0, 0, 0.3] }],
    [new THREE.CylinderGeometry(0.03, 0.02, 0.28, 6), W, { p: [-0.36, 0.6, 0], r: [0, 0, 0.8] }],
    [new THREE.CylinderGeometry(0.05, 0.045, 0.35, 6), W, { p: [0.2, 0.18, 0.12] }], [new THREE.CylinderGeometry(0.05, 0.045, 0.35, 6), W, { p: [0.2, 0.18, -0.12] }],
    [new THREE.CylinderGeometry(0.05, 0.045, 0.35, 6), W, { p: [-0.2, 0.18, 0.12] }], [new THREE.CylinderGeometry(0.05, 0.045, 0.35, 6), W, { p: [-0.2, 0.18, -0.12] }],
  ]);
}
const pileH = d => Math.max(0, N(d) / CITY - 1) * 0.6;    // extra layers of dogs (m)
export default makeEpisode({
  title: 'لو الكلاب اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ٢٠ يوم!',
  end: 20, hookShot: 'AER_LOW', shots: Object.assign({}, SHOTS, { BUN2: { p: [-34, 4, 58], p2: [-32, 4.3, 55], look: [-20, 0.5, 40], fov: 55 } }), sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'BUN', 0, 0, 'النهارده: ٢ كلب في الجنينة', 'أنف الكلب: ٣٠٠ مليون حساس شم… احنا ٦ مليون بس'],
    [8.0, 11.5, 'BUN2', 0, 7, 'كل يوم العدد بيتضاعف…', 'الكلب ممكن يفهم حوالي ١٦٥ كلمة'],
    [11.5, 15.0, 'PARK', 7, 12, 'الجنينة بقت حديقة كلاب!', ''],
    [15.0, 18.5, 'ROAD', 12, 15, 'الكلاب نزلت الشارع.', ''],
    [18.5, 22.0, 'AER_LOW', 15, 18, 'المدينة كلها بتهوهو.', ''],
    [22.0, 26.0, 'AER_MID', 18, 20, 'مفيش متر فاضي… بقوا طبقات!', ''],
    [26.0, 30.0, 'AER_MID', 20, 20, '٢ مليون كلب!', ''],
    [30.0, 38.0, 'AER_LOW', 20, 20, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الكلاب',
  stats: d => {
    const s = [];
    s.push(pileH(d) > 0.05 ? 'ارتفاع الكلاب: ' + AR(pileH(d) < 1 ? Math.round(pileH(d) * 100) : Math.round(pileH(d))) + (pileH(d) < 1 ? ' سم' : ' م') : (d < 7 ? 'الكلاب بتلعب' : 'كل القطط هربت'));
    if (d >= 12) s.push('النباح مش بيسكت');
    if (d >= 15) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'عندك كلب؟ اسمه إيه؟',
  state: (d, t) => {
    const o = { people: d < 15 ? 1 : 0 };
    if (t >= 4.3 && t < 8.0) { const [x, z] = T0, k = (t - 4.3) / 3.7; o.shot = { p: [x + 2.0 - 0.3 * k, 0.8, z + 2.4 - 0.2 * k], look: [x - 0.3, 0.45, z - 0.3], fov: 55, wob: 0.15 }; o.k = 0; }
    return o;
  },
  init(C) {
    hd = herd(C, { geo: dogGeo(C), N: 26000, gap: 0.8, cols: [0xffffff, 0xd9a066, 0x8d5524, 0x333333, 0xf0d9b5, 0xb5651d], hop: 0.08, scale: 1, mix: 0.3 }); T0 = [hd.P[0][0], hd.P[0][1]]; hd.im.setColorAt(0, new C.THREE.Color(0xd9a066)); hd.im.setColorAt(1, new C.THREE.Color(0xffffff)); hd.P[0][2] = -0.87; hd.P[1][2] = -0.6;
    pile = fill(C, {
      color: 0xffffff, rough: 0.95, amp: 0.15, wl: 0.25, speed: 0.6, mat: { transparent: true, opacity: 0, depthWrite: false },
      tex: () => canvasTex(C, 256, (g, n) => {
        g.fillStyle = '#7a5a40'; g.fillRect(0, 0, n, n); const R = C.rng(3), cols = ['#ffffff', '#d9a066', '#8d5524', '#333333', '#f0d9b5'];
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
    pile.set(h + 0.6, st.t);
    pile.mesh.material.opacity = Math.max(0, Math.min(1, (n - CITY * 0.9) / (CITY * 0.5)));
    pile.mesh.material.depthWrite = pile.mesh.material.opacity > 0.9;
  },
});
