// FS-V «لو الديناصورات رجعت واتضاعفت كل يوم؟» — 2 T. rex in the park today, twice as many every day.
// Facts: "Sue" (Field Museum, Chicago), the most complete T. rex, is 12.3 m long; T. rex lived ~68-66 million years
// ago, closer in time to us than to Stegosaurus (~150 million years ago); its bite is estimated at ~35,000 N or more
// (Bates & Falkingham, Biology Letters 2012), the strongest of any land animal known.
import { makeEpisode, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged } from './mech.js';

let hd;
const NMAX = 4100, N = d => 2 * Math.pow(2, d);
function rexGeo(C) {                                    // ~12 m long, hips ~4 m high at scale 1, facing +x
  const { THREE } = C, G = 0x8d6e4a, D = 0x5d4630, B = 0xf2d49b, W = 0xffffff, K = 0x111111, R = 0xc62828;
  const parts = [
    [new THREE.SphereGeometry(1.6, 14, 10), G, { p: [0, 4.2, 0], s: [1.7, 1.0, 0.85] }],
    [new THREE.SphereGeometry(1.2, 12, 9), B, { p: [0.6, 3.7, 0], s: [1.6, 0.8, 0.7] }],
    [new THREE.ConeGeometry(1.1, 6.5, 10), G, { p: [-5.2, 4.3, 0], r: [0, 0, Math.PI / 2 - 0.08] }],
    [new THREE.CylinderGeometry(0.7, 0.9, 2.0, 10), G, { p: [2.6, 5.2, 0], r: [0, 0, -0.9] }],
    [new THREE.BoxGeometry(2.4, 1.1, 1.1), G, { p: [4.0, 5.9, 0] }],
    [new THREE.BoxGeometry(2.0, 0.45, 0.95), D, { p: [4.1, 5.2, 0], r: [0, 0, -0.12] }],
    [new THREE.BoxGeometry(1.9, 0.12, 0.9), R, { p: [4.1, 5.43, 0], r: [0, 0, -0.06] }],
    [new THREE.SphereGeometry(0.2, 8, 6), W, { p: [3.6, 6.35, 0.5] }], [new THREE.SphereGeometry(0.2, 8, 6), W, { p: [3.6, 6.35, -0.5] }],
    [new THREE.SphereGeometry(0.1, 6, 5), K, { p: [3.72, 6.37, 0.6] }], [new THREE.SphereGeometry(0.1, 6, 5), K, { p: [3.72, 6.37, -0.6] }],
    [new THREE.BoxGeometry(0.35, 0.12, 0.12), G, { p: [2.4, 3.9, 0.75], r: [0, 0, -0.6] }], [new THREE.BoxGeometry(0.35, 0.12, 0.12), G, { p: [2.4, 3.9, -0.75], r: [0, 0, -0.6] }],
  ];
  for (let i = 0; i < 7; i++) parts.push([new THREE.ConeGeometry(0.08, 0.28, 4), W, { p: [3.2 + i * 0.27, 5.62, 0.5], r: [Math.PI, 0, 0] }], [new THREE.ConeGeometry(0.08, 0.28, 4), W, { p: [3.2 + i * 0.27, 5.62, -0.5], r: [Math.PI, 0, 0] }]);
  for (let i = 0; i < 8; i++) parts.push([new THREE.ConeGeometry(0.22, 0.5, 4), D, { p: [-3.5 + i * 0.9, 5.2 - Math.abs(i - 3) * 0.18 + (i > 4 ? 0.3 : 0), 0] }]);
  for (const z of [0.75, -0.75]) {
    parts.push([new THREE.CylinderGeometry(0.75, 0.5, 2.4, 9), G, { p: [-0.3, 3.0, z], r: [0, 0, 0.25] }]);
    parts.push([new THREE.CylinderGeometry(0.38, 0.3, 2.2, 8), G, { p: [-0.25, 1.1, z], r: [0, 0, -0.25] }]);
    parts.push([new THREE.BoxGeometry(1.4, 0.3, 0.7), D, { p: [0.3, 0.15, z] }]);
  }
  return merged(C, parts);
}
export default makeEpisode({
  title: 'لو الديناصورات رجعت واتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ١١ يوم!',
  end: 11, hookShot: 'AER_LOW', sound: 'birds', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { GIR: { p: [-37, 3.5, 66], p2: [-35, 3.7, 63], look: [-20, 4.5, 40], fov: 58 }, GIR2: { p: [-40, 6, 85], p2: [-36, 6.5, 78], look: [-20, 4.0, 40], fov: 55 },
    WIN: { p: [-50, 22, 40], p2: [-45, 21, 36], look: [-18, 4, 4], fov: 55 } }),
  stages: [
    [4.3, 8.0, 'GIR', 0, 0, 'النهارده: ٢ تي ركس في الجنينة', 'أكمل هيكل تي ركس طوله ١٢ متر'],
    [8.0, 11.5, 'GIR2', 0, 3, 'كل يوم العدد بيتضاعف…', 'عضته أقوى عضة لأي حيوان عاش على الأرض'],
    [11.5, 15.0, 'PARK', 3, 6, 'الجنينة بقت حديقة ديناصورات!', 'التي ركس أقرب لينا في الزمن من الستيجوسورس!'],
    [15.0, 18.5, 'WIN', 6, 8, 'الديناصورات نزلت الشارع.', ''],
    [18.5, 22.0, 'AER_LOW', 8, 9.5, 'الأرض بتترج مع كل خطوة.', ''],
    [22.0, 26.0, 'AER_MID', 9.5, 11, 'مفيش شارع فاضي.', ''],
    [26.0, 30.0, 'AER_LOW', 11, 11, 'أكتر من ٤٠٠٠ تي ركس!', 'عاشوا من حوالي ٦٦ مليون سنة'],
    [30.0, 38.0, 'AER_LOW', 11, 11, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الديناصورات',
  stats: d => {
    const s = [d < 3 ? 'الناس بتجري' : 'الشوارع فاضية من الناس'];
    if (d >= 6) s.push('العربيات بقت لعب');
    if (d >= 8) s.push('محدش بينزل الشغل');
    return s;
  },
  ask: 'تختار تستخبى فين؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: d < 3 ? 1 : 0, walkSpeed: 2 }),
  init(C) { hd = herd(C, { geo: rexGeo(C), N: NMAX, gap: 7, cols: [0xffffff], hop: 0.0, scale: 1, mix: 0.25 }); },
  update(C, st) { hd.set(Math.min(NMAX, Math.round(N(st.d))), st.t, 0); },
});
