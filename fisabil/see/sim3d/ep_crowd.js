// FS-V007 «لو عدد الناس في شارعك اتضاعف كل يوم؟» — 2,400 people today, twice as many every day.
// Facts: world population ~8.2 billion (UN World Population Prospects 2024); 2,400 x 2^22 = 10 billion, so day 22
// is more than every human alive. Doubling (exponential growth): the legend of rice on a chessboard.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { crowd, fill, canvasTex } from './mech.js';

let cr, mass;
const N = d => 2400 * Math.pow(2, d);
export default makeEpisode({
  title: 'لو عدد الناس في شارعك اتضاعف كل يوم؟',
  hook: 'ده شكل المدينة بعد ٢٢ يوم!',
  end: 22, hookShot: 'AER_MID', shots: SHOTS, sound: 'crowd', reveal: 26.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: ٢٤٠٠ واحد في الشارع', 'مضاعفة = الرقم بيكبر ضعف كل يوم'],
    [8.0, 11.5, 'STREET', 0, 2, 'زحمة شوية… عادي.', ''],
    [11.5, 15.0, 'ROAD', 2, 5, 'العربيات مبقتش بتعدي.', ''],
    [15.0, 18.5, 'PARK', 5, 6, 'الجنينة اتملت كمان!', ''],
    [18.5, 22.0, 'AER_LOW', 6, 10, 'مفيش مكان تقف فيه.', 'يوم ١٠: أكتر من ٢ مليون واحد'],
    [22.0, 26.0, 'AER_MID', 10, 16, 'كأن مدينة كاملة دخلت شارع واحد!', ''],
    [26.0, 30.0, 'AER_MID', 16, 21.9, 'يوم ٢٢: أكتر من كل البشر على الأرض!', 'عدد البشر كلهم: حوالي ٨ مليار'],
    [30.0, 38.0, 'AER_MID', 21.9, 22, 'كل ده بدأ بـ ٢٤٠٠ واحد بس.', ''],
  ],
  num: d => bigWords(N(d)),
  lbl: 'عدد الناس في الشارع',
  day: d => 'اليوم ' + AR(Math.floor(d + 1e-6)),
  stats: d => {
    const s = [];
    if (d >= 2) s.push('العربيات واقفة');
    if (d >= 5) s.push('المحلات زحمة');
    if (d >= 10) s.push('مفيش مكان تقف فيه');
    return s;
  },
  ask: 'كنت هتمشي من الشارع في يوم كام؟',
  state: d => ({ people: 1 }),
  init(C) {
    cr = crowd(C, 40000);
    mass = fill(C, {                             // from far away the crowd reads as a carpet of coloured dots
      color: 0xffffff, rough: 0.9, amp: 0, mat: { transparent: true, opacity: 0, depthWrite: false },
      tex: C2 => canvasTex(C2, 128, (g, n) => {
        g.fillStyle = '#3d3d4a'; g.fillRect(0, 0, n, n);
        const R = C.rng(8), cols = ['#e74c3c', '#3498db', '#2ecc71', '#f1c40f', '#9b59b6', '#e67e22', '#ffffff', '#ff6f91'];
        for (let i = 0; i < 700; i++) { g.fillStyle = cols[i % cols.length]; g.beginPath(); g.arc(R() * n, R() * n, 2.2, 0, 6.3); g.fill(); }
      }), rep: 300,
    });
  },
  update(C, st) {
    cr.set(Math.min(40000, N(st.d) / 4), st.t);
    mass.set(0.4, st.t);
    mass.mesh.material.opacity = Math.max(0, Math.min(0.92, (st.d - 9) / 4));
  },
});
