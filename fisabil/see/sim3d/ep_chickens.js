// FS-V «لو الفراخ اتضاعفت كل يوم؟» — one hen in the park today, twice as many every day.
// Facts: there are about 26 billion chickens on Earth, about 3 for every person (FAO); a laying hen can lay about
// 300 eggs a year; birds are living dinosaurs, and T. rex protein is closer to chicken than to lizards (Science 2007/2008).
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged, fill, canvasTex } from './mech.js';

let hd, pile;
const N = d => Math.pow(2, d);
const CITY = 270000 * 10;                             // hens that fit on the ground of the city (10 per m²)
function henGeo(C) {                                   // ~40 cm tall, facing +x
  const { THREE } = C, W = 0xffffff, R = 0xe53935, O = 0xffa000, K = 0x111111;
  return merged(C, [
    [new THREE.SphereGeometry(0.13, 10, 8), W, { p: [0, 0.2, 0], s: [1.25, 1, 0.95] }],
    [new THREE.SphereGeometry(0.08, 10, 8), W, { p: [0.14, 0.33, 0] }],
    [new THREE.ConeGeometry(0.09, 0.16, 6), W, { p: [-0.15, 0.27, 0], r: [0, 0, 0.9] }],
    [new THREE.BoxGeometry(0.06, 0.05, 0.015), R, { p: [0.14, 0.42, 0] }], [new THREE.BoxGeometry(0.03, 0.04, 0.012), R, { p: [0.2, 0.28, 0] }],
    [new THREE.ConeGeometry(0.022, 0.05, 4), O, { p: [0.23, 0.33, 0], r: [0, 0, -Math.PI / 2] }],
    [new THREE.SphereGeometry(0.014, 6, 5), K, { p: [0.19, 0.35, 0.045] }], [new THREE.SphereGeometry(0.014, 6, 5), K, { p: [0.19, 0.35, -0.045] }],
    [new THREE.CylinderGeometry(0.008, 0.008, 0.1, 4), O, { p: [0, 0.05, 0.04] }], [new THREE.CylinderGeometry(0.008, 0.008, 0.1, 4), O, { p: [0, 0.05, -0.04] }],
  ]);
}
const pileH = d => Math.max(0, N(d) / CITY - 1) * 0.4;    // extra layers of chickens (m)
export default makeEpisode({
  title: 'لو الفراخ اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ٢٤ يوم!',
  end: 24, hookShot: 'AER_LOW', shots: Object.assign({}, SHOTS, { BUN: { p: [-18.6, 0.5, 41.8], p2: [-18.8, 0.5, 41.4], look: [-20, 0.3, 40], fov: 55 }, BUN2: { p: [-14, 1.4, 52], p2: [-12, 1.3, 50], look: [-20, 0.2, 42], fov: 55 } }), sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'BUN', 0, 0, 'النهارده: فرخة واحدة في الجنينة', 'في الدنيا حوالي ٢٦ مليار فرخة… ٣ لكل واحد فينا'],
    [8.0, 11.5, 'BUN2', 0, 9, 'كل يوم العدد بيتضاعف…', 'الفرخة ممكن تبيض حوالي ٣٠٠ بيضة في السنة'],
    [11.5, 15.0, 'PARK', 9, 14, 'الجنينة بقت مزرعة!', 'الفراخ أقرب قرايب الديناصورات اللي عايشين!'],
    [15.0, 18.5, 'ROAD', 14, 17, 'الفراخ نزلت الشارع.', ''],
    [18.5, 22.0, 'AER_LOW', 17, 20, 'مفيش متر فاضي في المدينة.', ''],
    [22.0, 26.0, 'AER_MID', 20, 24, 'الفراخ بقت طبقات فوق بعض!', ''],
    [26.0, 30.0, 'AER_MID', 24, 24, 'جبل فراخ بيغطي العمارات.', ''],
    [30.0, 38.0, 'AER_LOW', 24, 24, 'وكل ده بدأ بفرخة واحدة.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الفراخ',
  stats: d => {
    const s = [];
    s.push(pileH(d) > 0.05 ? 'ارتفاع الفراخ: ' + AR(pileH(d) < 1 ? Math.round(pileH(d) * 100) : Math.round(pileH(d))) + (pileH(d) < 1 ? ' سم' : ' م') : (d < 9 ? 'بيض كتير على الفطار' : 'البيض مالي البيوت'));
    if (d >= 14) s.push('الديوك صاحية طول الليل');
    if (d >= 17) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'البيضة الأول ولا الفرخة؟',
  state: d => ({ people: d < 15 ? 1 : 0 }),
  init(C) {
    hd = herd(C, { geo: henGeo(C), N: 30000, gap: 0.5, cols: [0xffffff, 0xffffff, 0xd9a066, 0xb5651d, 0x8d5524], hop: 0.06, scale: 1, mix: 0.3 });
    pile = fill(C, {
      color: 0xffffff, rough: 0.95, amp: 0.15, wl: 0.25, speed: 0.6, mat: { transparent: true, opacity: 0, depthWrite: false },
      tex: () => canvasTex(C, 256, (g, n) => {
        g.fillStyle = '#c9b18f'; g.fillRect(0, 0, n, n); const R = C.rng(3), cols = ['#ffffff', '#ffffff', '#d9a066', '#b5651d', '#f5ecd9'];
        for (let i = 0; i < 380; i++) { const x = R() * n, y = R() * n, a = R() * 6.3; g.fillStyle = cols[i % 5];
          g.beginPath(); g.ellipse(x, y, 9, 6, a, 0, 6.3); g.fill();
          g.beginPath(); g.ellipse(x + Math.cos(a) * 9, y + Math.sin(a) * 9, 5, 5, 0, 0, 6.3); g.fill();
          g.fillStyle = '#e53935'; for (const k of [1]) { g.beginPath(); g.ellipse(x + Math.cos(a) * 14 - Math.sin(a) * k * 2.5, y + Math.sin(a) * 14 + Math.cos(a) * k * 2.5, 4, 1.5, a, 0, 6.3); g.fill(); } }
      }), rep: 420,
    });
  },
  update(C, st) {
    const n = N(st.d), h = pileH(st.d);
    hd.set(Math.min(30000, Math.round(n)), st.t, h);
    pile.set(h + 0.45, st.t);
    pile.mesh.material.opacity = Math.max(0, Math.min(1, (n - 30000 * 4) / (CITY * 0.8)));
    pile.mesh.material.depthWrite = pile.mesh.material.opacity > 0.9;
  },
});
