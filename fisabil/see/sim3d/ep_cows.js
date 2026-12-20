// FS-V «لو البقر اتضاعف كل يوم؟» — 2 cows in the park today, twice as many every day.
// Facts: there are ~1.5 billion cattle on Earth (FAO); a milking cow can drink ~100 L of water a day or more (US
// extension services); a cow's stomach has four compartments; cows show lower stress when paired with a preferred
// companion (K. McLennan, University of Northampton, 2013).
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged, fill, canvasTex } from './mech.js';

let hd, pile, T0 = [-20, 40];
const N = d => 2 * Math.pow(2, d);
const CITY = 50000;                                   // cows that fit on the city's ground
function cowGeo(C) {                                   // Holstein-like cow, ~1.45 m at the shoulder, facing +x
  const { THREE } = C, W = 0xffffff, K = 0x1d1d1d, P = 0xf2a7b5, H = 0xe8dcc0;
  return merged(C, [
    [new THREE.BoxGeometry(1.7, 0.75, 0.75), W, { p: [0, 1.0, 0] }],
    [new THREE.BoxGeometry(0.55, 0.45, 0.78), K, { p: [-0.35, 1.15, 0] }], [new THREE.BoxGeometry(0.45, 0.4, 0.78), K, { p: [0.45, 0.92, 0] }],
    [new THREE.BoxGeometry(0.5, 0.45, 0.42), W, { p: [1.05, 1.22, 0] }], [new THREE.BoxGeometry(0.22, 0.3, 0.44), P, { p: [1.32, 1.12, 0] }],
    [new THREE.BoxGeometry(0.25, 0.22, 0.43), K, { p: [1.0, 1.36, 0] }],
    [new THREE.SphereGeometry(0.035, 6, 5), K, { p: [1.25, 1.33, 0.18] }], [new THREE.SphereGeometry(0.035, 6, 5), K, { p: [1.25, 1.33, -0.18] }],
    [new THREE.ConeGeometry(0.04, 0.16, 5), H, { p: [0.98, 1.52, 0.16], r: [0.4, 0, 0] }], [new THREE.ConeGeometry(0.04, 0.16, 5), H, { p: [0.98, 1.52, -0.16], r: [-0.4, 0, 0] }],
    [new THREE.BoxGeometry(0.08, 0.14, 0.2), K, { p: [0.92, 1.36, 0.27], r: [0.5, 0, 0] }], [new THREE.BoxGeometry(0.08, 0.14, 0.2), K, { p: [0.92, 1.36, -0.27], r: [-0.5, 0, 0] }],
    [new THREE.SphereGeometry(0.14, 8, 6), P, { p: [-0.45, 0.58, 0], s: [1, 0.7, 1] }],
    [new THREE.CylinderGeometry(0.025, 0.02, 0.7, 5), W, { p: [-0.88, 0.85, 0], r: [0, 0, 0.15] }], [new THREE.SphereGeometry(0.06, 6, 5), K, { p: [-0.93, 0.5, 0] }],
    ...[[0.6, 0.25], [0.6, -0.25], [-0.6, 0.25], [-0.6, -0.25]].map(([x, z]) => [new THREE.BoxGeometry(0.16, 0.65, 0.16), W, { p: [x, 0.33, z] }]),
    ...[[0.6, 0.25], [0.6, -0.25], [-0.6, 0.25], [-0.6, -0.25]].map(([x, z]) => [new THREE.BoxGeometry(0.17, 0.1, 0.17), K, { p: [x, 0.05, z] }]),
  ]);
}
const pileH = d => Math.max(0, N(d) / CITY - 1) * 1.4;    // extra layers of cows (m)
export default makeEpisode({
  title: 'لو البقر اتضاعف كل يوم؟',
  hook: 'ده شكل المدينة بعد ١٧ يوم!',
  end: 17, hookShot: 'AER_LOW', shots: Object.assign({}, SHOTS, { BUN2: { p: [-34, 4, 58], p2: [-32, 4.3, 55], look: [-20, 0.5, 40], fov: 55 } }), sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'BUN', 0, 0, 'النهارده: بقرتين في الجنينة', 'البقرة بتهدى لما تكون جنب صاحبتها المفضلة'],
    [8.0, 11.5, 'BUN2', 0, 6, 'كل يوم العدد بيتضاعف…', 'البقرة الحلوب بتشرب حوالي ١٠٠ لتر مية في اليوم'],
    [11.5, 15.0, 'PARK', 6, 10, 'الجنينة بقت مزرعة!', 'معدة البقرة فيها ٤ أجزاء'],
    [15.0, 18.5, 'ROAD', 10, 13, 'البقر نزل الشارع.', ''],
    [18.5, 22.0, 'AER_LOW', 13, 15, 'المدينة كلها بتقول مووو.', ''],
    [22.0, 26.0, 'AER_MID', 15, 17, 'مفيش متر فاضي… بقوا طبقات!', ''],
    [26.0, 30.0, 'AER_MID', 17, 17, 'ربع مليون بقرة!', 'في العالم كله فيه حوالي مليار ونص بقرة'],
    [30.0, 38.0, 'AER_LOW', 17, 17, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد البقر',
  stats: d => {
    const s = [];
    s.push(pileH(d) > 0.05 ? 'ارتفاع البقر: ' + AR(pileH(d) < 1 ? Math.round(pileH(d) * 100) : Math.round(pileH(d))) + (pileH(d) < 1 ? ' سم' : ' م') : (d < 6 ? 'البقر بياكل عشب' : 'العشب خلص'));
    if (d >= 10) s.push('لبن كتير جدًا');
    if (d >= 13) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'لبن ولا جبنة؟',
  state: (d, t) => {
    const o = { people: d < 15 ? 1 : 0 };
    if (t >= 4.3 && t < 8.0) { const [x, z] = T0, k = (t - 4.3) / 3.7; o.shot = { p: [x + 4.6 - 0.5 * k, 1.7, z + 4.8 - 0.4 * k], look: [x - 0.4, 0.9, z - 0.4], fov: 55, wob: 0.15 }; o.k = 0; }
    return o;
  },
  init(C) {
    hd = herd(C, { geo: cowGeo(C), N: 26000, gap: 2.6, cols: [0xffffff, 0xffffff, 0xf3e3c8, 0xd9a066], hop: 0.0, scale: 1, mix: 0.3 }); T0 = [hd.P[0][0], hd.P[0][1]]; hd.im.setColorAt(0, new C.THREE.Color(0xffffff)); hd.im.setColorAt(1, new C.THREE.Color(0xd9a066)); hd.P[0][2] = -0.87; hd.P[1][2] = -0.6;
    pile = fill(C, {
      color: 0xffffff, rough: 0.95, amp: 0.15, wl: 0.25, speed: 0.6, mat: { transparent: true, opacity: 0, depthWrite: false },
      tex: () => canvasTex(C, 256, (g, n) => {
        g.fillStyle = '#4a4036'; g.fillRect(0, 0, n, n); const R = C.rng(3);
        for (let i = 0; i < 220; i++) { const x = R() * n, y = R() * n, a = R() * 6.3;
          g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = i % 5 ? '#ffffff' : '#d9a066'; g.fillRect(-12, -6, 24, 12);
          g.fillStyle = '#1d1d1d'; g.fillRect(-7, -6, 6, 12); g.fillRect(3, -3, 5, 7); g.fillStyle = '#f2a7b5'; g.fillRect(12, -3, 4, 6); g.restore(); }
      }), rep: 420,
    });
  },
  update(C, st) {
    const n = N(st.d), h = pileH(st.d);
    hd.set(Math.min(26000, Math.round(n)), st.t, h);
    pile.set(h + 1.4, st.t);
    pile.mesh.material.opacity = Math.max(0, Math.min(1, (n - CITY * 0.9) / (CITY * 0.5)));
    pile.mesh.material.depthWrite = pile.mesh.material.opacity > 0.9;
  },
});
