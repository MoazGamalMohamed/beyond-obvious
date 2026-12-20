// FS-V «لو الورد اتضاعف كل يوم؟» — one tulip in the park today, twice as many every day.
// Facts: in the Dutch "tulip mania" (1637) a single rare bulb could sell for more than ten times a skilled
// worker's yearly wage; Keukenhof garden (Netherlands) plants about 7 million bulbs every year.
import { makeEpisode, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged, fill, canvasTex } from './mech.js';

let hd, stems, carpet, T0 = [-20, 40];
const NMAX = 40000, N = d => Math.pow(2, d);
const CITY = 270000 * 40;                              // tulips that fit on the city's ground (~40 per m²)
function stemGeo(C) {                                  // green stem + two leaves (not tinted)
  const { THREE } = C, G = 0x3c9a3c;
  return merged(C, [
    [new THREE.CylinderGeometry(0.006, 0.008, 0.38, 5), G, { p: [0, 0.19, 0] }],
    [new THREE.SphereGeometry(0.03, 6, 4), G, { p: [0.02, 0.1, 0], s: [0.6, 3.2, 0.25], r: [0, 0, -0.35] }],
    [new THREE.SphereGeometry(0.03, 6, 4), G, { p: [-0.02, 0.12, 0], s: [0.6, 3.0, 0.25], r: [0, 0, 0.35] }],
  ]);
}
function tulipGeo(C) {                                 // the flower cup, white, tinted per instance
  const { THREE } = C, W = 0xffffff;
  return merged(C, [
    [new THREE.CylinderGeometry(0.045, 0.028, 0.08, 7), W, { p: [0, 0.41, 0] }],
    [new THREE.ConeGeometry(0.026, 0.05, 4), W, { p: [0, 0.465, 0.02] }], [new THREE.ConeGeometry(0.026, 0.05, 4), W, { p: [0.02, 0.465, -0.015] }], [new THREE.ConeGeometry(0.026, 0.05, 4), W, { p: [-0.02, 0.465, -0.015] }],
  ]);
}
const PAL = [0xff2e4d, 0xffd60a, 0xff7ab8, 0xff8c1a, 0xb15cff, 0xffffff, 0xe0002b];
export default makeEpisode({
  title: 'لو الورد اتضاعف كل يوم؟',
  hook: 'ده شكل المدينة بعد ٣٠ يوم!',
  end: 30, hookShot: 'AER_LOW', sound: 'birds', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { TUL: { p: [-19.2, 0.32, 41.1], p2: [-19.4, 0.33, 40.9], look: [-20, 0.33, 40], fov: 55 },
    BED: { p: [-17, 1.0, 45], p2: [-17.5, 1.1, 44], look: [-20, 0.2, 40], fov: 55 }, BED2: { p: [-31, 4, 54], p2: [-29, 4.3, 52], look: [-20, 0, 40], fov: 55 } }),
  stages: [
    [4.3, 8.0, 'TUL', 0, 0, 'النهارده: وردة واحدة في الجنينة', 'سنة ١٦٣٧ بصلة توليب واحدة اتباعت بتمن بيت!'],
    [8.0, 11.5, 'BED', 0, 9, 'كل يوم العدد بيتضاعف…', 'حديقة في هولندا بتزرع حوالي ٧ مليون بصلة كل سنة'],
    [11.5, 15.0, 'BED2', 9, 15, 'الجنينة بقت سجادة ألوان!', ''],
    [15.0, 18.5, 'STREET', 15, 18, 'الورد طلع في الشارع.', ''],
    [18.5, 22.0, 'AER_LOW', 18, 22, 'كل متر فيه ورد.', ''],
    [22.0, 26.0, 'AER_MID', 22, 28, 'المدينة بقت حديقة ورد عملاقة!', ''],
    [26.0, 30.0, 'AER_LOW', 28, 30, 'مليار وردة!', ''],
    [30.0, 38.0, 'AER_LOW', 30, 30, 'وكل ده بدأ بوردة واحدة.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الورد',
  stats: d => {
    const s = [d < 12 ? 'النحل فرحان' : 'النحل مش ملاحق'];
    if (d >= 15) s.push('العربيات ماشية على ورد');
    if (d >= 22) s.push('الريحة واصلة كل بيت');
    return s;
  },
  ask: 'أنهي لون ورد بتحبه؟',
  askSub: 'اكتبه في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: (d, t) => {
    const o = { people: d < 16 ? 1 : 0.3 };
    if (t >= 4.3 && t < 8.0) { const [x, z] = T0, k = (t - 4.3) / 3.7;
      o.shot = { p: [x + 0.75 - 0.15 * k, 0.34, z + 0.75 - 0.1 * k], look: [x, 0.36, z], fov: 50, wob: 0.15 }; o.k = 0; }
    return o;
  },
  init(C) {
    hd = herd(C, { geo: tulipGeo(C), N: NMAX, gap: 0.22, cols: PAL, hop: 0, scale: 1, mix: 0.35 }); stems = herd(C, { geo: stemGeo(C), N: NMAX, gap: 0.22, cols: [0xffffff], hop: 0, scale: 1, mix: 0.35 }); T0 = [hd.P[0][0], hd.P[0][1]]; hd.im.setColorAt(0, new C.THREE.Color(0xff2e4d));
    carpet = fill(C, { color: 0xffffff, rough: 0.8, amp: 0.02, wl: 0.3, speed: 0, mat: { transparent: true, opacity: 0, depthWrite: false },
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#2f7d32'; g.fillRect(0, 0, n, n); const R = C.rng(4), cs = ['#ff2e4d', '#ffd60a', '#ff7ab8', '#ff8c1a', '#b15cff', '#ffffff'];
        for (let i = 0; i < 520; i++) { const x = R() * n, y = R() * n; g.fillStyle = cs[i % 6]; g.beginPath(); g.arc(x, y, 6, 0, 6.3); g.fill();
          g.fillStyle = 'rgba(255,255,255,0.35)'; g.beginPath(); g.arc(x - 1.5, y - 1.5, 2, 0, 6.3); g.fill(); } }), rep: 160 });
  },
  update(C, st) {
    const n = N(st.d);
    hd.set(Math.min(NMAX, Math.round(n)), st.t, 0); stems.set(Math.min(NMAX, Math.round(n)), st.t, 0);
    carpet.set(0.42, st.t);
    carpet.mesh.material.opacity = Math.max(0, Math.min(1, (Math.log2(n) - 15) / 3));
    carpet.mesh.material.depthWrite = carpet.mesh.material.opacity > 0.9;
  },
});
