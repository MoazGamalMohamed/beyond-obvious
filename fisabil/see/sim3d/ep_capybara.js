// FS-V «لو الكابيبارا اتضاعفت كل يوم؟» — 2 capybaras in the park today, twice as many every day.
// Facts: the capybara is the largest living rodent, adults ~35-66 kg (Smithsonian's National Zoo); it is semi-aquatic
// and can stay under water for up to ~5 minutes; birds and other animals often sit on capybaras, which tolerate them
// calmly; in Japan, Izu Shaboten Zoo has given its capybaras warm baths with yuzu citrus every winter since 1982.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged, fill, canvasTex } from './mech.js';

let hd, pile, T0 = [-20, 40];
const N = d => 2 * Math.pow(2, d);
function capyGeo(C) {                                  // capybara, ~1.2 m long, ~0.6 m at the shoulder, facing +x
  const { THREE } = C, W = 0xffffff, K = 0x1d1410, D = 0x6b4426;
  return merged(C, [
    [new THREE.SphereGeometry(0.5, 10, 8), W, { p: [0, 0.5, 0], s: [1.1, 0.62, 0.56] }],
    [new THREE.SphereGeometry(0.25, 9, 7), W, { p: [0.6, 0.62, 0], s: [1.15, 1.0, 0.8] }],
    [new THREE.SphereGeometry(0.17, 8, 6), W, { p: [0.84, 0.55, 0], s: [1.0, 1.0, 1.05] }],
    [new THREE.SphereGeometry(0.05, 6, 5), D, { p: [0.99, 0.6, 0], s: [0.6, 0.8, 1.6] }],
    [new THREE.SphereGeometry(0.035, 6, 5), K, { p: [0.72, 0.7, 0.19] }], [new THREE.SphereGeometry(0.035, 6, 5), K, { p: [0.72, 0.7, -0.19] }],
    [new THREE.SphereGeometry(0.06, 6, 5), D, { p: [0.5, 0.82, 0.14], s: [0.7, 1, 0.6] }], [new THREE.SphereGeometry(0.06, 6, 5), D, { p: [0.5, 0.82, -0.14], s: [0.7, 1, 0.6] }],
    ...[[0.32, 0.18], [0.32, -0.18], [-0.34, 0.18], [-0.34, -0.18]].map(([x, z]) => [new THREE.BoxGeometry(0.13, 0.26, 0.13), W, { p: [x, 0.13, z] }]),
    ...[[0.32, 0.18], [0.32, -0.18], [-0.34, 0.18], [-0.34, -0.18]].map(([x, z]) => [new THREE.BoxGeometry(0.15, 0.05, 0.15), K, { p: [x + 0.02, 0.025, z] }]),
  ]);
}
const CITY = 18000;                                    // capybaras that fit on the park + road
const pileH = d => Math.max(0, N(d) / CITY - 1) * 0.6;    // extra layers of capybaras (m)
let yuzu;
export default makeEpisode({
  title: 'لو الكابيبارا اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ١٥ يوم!',
  end: 15, hookShot: 'AER_LOW', shots: Object.assign({}, SHOTS, { LAWN: { p: [12, 7, 76], p2: [6, 6.5, 72], look: [-14, 1, 34], fov: 55 }, BUN2: { p: [-30, 3.2, 52], p2: [-28.5, 3.3, 50], look: [-20, 0.4, 40], fov: 55 } }), sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'BUN', 0, 0, 'النهارده: ٢ كابيبارا في الجنينة', 'أكبر قارض في العالم… ممكن يوصل ٦٠ كيلو'],
    [8.0, 11.5, 'BUN2', 0, 6, 'كل يوم العدد بيتضاعف…', 'بيعرف يفضل تحت المية حوالي ٥ دقايق'],
    [11.5, 15.0, 'LAWN', 6, 10, 'وكلهم هاديين خالص!', 'الطيور بتحب تقعد على ضهره… وهو ولا هنا'],
    [15.0, 18.5, 'ROAD', 10, 13, 'الكابيبارا نزلت الشارع.', ''],
    [18.5, 22.0, 'AER_LOW', 13, 14, 'المدينة كلها كابيبارا!', ''],
    [22.0, 26.0, 'AER_MID', 14, 15, 'مفيش متر فاضي… بقوا طبقات!', ''],
    [26.0, 30.0, 'AER_MID', 15, 15, '٦٥ ألف كابيبارا!', 'في اليابان بياخدوا حمام سخن بفاكهة اليوزو في الشتا'],
    [30.0, 38.0, 'AER_LOW', 15, 15, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الكابيبارا',
  stats: d => {
    const s = [];
    s.push(pileH(d) > 0.05 ? 'ارتفاع الكابيبارا: ' + AR(pileH(d) < 1 ? Math.round(pileH(d) * 100) : Math.round(pileH(d))) + (pileH(d) < 1 ? ' سم' : ' م') : (d < 6 ? 'بياكلوا عشب الجنينة' : 'العشب خلص'));
    if (d >= 10) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'تحب تربي كابيبارا؟',
  state: (d, t) => {
    const o = { people: d < 13 ? 1 : 0 };
    if (t >= 4.3 && t < 8.0) { const [x, z] = T0, k = (t - 4.3) / 3.7; o.shot = { p: [x + 2.6 - 0.3 * k, 1.1, z + 2.7 - 0.3 * k], look: [x - 0.2, 1.0, z - 0.2], fov: 55, wob: 0.08 }; o.k = 0; }
    return o;
  },
  init(C) {
    const { THREE } = C;
    hd = herd(C, { geo: capyGeo(C), N: 18000, gap: 1.5, cols: [0xa8743f, 0x9a6a3a, 0xb8834a, 0x8c5f34], hop: 0.0, scale: 1, mix: 0.3 });
    T0 = [hd.P[0][0], hd.P[0][1]]; hd.P[0][2] = -0.6; hd.P[1][2] = -0.3; hd.P[1][0] = T0[0] - 1.6; hd.P[1][1] = T0[1] - 0.4;
    yuzu = new THREE.Mesh(new THREE.SphereGeometry(0.07, 12, 10), new THREE.MeshStandardMaterial({ color: 0xffb21a, roughness: 0.6 }));
    C.scene.add(yuzu);
    pile = fill(C, {
      color: 0xffffff, rough: 0.95, amp: 0.1, wl: 0.25, speed: 0.6, mat: { transparent: true, opacity: 0, depthWrite: false },
      tex: () => canvasTex(C, 256, (g, n) => {
        g.fillStyle = '#5a3c22'; g.fillRect(0, 0, n, n); const R = C.rng(3);
        for (let i = 0; i < 160; i++) { const x = R() * n, y = R() * n, a = R() * 6.3;
          g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = ['#a8743f', '#9a6a3a', '#b8834a'][i % 3]; g.fillRect(-14, -8, 28, 16);
          g.fillRect(12, -6, 8, 12); g.fillStyle = '#1d1410'; g.fillRect(16, -4, 2, 2); g.fillRect(16, 2, 2, 2); g.restore(); }
      }), rep: 420,
    });
  },
  update(C, st) {
    const n = N(st.d), h = pileH(st.d);
    hd.set(Math.min(18000, Math.round(n)), st.t, h);
    // the first capybara wears a yuzu on its head (heading -0.87 rad around y)
    const a = hd.P[0][2] + 0.3 * Math.sin(st.t * 0.5 + hd.P[0][3] * 7), hx = 0.6;
    yuzu.position.set(hd.P[0][0] + Math.cos(a) * hx, h + 0.93, hd.P[0][1] - Math.sin(a) * hx); yuzu.visible = st.d < 13;
    pile.set(h + 0.6, st.t);
    pile.mesh.material.opacity = Math.max(0, Math.min(1, (n - CITY * 0.9) / (CITY * 0.5)));
    pile.mesh.material.depthWrite = pile.mesh.material.opacity > 0.9;
  },
});
