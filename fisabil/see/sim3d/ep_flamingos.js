// FS-V «لو البشاروش اتضاعف كل يوم؟» — 2 flamingos in the park today, twice as many every day.
// Facts: flamingos are born grey; the pink comes from carotenoid pigments in the algae and shrimp they eat; they often
// rest on one leg; over a million lesser flamingos can gather on East African lakes such as Nakuru and Bogoria.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged, fill, canvasTex } from './mech.js';

let hd, pile;
const N = d => 2 * Math.pow(2, d);
const CITY = 270000 * 3;                               // flamingos that fit on the city's ground
const pileH = d => Math.max(0, N(d) / CITY - 1) * 0.6;  // extra layers of flamingos (m)
function flamingoGeo(C) {                              // ~1.2 m tall, standing on one leg, facing +x
  const { THREE } = C, P = 0xff7aa8, D = 0xe8558a, K = 0x1a1a1a, W = 0xffffff, Y = 0xffe08a;
  return merged(C, [
    [new THREE.SphereGeometry(0.2, 12, 9), P, { p: [0, 0.85, 0], s: [1.5, 0.85, 0.85] }],
    [new THREE.ConeGeometry(0.12, 0.3, 6), D, { p: [-0.33, 0.9, 0], r: [0, 0, 1.9] }],
    [new THREE.CylinderGeometry(0.03, 0.035, 0.5, 6), P, { p: [0.2, 1.1, 0], r: [0, 0, -0.35] }],
    [new THREE.CylinderGeometry(0.03, 0.03, 0.22, 6), P, { p: [0.24, 1.42, 0], r: [0, 0, 0.5] }],
    [new THREE.SphereGeometry(0.065, 8, 6), P, { p: [0.18, 1.55, 0] }],
    [new THREE.CylinderGeometry(0.025, 0.012, 0.14, 6), W, { p: [0.27, 1.51, 0], r: [0, 0, 1.0] }],
    [new THREE.CylinderGeometry(0.012, 0.004, 0.06, 6), K, { p: [0.32, 1.46, 0], r: [0, 0, 1.6] }],
    [new THREE.SphereGeometry(0.016, 6, 5), Y, { p: [0.2, 1.58, 0.05] }], [new THREE.SphereGeometry(0.016, 6, 5), Y, { p: [0.2, 1.58, -0.05] }],
    [new THREE.SphereGeometry(0.008, 5, 4), K, { p: [0.21, 1.585, 0.06] }], [new THREE.SphereGeometry(0.008, 5, 4), K, { p: [0.21, 1.585, -0.06] }],
    [new THREE.CylinderGeometry(0.014, 0.014, 0.72, 5), D, { p: [0.0, 0.36, 0.04] }],
    [new THREE.CylinderGeometry(0.014, 0.014, 0.3, 5), D, { p: [0.0, 0.62, -0.05], r: [0, 0, 1.2] }],
    [new THREE.BoxGeometry(0.1, 0.012, 0.06), D, { p: [0.03, 0.006, 0.04] }],
  ]);
}
export default makeEpisode({
  title: 'لو البشاروش اتضاعف كل يوم؟',
  hook: 'ده شكل المدينة بعد ٢٢ يوم!',
  end: 22, hookShot: 'AER_LOW',
  shots: Object.assign({}, SHOTS, { PEN: { p: [-16, 1.6, 46.5], p2: [-15.5, 1.6, 45.5], look: [-20, 1.0, 41], fov: 55 } }),
  sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'PEN', 0, 0, 'النهارده: ٢ بشاروش في الجنينة', 'البشاروش بيتولد رمادي… واللون الوردي جاي من أكله!'],
    [8.0, 11.5, 'PEN', 0, 6, 'كل يوم العدد بيتضاعف…', 'وبيرتاح وهو واقف على رجل واحدة'],
    [11.5, 15.0, 'PARK', 6, 11, 'الجنينة بقت بمبي!', ''],
    [15.0, 18.5, 'ROAD', 11, 15, 'البشاروش نزل الشارع.', ''],
    [18.5, 22.0, 'AER_LOW', 15, 19, 'المدينة كلها وردي.', 'على بحيرات في أفريقيا بيتجمع أكتر من مليون بشاروش'],
    [22.0, 26.0, 'AER_MID', 19, 22, 'مفيش متر فاضي… بقوا طبقات!', ''],
    [26.0, 30.0, 'AER_MID', 22, 22, '٨ مليون بشاروش!', ''],
    [30.0, 38.0, 'AER_LOW', 22, 22, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد البشاروش',
  stats: d => {
    const s = [];
    s.push(pileH(d) > 0.05 ? 'ارتفاع البشاروش: ' + AR(pileH(d) < 1 ? Math.round(pileH(d) * 100) : Math.round(pileH(d))) + (pileH(d) < 1 ? ' سم' : ' م') : 'الجمبري بيخلص');
    if (d >= 11) s.push('كل الصور بقت بمبي');
    if (d >= 15) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'لو أكلك غيّر لونك… كنت هتبقى لونك إيه؟',
  state: d => ({ people: d < 12 ? 1 : 0 }),
  init(C) {
    hd = herd(C, { geo: flamingoGeo(C), N: 26000, gap: 0.7, cols: [0xffffff, 0xffd6e4, 0xffffff], hop: 0.0, scale: 1, mix: 0.3 });
    pile = fill(C, {
      color: 0xffffff, rough: 0.8, amp: 0.3, wl: 0.6, speed: 0.4, mat: { transparent: true, opacity: 0, depthWrite: false },
      tex: () => canvasTex(C, 256, (g, n) => {
        g.fillStyle = '#e8558a'; g.fillRect(0, 0, n, n); const R = C.rng(4);
        for (let i = 0; i < 260; i++) { const x = R() * n, y = R() * n;
          g.fillStyle = '#ff8fb6'; g.beginPath(); g.ellipse(x, y, 12, 8, 0.5, 0, 6.3); g.fill(); g.fillStyle = '#ffb3cc'; g.beginPath(); g.arc(x + 8, y - 7, 3.5, 0, 6.3); g.fill();
          g.fillStyle = '#1a1a1a'; g.beginPath(); g.arc(x + 11, y - 7, 1.4, 0, 6.3); g.fill();
          }
      }), rep: 70,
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
