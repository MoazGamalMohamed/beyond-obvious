// FS-V005 «لو مدينتك غرقت في عسل؟» — honey rises 1 m a day.
// Facts: Boston molasses flood, 15 Jan 1919: ~8.7 million litres, a wave up to ~7.6 m, 21 people died
// (Smithsonian / Mass. Historical Society). Honey is ~1.4 times as dense as water (~1.4 kg/L, USDA/National Honey
// Board). A worker bee makes about 1/12 of a teaspoon of honey in her whole life (National Honey Board).
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, flakeColors, skyEnv } from './mech.js';

let honey;
export default makeEpisode({
  title: 'لو مدينتك غرقت في عسل؟',
  hook: 'ده شكل المدينة بعد ٦٠ يوم!',
  end: 60, hookShot: 'AER_HI', shots: SHOTS, sound: 'bees', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: شوارع عادية', 'سنة ١٩١٩ في بوسطن: موجة دبس طولها ٧ م!'],
    [8.0, 11.5, 'STREET', 0, 0.6, 'العسل لحد الركبة… والناس لزقت مكانها.', 'العسل أتقل من المية مرة ونص تقريبًا'],
    [11.5, 15.0, 'ROAD', 0.6, 2, 'العربيات غرزت في العسل.', 'العربية طولها ١.٥ م'],
    [15.0, 18.5, 'FACADE', 2, 6, 'الدور الأرضي غرق.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 6, 15, 'النحل جه من كل حتة!', 'النحلة بتعمل في عمرها كله… نص ملعقة صغيرة عسل بس'],
    [22.0, 26.0, 'AER_MID', 15, 35, 'المدينة بقت بحيرة عسل.', '٣٥ م = ١٢ دور'],
    [26.0, 30.0, 'AER_HI', 35, 58, 'العمارات العالية بتختفي.', '٥٨ م = ٢٠ دور تقريبًا'],
    [30.0, 38.0, 'AER_HI', 58, 60, 'بس أطول الأبراج لسه باينة.', ''],
  ],
  num: d => d < 0.995 ? AR(Math.round(d * 100)) + ' سم' : AR(Math.floor(d + 1e-6)) + ' م',
  lbl: 'ارتفاع العسل في الشارع',
  stats: d => {
    const s = [d < 0.3 ? '٢٬٤٠٠ واحد في الشارع' : d < 0.6 ? 'الناس لازقة في العسل' : 'مفيش حد في الشارع'];
    if (d >= 0.6) s.push('الطرق مقفولة');
    if (d >= 6) s.push('النحل بيحاصر المدينة');
    return s;
  },
  ask: 'كنت هتهرب في يوم كام؟',
  state: (d, t) => ({ walkSpeed: d > 0.2 ? 0 : 1, people: d > 1.5 ? 0 : 1, fall: d > 5 ? 0.5 : d > 1 ? 0.15 : 0,
    fallSpeed: 0.4, flutter: 3.5, flutterHz: 2.5, flakeSize: 0.35 }),
  init(C) {
    const env = skyEnv(C);
    honey = fill(C, {
      color: 0xb05a00, crest: 0xffc94a, rough: 0.12, physical: true, amp: 0.22, wl: 0.045, speed: 0.25,
      mat: { clearcoat: 1, clearcoatRoughness: 0.05, emissive: 0x6a2c00, emissiveIntensity: 0.45, envMapIntensity: 0.35 },

    });
    honey.mesh.material.envMap = env;
    flakeColors(C, [[1, 0.8, 0.1], [0.1, 0.08, 0.05], [1, 0.85, 0.2]]);    // bees: yellow + black dots
  },
  update(C, st) { honey.set(st.d, st.t); },
});
