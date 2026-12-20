// FS-V «لو الطواويس اتضاعفت كل يوم؟» — 2 peacocks in the park today, twice as many every day.
// Facts: the peacock's train is ~1.7 m long with 100-175 eyespots (Smithsonian National Zoo); its colours are
// structural, made by light reflecting off tiny structures in the feathers, not by pigment (Zi et al., PNAS 2003).
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged, fill, canvasTex } from './mech.js';

let hd, pile, T0 = [-20, 40];
const N = d => 2 * Math.pow(2, d);
const CITY = 150000;                                  // peacocks that fit on the city's ground (fanned)
function peaGeo(C) {                                   // ~1 m peacock with its train fanned out (~1.3 m tall), facing +x
  const { THREE } = C, BL = 0x1565c0, GR = 0x26a85c, BZ = 0xb08d3c, TE = 0x1fb5a8, DB = 0x1a237e, GY = 0x8a8f99;
  const fanAt = (r, a, k) => { const y = 0.55 + r * Math.sin(a), z = r * Math.cos(a); return [-0.2 + 0.004 * k, y, z]; };
  const parts = [
    [new THREE.CircleGeometry(0.78, 28, 0, Math.PI), GR, { p: [-0.2, 0.55, 0], r: [0, Math.PI / 2, 0] }],
    [new THREE.CircleGeometry(0.5, 20, 0, Math.PI), 0x45c977, { p: [-0.196, 0.55, 0], r: [0, Math.PI / 2, 0] }],
    [new THREE.SphereGeometry(0.17, 12, 9), BL, { p: [0, 0.5, 0], s: [1.4, 1, 0.9] }],
    [new THREE.CylinderGeometry(0.045, 0.07, 0.42, 8), BL, { p: [0.17, 0.75, 0], r: [0, 0, -0.45] }],
    [new THREE.SphereGeometry(0.07, 10, 8), BL, { p: [0.26, 0.97, 0] }],
    [new THREE.ConeGeometry(0.025, 0.08, 6), 0xd9b77a, { p: [0.33, 0.95, 0], r: [0, 0, -Math.PI / 2] }],
    [new THREE.SphereGeometry(0.016, 6, 5), 0xffffff, { p: [0.3, 0.99, 0.05] }], [new THREE.SphereGeometry(0.016, 6, 5), 0xffffff, { p: [0.3, 0.99, -0.05] }],
    [new THREE.CylinderGeometry(0.018, 0.015, 0.4, 5), GY, { p: [0.03, 0.2, 0.07] }], [new THREE.CylinderGeometry(0.018, 0.015, 0.4, 5), GY, { p: [0.03, 0.2, -0.07] }],
  ];
  for (const [x0, z0] of [[0.24, 0.03], [0.25, -0.03], [0.26, 0]]) {   // crest
    parts.push([new THREE.CylinderGeometry(0.004, 0.004, 0.09, 4), BL, { p: [x0, 1.07, z0] }]);
    parts.push([new THREE.SphereGeometry(0.014, 6, 5), TE, { p: [x0, 1.12, z0] }]);
  }
  for (const [r, n] of [[0.38, 5], [0.55, 7], [0.71, 9]]) for (let i = 0; i < n; i++) {   // eyespots
    const a = 0.12 + (Math.PI - 0.24) * i / (n - 1);
    parts.push([new THREE.CircleGeometry(0.062, 12), BZ, { p: fanAt(r, a, 2), r: [0, Math.PI / 2, 0] }]);
    parts.push([new THREE.CircleGeometry(0.046, 12), TE, { p: fanAt(r, a, 3), r: [0, Math.PI / 2, 0] }]);
    parts.push([new THREE.CircleGeometry(0.028, 10), DB, { p: fanAt(r, a, 4), r: [0, Math.PI / 2, 0] }]);
  }
  return merged(C, parts);
}
const pileH = d => Math.max(0, N(d) / CITY - 1) * 1.0;    // extra layers of peacocks (m)
export default makeEpisode({
  title: 'لو الطواويس اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ١٨ يوم!',
  end: 18, hookShot: 'AER_LOW', shots: Object.assign({}, SHOTS, { BUN2: { p: [-34, 4, 58], p2: [-32, 4.3, 55], look: [-20, 0.5, 40], fov: 55 } }), sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'BUN', 0, 0, 'النهارده: ٢ طاووس في الجنينة', 'ديل الطاووس طوله حوالي ١.٧ م'],
    [8.0, 11.5, 'BUN2', 0, 7, 'كل يوم العدد بيتضاعف…', 'ألوانه مش صبغة… ده ضوء بينعكس على الريش'],
    [11.5, 15.0, 'PARK', 7, 12, 'الجنينة بقت معرض ألوان!', 'الديل فيه لحد ١٧٥ عين'],
    [15.0, 18.5, 'ROAD', 12, 15, 'الطواويس نزلت الشارع.', ''],
    [18.5, 22.0, 'AER_LOW', 15, 17, 'المدينة كلها أخضر وأزرق.', ''],
    [22.0, 26.0, 'AER_MID', 17, 18, 'مفيش متر فاضي… بقوا طبقات!', ''],
    [26.0, 30.0, 'AER_MID', 18, 18, 'أكتر من نص مليون طاووس!', ''],
    [30.0, 38.0, 'AER_LOW', 18, 18, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الطواويس',
  stats: d => {
    const s = [];
    s.push(pileH(d) > 0.05 ? 'ارتفاع الطواويس: ' + AR(pileH(d) < 1 ? Math.round(pileH(d) * 100) : Math.round(pileH(d))) + (pileH(d) < 1 ? ' سم' : ' م') : (d < 7 ? 'الطواويس فاردة ديلها' : 'الريش في كل حتة'));
    if (d >= 12) s.push('صوتهم عالي جدًا');
    if (d >= 15) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'أحلى لون في الطاووس إيه؟',
  state: (d, t) => {
    const o = { people: d < 15 ? 1 : 0 };
    if (t >= 4.3 && t < 8.0) { const [x, z] = T0, k = (t - 4.3) / 3.7; o.shot = { p: [x + 3.2 - 0.4 * k, 1.2, z + 3.6 - 0.3 * k], look: [x - 0.3, 0.7, z - 0.3], fov: 55, wob: 0.15 }; o.k = 0; }
    return o;
  },
  init(C) {
    hd = herd(C, { geo: peaGeo(C), N: 26000, gap: 1.5, cols: [0xffffff, 0xf2fff6, 0xe9f3ff], hop: 0.03, scale: 1, mix: 0.3 }); T0 = [hd.P[0][0], hd.P[0][1]]; hd.P[0][2] = -0.87; hd.P[1][2] = -0.6;
    pile = fill(C, {
      color: 0xffffff, rough: 0.95, amp: 0.15, wl: 0.25, speed: 0.6, mat: { transparent: true, opacity: 0, depthWrite: false },
      tex: () => canvasTex(C, 256, (g, n) => {
        g.fillStyle = '#1f6a3c'; g.fillRect(0, 0, n, n); const R = C.rng(3);
        for (let i = 0; i < 160; i++) { const x = R() * n, y = R() * n;
          g.fillStyle = '#2fae5f'; g.beginPath(); g.ellipse(x, y, 12, 9, R() * 6.3, 0, 6.3); g.fill();
          g.fillStyle = '#b08d3c'; g.beginPath(); g.arc(x, y, 6, 0, 6.3); g.fill();
          g.fillStyle = '#1fb5a8'; g.beginPath(); g.arc(x, y, 4.5, 0, 6.3); g.fill();
          g.fillStyle = '#1a237e'; g.beginPath(); g.arc(x, y, 2.6, 0, 6.3); g.fill(); }
        for (let i = 0; i < 60; i++) { g.fillStyle = '#1565c0'; g.beginPath(); g.ellipse(R() * n, R() * n, 7, 5, R() * 6.3, 0, 6.3); g.fill(); }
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
