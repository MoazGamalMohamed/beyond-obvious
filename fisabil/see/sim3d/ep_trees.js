// FS-V004 «لو كل شجرة طولت متر كل يوم؟» — 3D what-if, silent (music + on-screen text).
// Facts: some bamboo species grow up to 91 cm in a day (Guinness World Records, fastest growing plant);
// tallest known living tree: Hyperion, a coast redwood, ~116 m (Humboldt Redwoods / Redwood National Park, 2006,
// re-measured 2019). Lamp post 8 m and a storey 3 m are the model's own sizes.
const AR = n => String(n).replace(/[0-9]/g, c => '٠١٢٣٤٥٦٧٨٩'[c]);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const seg = (t, a, b) => clamp((t - a) / (b - a));
const io = x => { x = clamp(x); return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };

const SHOT = {
  AER_HI: { p: [-90, 300, 330], p2: [-50, 285, 300], look: [20, 120, -90], fov: 48 },
  WIDE: { p: [-48, 36, 92], p2: [-16, 31, 80], look: [0, 10, -22], fov: 50 },
  STREET: { p: [-70, 1.7, 7.5], p2: [-58, 1.7, 7.0], look: [30, 4, -2], fov: 55 },
  ROAD: { p: [36, 15, 6], p2: [24, 13, 5], look: [-6, 1, -2], fov: 50 },
  FACADE: { p: [-36, 38, 26], p2: [-22, 34, 20], look: [0, 10, -32], fov: 52 },
  UP: { p: [-6, 1.8, 30], p2: [4, 1.8, 28], look: [0, 60, -10], fov: 75 },
  AER_MID: { p: [120, 150, 190], p2: [95, 140, 165], look: [0, 30, -60], fov: 50 },
};
// stage: [t0, t1, shot, d0, d1, caption, anchor fact]
const ST = [
  [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: شجر عادي طوله ٦ أمتار', 'في الحقيقة: فيه بامبو بيطول ٩١ سم في يوم واحد!'],
  [8.0, 11.5, 'STREET', 0, 3, 'الشجر بقى أطول من أعمدة النور.', 'عمود النور ٨ م'],
  [11.5, 15.0, 'ROAD', 3, 7, 'الجذور كسرت الأسفلت… والشجر طلع في نص الشارع.', ''],
  [15.0, 18.5, 'FACADE', 7, 14, 'اللبلاب غطى العمارات.', 'بيت ٤ أدوار = ١٢ م'],
  [18.5, 22.0, 'UP', 14, 30, 'الشمس مبقتش بتوصل للشارع.', '٣٠ م = ١٠ أدوار'],
  [22.0, 26.0, 'AER_MID', 30, 60, 'المدينة بقت غابة.', '٦٠ م = ٢٠ دور'],
  [26.0, 30.0, 'AER_HI', 60, 116, 'الشجر عدّى أطول شجرة في العالم.', 'أطول شجرة حقيقية: ١١٦ م (هايبريون)'],
  [30.0, 38.0, 'AER_HI', 116, 120, 'بس أطول الأبراج لسه باينة.', ''],
];
const DUR = 38.0, END_D = 120;

function stats(d) {
  const people = d < 1 ? 2400 : d < 3 ? 1600 : d < 5 ? 600 : d < 8 ? 90 : 0;
  const s = [people ? AR(people.toLocaleString('en')).replace(/,/g, '٬') + ' واحد في الشارع' : 'مفيش حد في الشارع'];
  if (d >= 3) s.push('الطرق مقفولة');
  if (d >= 14) s.push('الشارع في الضل طول اليوم');
  return s;
}

export default {
  dur: DUR, fps: 30, meta: { title: 'لو كل شجرة طولت متر كل يوم؟', reveal: 26.5, ask: 33.0, rew: [3.0, 4.3], sound: 'birds' },
  frame(t) {
    let d, shot, k, cap = '', fact = '', title = '', rw = 0, flash = 0, scan = 0, capA = 1, sub = '', subA = 0, titleA = 0;
    if (t < 3.0) {                       // hook: the end state
      d = END_D; shot = SHOT.AER_HI; k = 1 - t / 3 * 0.15; cap = 'ده شكل المدينة بعد ١٢٠ يوم!';
    } else if (t < 4.3) {                // rewind
      const r = io(seg(t, 3.0, 4.3));
      d = END_D * (1 - r); shot = { p: [-50 + 2 * r, 285 - 249 * r, 300 - 208 * r], look: [20 - 20 * r, 120 - 110 * r, -90 + 68 * r], fov: 50 };
      k = 0; rw = 1; scan = 0.8; flash = 0.35 * (1 - Math.abs(r * 2 - 1)); capA = 0;
    } else if (t < DUR) {
      const s = ST.find(x => t >= x[0] && t < x[1]) || ST[ST.length - 1];
      k = seg(t, s[0], s[1]); shot = SHOT[s[2]];
      d = s[3] + (s[4] - s[3]) * io(seg(t, s[0] + 0.3, s[1] - 0.3));
      cap = s[5]; fact = s[6];
      capA = seg(t, s[0] + 0.5, s[0] + 0.8);
      if (t > 3.0) rw = 0;
      if (t >= 30 && t < 34) { sub = ''; }
      if (t >= 33.0) {
        cap = 'كنت هتسيب المدينة في يوم كام؟'; capA = seg(t, 33.0, 33.3);
        sub = 'اكتب رقمك في الكومنت… وتابع: كل يوم «لو» جديدة'; subA = seg(t, 33.6, 33.9);
      }
    }
    title = 'لو كل شجرة طولت متر كل يوم؟';
    titleA = t >= 3.0 && t < 4.3 ? 0.5 : 1;
    const titleS = 1.0;
    const day = Math.floor(d + 1e-6);
    return {
      t, d, shot, k, fall: 0.6, growTrees: true,
      day: 'اليوم ' + AR(day), big: AR(day) + ' م', lbl: 'زيادة في طول كل شجرة', titleS, fact: fact, factA: fact ? 1 : 0,
      stats: stats(d), bar: d / END_D, hudA: t >= 3.0 && t < 4.3 ? 0.6 : 1,
      title, titleA, cap, capA, sub, subA, rw, flash, scan,
    };
  },
};
