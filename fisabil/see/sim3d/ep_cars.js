// FS-V «لو العربيات اتضاعفت كل يوم؟» — one extra car today, twice as many every day.
// Facts: roughly 1.5 billion cars are on the world's roads; an average private car is parked ~95 % of the time
// (RAC Foundation); a parked car needs ~12 m2 of space.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged, fill, canvasTex } from './mech.js';

let hd, pile, T0 = [-20, 40];
const N = d => Math.pow(2, d);
const CITY = 27000;                                    // cars that fit on the city's ground (~10 m2 each)
const pileH = d => Math.max(0, N(d) / CITY - 1) * 1.5;    // extra layers of cars (m)
function carGeo(C) {                                   // ~4.2 m long, white body tinted per instance, facing +x
  const { THREE } = C, W = 0xffffff, G = 0x223344, K = 0x161616, L = 0xfff3b0, R = 0xff3030;
  const p = [
    [new THREE.BoxGeometry(4.2, 0.75, 1.8), W, { p: [0, 0.7, 0] }],
    [new THREE.BoxGeometry(2.2, 0.65, 1.6), W, { p: [-0.25, 1.38, 0] }],
    [new THREE.BoxGeometry(2.25, 0.5, 1.62), G, { p: [-0.25, 1.38, 0] }],
    [new THREE.BoxGeometry(0.05, 0.18, 0.4), L, { p: [2.11, 0.8, 0.6] }], [new THREE.BoxGeometry(0.05, 0.18, 0.4), L, { p: [2.11, 0.8, -0.6] }],
    [new THREE.BoxGeometry(0.05, 0.16, 0.36), R, { p: [-2.11, 0.8, 0.6] }], [new THREE.BoxGeometry(0.05, 0.16, 0.36), R, { p: [-2.11, 0.8, -0.6] }],
  ];
  for (const [x, z] of [[1.35, 0.85], [1.35, -0.85], [-1.35, 0.85], [-1.35, -0.85]]) p.push([new THREE.CylinderGeometry(0.36, 0.36, 0.25, 10), K, { p: [x, 0.36, z], r: [Math.PI / 2, 0, 0] }]);
  return merged(C, p);
}
export default makeEpisode({
  title: 'لو العربيات اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ١٧ يوم!',
  end: 17, hookShot: 'AER_LOW', shots: Object.assign({}, SHOTS, { BUN: { p: [-27, 2.2, 49], p2: [-26, 2.3, 47.5], look: [-20, 0.8, 40], fov: 55 }, BUN2: { p: [-36, 6, 62], p2: [-33, 6.5, 58], look: [-20, 0.5, 40], fov: 55 } }), sound: 'city', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'BUN', 0, 0, 'النهارده: عربية زيادة واحدة', 'في الدنيا حوالي مليار ونص عربية'],
    [8.0, 11.5, 'BUN2', 0, 7, 'كل يوم العدد بيتضاعف…', 'العربية بتقضي حوالي ٩٥٪ من عمرها راكنة!'],
    [11.5, 15.0, 'PARK', 7, 11, 'ركنوا في الجنينة!', ''],
    [15.0, 18.5, 'ROAD', 11, 13.5, 'الشارع بقى جراج.', ''],
    [18.5, 22.0, 'AER_LOW', 13.5, 15, 'مفيش متر فاضي في المدينة.', 'العربية الراكنة محتاجة حوالي ١٢ متر مربع'],
    [22.0, 26.0, 'AER_MID', 15, 17, 'العربيات بقت فوق بعض!', ''],
    [26.0, 30.0, 'AER_MID', 17, 17, 'أكبر زحمة في التاريخ.', ''],
    [30.0, 38.0, 'AER_LOW', 17, 17, 'وكل ده بدأ بعربية واحدة.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد العربيات الزيادة',
  stats: d => {
    const s = [];
    s.push(pileH(d) > 0.05 ? 'ارتفاع العربيات: ' + AR(pileH(d) < 1 ? Math.round(pileH(d) * 100) : Math.round(pileH(d))) + (pileH(d) < 1 ? ' سم' : ' م') : (d < 7 ? 'لسه فيه ركنة' : 'مفيش ركنة خالص'));
    if (d >= 11) s.push('الكلاكسات مش بتسكت');
    if (d >= 13.5) s.push('المشي أسرع من العربية');
    return s;
  },
  ask: 'بتقضي كام ساعة في الزحمة كل يوم؟',
  state: (d, t) => {
    const o = { people: d < 11 ? 1 : 0 };
    if (t >= 4.3 && t < 8.0) { const [x, z] = T0, k = (t - 4.3) / 3.7; o.shot = { p: [x + 5 - k, 2.2, z + 6 - 0.5 * k], look: [x, 0.8, z], fov: 55, wob: 0.3 }; o.k = 0; }
    return o;
  },
  init(C) {
    hd = herd(C, { geo: carGeo(C), N: 26000, gap: 3.4, cols: [0xe53935, 0x1e88e5, 0xfdd835, 0xffffff, 0x43a047, 0x8e24aa, 0xfb8c00, 0x212121], hop: 0, scale: 1, mix: 0.2 }); T0 = [hd.P[0][0], hd.P[0][1]];
    pile = fill(C, {
      color: 0xffffff, rough: 0.95, amp: 0.15, wl: 0.25, speed: 0.6, mat: { transparent: true, opacity: 0, depthWrite: false },
      tex: () => canvasTex(C, 256, (g, n) => {
        g.fillStyle = '#333'; g.fillRect(0, 0, n, n); const R = C.rng(3), cols = ['#e53935', '#1e88e5', '#fdd835', '#ffffff', '#43a047'];
        for (let i = 0; i < 90; i++) { const x = R() * n, y = R() * n, a = (R() < 0.5 ? 0 : 1.57) + (R() - 0.5) * 0.3; g.save(); g.translate(x, y); g.rotate(a);
          g.fillStyle = cols[i % 5]; g.fillRect(-20, -9, 40, 18); g.fillStyle = '#223344'; g.fillRect(-8, -8, 16, 16); g.fillStyle = 'rgba(255,255,255,0.35)'; g.fillRect(-20, -9, 40, 3); g.restore(); }
      }), rep: 120,
    });
  },
  update(C, st) {
    const n = N(st.d), h = pileH(st.d);
    hd.set(Math.min(26000, Math.round(n)), st.t, h);
    pile.set(h + 1.5, st.t);
    pile.mesh.material.opacity = Math.max(0, Math.min(1, (n - CITY * 1.1) / (CITY * 0.8)));
    pile.mesh.material.depthWrite = pile.mesh.material.opacity > 0.9;
  },
});
