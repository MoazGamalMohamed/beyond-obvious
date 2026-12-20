// FS-V «لو القنافد اتضاعفت كل يوم؟» — 2 hedgehogs in the park this evening, twice as many every day.
// Facts (British Hedgehog Preservation Society): an adult hedgehog has about 5,000-7,000 spines; it can travel about
// 1-2 km a night looking for food (beetles, caterpillars, worms); hedgehogs are nocturnal; when scared they roll into
// a tight ball of spines. Shown at dusk, when hedgehogs come out.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged, fill, canvasTex } from './mech.js';

let hd, pile, T0 = [-20, 40];
const N = d => 2 * Math.pow(2, d);
function hogGeo(C) {                                    // hedgehog ~25 cm long, facing +x
  const { THREE } = C, W = 0xffffff, K = 0x1a120c, F = 0xe6cfa8, S = 0x6b5440;
  const spikes = [];
  for (let i = 0; i < 26; i++) { const a = (i % 9) / 9 * Math.PI * 1.1 - 0.15, b = Math.floor(i / 9) / 3 * 2.2 - 1.1 + (i % 2) * 0.2;
    const x = -0.02 + Math.cos(a) * 0.1 * Math.cos(b) - 0.02, y = 0.07 + Math.sin(a) * 0.08, z = Math.sin(b) * 0.09;
    spikes.push([new THREE.ConeGeometry(0.012, 0.06, 4), W, { p: [x - 0.01, y + 0.02, z], r: [z * 4, 0, Math.PI / 2 - a + 0.4] }]); }
  return merged(C, [
    [new THREE.SphereGeometry(0.11, 10, 7, 0, 6.3, 0, 1.75), W, { p: [-0.02, 0.03, 0], s: [1.2, 0.95, 0.95] }],
    [new THREE.SphereGeometry(0.06, 8, 6), F, { p: [0.09, 0.05, 0], s: [1.2, 0.9, 0.9] }],
    [new THREE.ConeGeometry(0.035, 0.07, 6), F, { p: [0.155, 0.045, 0], r: [0, 0, -Math.PI / 2] }],
    [new THREE.SphereGeometry(0.012, 6, 5), K, { p: [0.19, 0.045, 0] }],
    [new THREE.SphereGeometry(0.01, 5, 4), K, { p: [0.13, 0.075, 0.03] }], [new THREE.SphereGeometry(0.01, 5, 4), K, { p: [0.13, 0.075, -0.03] }],
    [new THREE.SphereGeometry(0.015, 5, 4), S, { p: [0.09, 0.1, 0.045] }], [new THREE.SphereGeometry(0.015, 5, 4), S, { p: [0.09, 0.1, -0.045] }],
    ...[[0.06, 0.05], [0.06, -0.05], [-0.07, 0.05], [-0.07, -0.05]].map(([x, z]) => [new THREE.CylinderGeometry(0.012, 0.012, 0.03, 5), F, { p: [x, 0.015, z] }]),
    ...spikes,
  ]);
}
const CITY = 1e9;                                      // never layered here
const pileH = d => Math.max(0, N(d) / CITY - 1) * 0.45;   // extra layers of quokkas (m)
export default makeEpisode({
  title: 'لو القنافد اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ١٤ يوم!',
  end: 14, hookShot: 'HG_ST', shots: Object.assign({}, SHOTS, { LAWN: { p: [12, 7, 76], p2: [6, 6.5, 72], look: [-14, 1, 34], fov: 55 }, BUN2: { p: [-25, 1.6, 46], p2: [-24.4, 1.6, 45], look: [-20, 0.2, 40], fov: 55 },
    HG_ST: { p: [-40, 2.2, 9], p2: [-34, 2.1, 8.5], look: [0, 0.5, 0], fov: 55 } }), sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'BUN', 0, 0, 'النهارده: ٢ قنفد في الجنينة', 'ضهره فيه حوالي ٦ آلاف شوكة!'],
    [8.0, 11.5, 'BUN2', 0, 6, 'كل يوم العدد بيتضاعف…', 'بيمشي حوالي ٢ كيلو كل ليلة يدور على أكل'],
    [11.5, 15.0, 'LAWN', 6, 10, 'الجنينة بقت شوك!', ''],
    [15.0, 18.5, 'ROAD', 10, 13, 'القنافد نزلت الشارع.', ''],
    [18.5, 22.0, 'HG_ST', 13, 14, 'الشارع كله شوك!', ''],
    [22.0, 26.0, 'AER_LOW', 14, 14, '٣٢ ألف قنفد!', 'لما يخاف بيلف نفسه كورة شوك'],
    [26.0, 30.0, 'LAWN', 14, 14, 'والعربيات واقفة مستنية.', ''],
    [30.0, 38.0, 'AER_LOW', 14, 14, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد القنافد',
  stats: d => {
    const s = ['شوك: ' + bigWords(Math.round(N(d) * 6000))];
    if (d >= 10) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'مسكت قنفد قبل كده؟',
  state: (d, t) => {
    const o = { people: d < 13 ? 1 : 0.3 };
    if (t >= 4.3 && t < 8.0) { const [x, z] = T0, k = (t - 4.3) / 3.7; o.shot = { p: [x + 0.75 - 0.08 * k, 0.32, z + 0.6 - 0.06 * k], look: [x - 0.1, 0.25, z - 0.1], fov: 50, wob: 0.015 }; o.k = 0; }
    return o;
  },
  init(C) {
    const { THREE } = C;
    hd = herd(C, { geo: hogGeo(C), N: 16384 * 2, gap: 0.55, cols: [0x8a6a4a, 0x7a5c40, 0x9a7a55, 0x6f5238], hop: 0.0, scale: 1.3, mix: 0.3 });
    T0 = [hd.P[0][0], hd.P[0][1]]; hd.P[0][2] = -0.75; hd.P[1][2] = -0.3; hd.P[1][0] = T0[0] + 0.3; hd.P[1][1] = T0[1] - 0.32;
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
    C.sun.color.set(0xffb070); C.sun.intensity = 1.7; C.hemi.color.set(0xffd2b0); C.hemi.intensity = 0.9;
    const sky = new C.THREE.Color(0xf6b98a); C.scene.fog.color.copy(sky); C.scene.background = sky;
    pile.set(-5, st.t);
    pile.mesh.material.opacity = Math.max(0, Math.min(1, (n - CITY * 0.9) / (CITY * 0.5)));
    pile.mesh.material.depthWrite = pile.mesh.material.opacity > 0.9;
  },
});
