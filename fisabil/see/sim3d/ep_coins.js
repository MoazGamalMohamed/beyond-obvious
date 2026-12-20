// FS-V009 «لو السما مطرت فلوس؟» — coins rain on the city; the pile rises 25 cm a day and prices run away.
// Facts: a coin weighs about 5-7 g; Zimbabwe, Nov 2008: prices doubled about every 25 hours (Hanke & Kwok,
// Cato Journal 2009). Story point: more money, same bread -> prices rise (inflation).
import { makeEpisode, AR, ARN, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, canvasTex } from './mech.js';

let pile, drops;
const PH = d => 0.25 * d;                      // pile height (m)
const price = d => Math.pow(2, Math.max(0, d - 3));
export default makeEpisode({
  title: 'لو السما مطرت فلوس؟',
  hook: 'ده شكل المدينة بعد ٤٠ يوم!',
  end: 40, hookShot: 'AER_MID', shots: SHOTS, sound: 'coins', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: يوم عادي', 'العملة المعدنية بتوزن حوالي ٥ جرام'],
    [8.0, 11.5, 'STREET', 0, 0.6, 'السما بتمطر فلوس!', ''],
    [11.5, 15.0, 'ROAD', 0.6, 2.5, 'الناس بتلم بالشنط.', ''],
    [15.0, 18.5, 'FACADE', 2.5, 5, 'كل الناس بقت غنية…', ''],
    [18.5, 22.0, 'AER_LOW', 5, 9, 'بس الأسعار بدأت تطير!', 'زيمبابوي ٢٠٠٨: الأسعار كانت بتتضاعف كل يوم تقريبًا'],
    [22.0, 26.0, 'AER_LOW', 9, 16, 'الفلوس بقت ملهاش قيمة.', 'فلوس أكتر + نفس العيش = العيش يغلى'],
    [26.0, 30.0, 'AER_MID', 16, 32, 'محدش عايز يلم تاني.', ''],
    [30.0, 38.0, 'AER_MID', 32, 40, 'المدينة غرقت في فلوس… ومحدش غني!', ''],
  ],
  num: d => PH(d) < 0.995 ? AR(Math.round(PH(d) * 100)) + ' سم' : AR(+(PH(d)).toFixed(0)) + ' م',
  lbl: 'ارتفاع الفلوس في الشارع',
  stats: d => {
    const p = price(d);
    const s = ['سعر الرغيف: ' + (p < 1.5 ? 'زي ما هو' : '×' + bigWords(p))];
    if (d >= 0.3 && d < 6) s.push('كل الناس في الشارع بتلم');
    if (d >= 6) s.push('المحلات قفلت');
    return s;
  },
  ask: 'كنت هتشتري إيه أول يوم؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: d < 6 ? 1 : d < 10 ? 0.3 : 0, walkSpeed: d > 0.2 && d < 6 ? 2.2 : 1 }),
  init(C) {
    const { THREE } = C;
    pile = fill(C, {
      color: 0xffffff, rough: 0.35, amp: 0.12, wl: 0.2, speed: 0,
      mat: { metalness: 0.55, emissive: 0x3a2600, emissiveIntensity: 0.4 },
      tex: C2 => canvasTex(C2, 256, (g, n) => {
        g.fillStyle = '#b8861b'; g.fillRect(0, 0, n, n);
        const R = C.rng(5);
        for (let i = 0; i < 160; i++) {
          const x = R() * n, y = R() * n, r = 10 + R() * 9;
          const gr = g.createRadialGradient(x - r * 0.3, y - r * 0.3, 1, x, y, r);
          const silver = R() < 0.25;
          gr.addColorStop(0, silver ? '#f4f6f8' : '#fff2a8'); gr.addColorStop(0.7, silver ? '#b9c0c7' : '#e9b52c'); gr.addColorStop(1, silver ? '#7c858d' : '#8a5f0a');
          g.fillStyle = gr; g.beginPath(); g.ellipse(x, y, r, r * (0.6 + R() * 0.4), R() * 3, 0, 6.3); g.fill();
        }
      }), rep: 220,
    });
    drops = rain(C, {
      N: 700, box: 60, height: 60, speed: 16, size: 1,
      geo: new THREE.CylinderGeometry(0.22, 0.22, 0.05, 18),
      mat: new THREE.MeshStandardMaterial({ color: 0xf2c230, metalness: 0.8, roughness: 0.25, emissive: 0x3a2a00 }),
    });
  },
  update(C, st) {
    pile.set(PH(st.d), st.t);
    const r = st.d <= 0.01 ? 0 : st.d < 30 ? 1 : 0.5;
    drops.set(r, st.t, PH(st.d));
  },
});
