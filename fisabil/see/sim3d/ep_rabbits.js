// FS-V «لو الأرانب اتضاعفت كل يوم؟» — 24 rabbits in the park today, twice as many every day.
// Facts: 1859, Thomas Austin released 24 wild rabbits in Australia; within decades there were hundreds of millions
// (National Museum of Australia); a doe can have a litter about every month. Rabbit ~25 cm tall, ~2 kg.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, rabbitGeo, fill, canvasTex } from './mech.js';

let hd, pile;
const N = d => 24 * Math.pow(2, d);
const CITY = 270000 * 10;                             // rabbits that fit on the ground of the city (10 per m²)
const pileH = d => Math.max(0, N(d) / CITY - 1) * 0.25;   // extra layers of rabbits (m)
export default makeEpisode({
  title: 'لو الأرانب اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ٢٤ يوم!',
  end: 24, hookShot: 'AER_LOW', shots: Object.assign({}, SHOTS, { BUN: { p: [-14, 1.4, 52], p2: [-12, 1.3, 50], look: [-20, 0.2, 42], fov: 55 } }), sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'BUN', 0, 0, 'النهارده: ٢٤ أرنب في الجنينة', 'أستراليا ١٨٥٩: ٢٤ أرنب بس… بقوا مئات الملايين'],
    [8.0, 11.5, 'BUN', 0, 5, 'كل يوم العدد بيتضاعف…', 'الأرنبة ممكن تولد كل شهر تقريبًا'],
    [11.5, 15.0, 'PARK', 5, 10, 'الجنينة اتملت أرانب!', ''],
    [15.0, 18.5, 'ROAD', 10, 14, 'نزلوا الشارع.', ''],
    [18.5, 22.0, 'AER_LOW', 14, 17, 'مفيش متر فاضي في المدينة.', ''],
    [22.0, 26.0, 'AER_MID', 17, 21, 'الأرانب بقت طبقات فوق بعض!', ''],
    [26.0, 30.0, 'AER_MID', 21, 24, 'جبل أرانب بيغطي العمارات.', ''],
    [30.0, 38.0, 'AER_LOW', 24, 24, 'وكل ده بدأ بـ ٢٤ أرنب.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الأرانب',
  stats: d => {
    const s = [];
    s.push(pileH(d) > 0.05 ? 'ارتفاع الأرانب: ' + AR(pileH(d) < 1 ? Math.round(pileH(d) * 100) : Math.round(pileH(d))) + (pileH(d) < 1 ? ' سم' : ' م') : 'الجزر بيخلص');
    if (d >= 10) s.push('مفيش ورقة شجر باقية');
    if (d >= 14) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'كنت هتعمل إيه بكل الأرانب دي؟',
  state: d => ({ people: d < 12 ? 1 : 0 }),
  init(C) {
    hd = herd(C, { geo: rabbitGeo(C), N: 30000, gap: 0.55, cols: [0xffffff, 0xd9d2c5, 0xa58a6a, 0x8d8d8d, 0x6b4f3a], hop: 0.12, scale: 1.3 });
    pile = fill(C, {
      color: 0xffffff, rough: 0.95, amp: 0.15, wl: 0.25, speed: 0.6, mat: { transparent: true, opacity: 0, depthWrite: false },
      tex: () => canvasTex(C, 256, (g, n) => {
        g.fillStyle = '#b8a48a'; g.fillRect(0, 0, n, n); const R = C.rng(3), cols = ['#ffffff', '#d9d2c5', '#a58a6a', '#8d8d8d', '#6b4f3a'];
        for (let i = 0; i < 380; i++) { const x = R() * n, y = R() * n, a = R() * 6.3; g.fillStyle = cols[i % 5];
          g.beginPath(); g.ellipse(x, y, 9, 6, a, 0, 6.3); g.fill();
          g.beginPath(); g.ellipse(x + Math.cos(a) * 9, y + Math.sin(a) * 9, 5, 5, 0, 0, 6.3); g.fill();
          g.fillStyle = '#ffb3c6'; for (const k of [-1, 1]) { g.beginPath(); g.ellipse(x + Math.cos(a) * 14 - Math.sin(a) * k * 2.5, y + Math.sin(a) * 14 + Math.cos(a) * k * 2.5, 4, 1.5, a, 0, 6.3); g.fill(); } }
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
