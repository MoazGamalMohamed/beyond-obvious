// FS-V «لو كل القهوة اللي بيشربها العالم في يوم اتصبت في مدينتك؟» — the whole world's daily coffee lands here.
// Facts: about 2 billion cups of coffee are drunk every day (British Coffee Association); ~2e9 x 0.15 L = 300,000 m³,
// spread over this 270,000 m² city = ~1.1 m a day. Caffeine works by blocking adenosine, the "sleepy" signal in the brain.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, skyEnv } from './mech.js';

let cof;
const H = d => 1.1 * d;
export default makeEpisode({
  title: 'لو قهوة العالم كله اتصبت في مدينتك؟',
  hook: 'ده شكل المدينة بعد شهر!',
  end: 30, hookShot: 'AER_MID', shots: SHOTS, sound: 'water', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: الصبح بدري', 'العالم بيشرب حوالي ٢ مليار فنجان قهوة كل يوم'],
    [8.0, 11.5, 'STREET', 0, 0.4, 'كل القهوة دي جت عندك!', 'يعني حوالي متر قهوة في كل شارع كل يوم'],
    [11.5, 15.0, 'ROAD', 0.4, 1.5, 'العربيات بتغرق في القهوة.', 'العربية طولها ١.٥ م'],
    [15.0, 18.5, 'FACADE', 1.5, 5, 'الدور الأرضي اتملى.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 5, 12, 'المدينة بقت فنجان كبير.', 'الكافيين بيخبي إحساس التعب عن مخك'],
    [22.0, 26.0, 'AER_MID', 12, 24, 'بحيرة قهوة عمقها ٩ أدوار!', ''],
    [26.0, 30.0, 'AER_MID', 24, 30, 'ومحدش في المدينة عارف ينام.', ''],
    [30.0, 38.0, 'AER_MID', 30, 30, 'سكر ولا من غير؟', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع القهوة',
  stats: d => { const s = [d < 0.3 ? 'ريحة القهوة في كل حتة' : 'الناس طلعت فوق']; if (d >= 0.4) s.push('الطرق مقفولة'); if (d >= 5) s.push('محدش نايم'); return s; },
  ask: 'بتشرب كام فنجان في اليوم؟',
  state: d => ({ people: d < 0.3 ? 1 : 0, walkSpeed: d > 0.1 ? 1.5 : 1 }),
  init(C) {
    cof = fill(C, { color: 0x3a1c0c, crest: 0xc89b6d, rough: 0.12, physical: true, amp: 0.2, wl: 0.06, speed: 0.4,
      mat: { clearcoat: 0.6, clearcoatRoughness: 0.2, envMapIntensity: 0.12, emissive: 0x1d0c03, emissiveIntensity: 0.4 } });
    cof.mesh.material.envMap = skyEnv(C);
  },
  update(C, st) { cof.set(H(st.d), st.t); },
});
