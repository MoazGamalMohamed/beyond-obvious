// FS-V «لو البطاريق اتضاعفت كل يوم؟» — 2 emperor penguins in the park today, twice as many every day.
// Facts: emperor penguin ~1.1 m tall, the tallest penguin; in winter huddles they pack up to ~20 birds per m²
// (Gilbert et al., Physiol. Behav. 2006); African penguins live on warm beaches (Boulders Beach, South Africa).
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged, fill, canvasTex } from './mech.js';

let hd, pile;
const N = d => 2 * Math.pow(2, d);
const CITY = 270000 * 20;                              // penguins that fit on the city's ground in a tight huddle
const pileH = d => Math.max(0, N(d) / CITY - 1) * 1.1;  // extra layers of penguins (m)
function penguinGeo(C) {                               // ~1.1 m tall at scale 1, facing +x
  const { THREE } = C, K = 0x1b1e26, W = 0xf6f4ee, O = 0xff8a1f, Y = 0xffc83a, E = 0x111111;
  return merged(C, [
    [new THREE.SphereGeometry(0.28, 12, 10), K, { p: [0, 0.45, 0], s: [1, 1.6, 0.95] }],
    [new THREE.SphereGeometry(0.23, 12, 10), W, { p: [0.12, 0.42, 0], s: [0.9, 1.5, 0.85] }],
    [new THREE.SphereGeometry(0.16, 12, 10), K, { p: [0.03, 0.97, 0] }],
    [new THREE.SphereGeometry(0.06, 8, 6), Y, { p: [0.07, 0.86, 0.12], s: [1, 1.4, 0.6] }],
    [new THREE.SphereGeometry(0.06, 8, 6), Y, { p: [0.07, 0.86, -0.12], s: [1, 1.4, 0.6] }],
    [new THREE.ConeGeometry(0.035, 0.16, 6), O, { p: [0.21, 0.95, 0], r: [0, 0, -Math.PI / 2 - 0.2] }],
    [new THREE.SphereGeometry(0.03, 6, 5), W, { p: [0.14, 1.02, 0.07] }], [new THREE.SphereGeometry(0.03, 6, 5), W, { p: [0.14, 1.02, -0.07] }],
    [new THREE.SphereGeometry(0.016, 6, 5), E, { p: [0.165, 1.025, 0.075] }], [new THREE.SphereGeometry(0.016, 6, 5), E, { p: [0.165, 1.025, -0.075] }],
    [new THREE.BoxGeometry(0.1, 0.42, 0.04), K, { p: [-0.02, 0.5, 0.26], r: [0.25, 0, 0] }],
    [new THREE.BoxGeometry(0.1, 0.42, 0.04), K, { p: [-0.02, 0.5, -0.26], r: [-0.25, 0, 0] }],
    [new THREE.BoxGeometry(0.14, 0.03, 0.08), O, { p: [0.06, 0.015, 0.08] }], [new THREE.BoxGeometry(0.14, 0.03, 0.08), O, { p: [0.06, 0.015, -0.08] }],
  ]);
}
export default makeEpisode({
  title: 'لو البطاريق اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ٢٤ يوم!',
  end: 24, hookShot: 'AER_LOW',
  shots: Object.assign({}, SHOTS, { PEN: { p: [-13, 1.6, 51], p2: [-11.5, 1.5, 49.5], look: [-20, 0.7, 42], fov: 55 } }),
  sound: 'wind', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'PEN', 0, 0, 'النهارده: بطريقين في الجنينة', 'البطريق الإمبراطور طوله حوالي ١.١ م'],
    [8.0, 11.5, 'PEN', 0, 5, 'كل يوم العدد بيتضاعف…', 'مش كل البطاريق في التلج: فيه نوع عايش على شط في جنوب أفريقيا'],
    [11.5, 15.0, 'PARK', 5, 11, 'الجنينة بقت القطب الجنوبي!', ''],
    [15.0, 18.5, 'ROAD', 11, 15, 'البطاريق نزلت الشارع.', 'في البرد بيتلموا لحد ٢٠ بطريق في المتر المربع'],
    [18.5, 22.0, 'AER_LOW', 15, 19, 'المدينة كلها أبيض وأسود.', ''],
    [22.0, 26.0, 'AER_MID', 19, 22, 'مفيش متر فاضي في المدينة!', ''],
    [26.0, 30.0, 'AER_MID', 22, 24, 'جبل بطاريق بيغطي العمارات.', ''],
    [30.0, 38.0, 'AER_LOW', 24, 24, 'وكل ده بدأ ببطريقين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد البطاريق',
  stats: d => {
    const s = [];
    s.push(pileH(d) > 0.05 ? 'ارتفاع البطاريق: ' + AR(pileH(d) < 1 ? Math.round(pileH(d) * 100) : Math.round(pileH(d))) + (pileH(d) < 1 ? ' سم' : ' م') : 'السمك بيخلص');
    if (d >= 11) s.push('محلات السمك فاضية');
    if (d >= 15) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'تختار تعيش مع البطاريق ولا مع الأرانب؟',
  state: d => ({ people: d < 13 ? 1 : 0 }),
  init(C) {
    hd = herd(C, { geo: penguinGeo(C), N: 26000, gap: 0.5, cols: [0xffffff], hop: 0.04, scale: 1, mix: 0.3 });
    pile = fill(C, {
      color: 0xffffff, rough: 0.8, amp: 0.3, wl: 0.6, speed: 0.4, mat: { transparent: true, opacity: 0, depthWrite: false },
      tex: () => canvasTex(C, 256, (g, n) => {
        g.fillStyle = '#20232c'; g.fillRect(0, 0, n, n); const R = C.rng(4);
        for (let i = 0; i < 260; i++) { const x = R() * n, y = R() * n;
          g.fillStyle = '#1b1e26'; g.beginPath(); g.ellipse(x, y, 11, 11, 0, 0, 6.3); g.fill();
          g.fillStyle = '#f6f4ee'; g.beginPath(); g.ellipse(x + 2, y + 2, 6, 7, 0, 0, 6.3); g.fill();
          g.fillStyle = '#ff8a1f'; g.beginPath(); g.ellipse(x + 8, y - 4, 3, 1.5, -0.5, 0, 6.3); g.fill(); }
      }), rep: 110,
    });
  },
  update(C, st) {
    const n = N(st.d), h = pileH(st.d);
    hd.set(Math.min(26000, Math.round(n)), st.t, h);
    pile.set(h + 1.0, st.t);
    pile.mesh.material.opacity = Math.max(0, Math.min(1, (n - 26000 * 4) / (CITY * 0.8)));
    pile.mesh.material.depthWrite = pile.mesh.material.opacity > 0.9;
  },
});
