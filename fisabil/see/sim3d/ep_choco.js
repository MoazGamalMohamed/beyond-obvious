// FS-V «لو الشوارع غرقت في شوكولاتة سايحة؟» — melted chocolate rises 1 m a day.
// Facts: Dec 2021, Westhofen (Germany): a leak at the Lindt factory poured about a tonne of liquid chocolate into
// the street, where it set hard in the cold (widely reported, e.g. BBC). Chocolate melts at ~34 °C (cocoa butter),
// just below body temperature, which is why it melts in your mouth.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, skyEnv } from './mech.js';

let choc;
export default makeEpisode({
  title: 'لو الشوارع غرقت في شوكولاتة سايحة؟',
  hook: 'ده شكل المدينة بعد ٥٠ يوم!',
  end: 50, hookShot: 'AER_MID', shots: SHOTS, sound: 'water', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: شوارع عادية', 'ألمانيا ٢٠٢١: طن شوكولاتة سايحة غرق شارع'],
    [8.0, 11.5, 'STREET', 0, 0.5, 'الشوكولاتة لحد الركبة!', 'الشوكولاتة بتسيح على ٣٤ درجة… أقل من حرارة جسمك'],
    [11.5, 15.0, 'ROAD', 0.5, 2, 'العربيات بقت حلويات.', 'العربية طولها ١.٥ م'],
    [15.0, 18.5, 'FACADE', 2, 6, 'الدور الأرضي غرق.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 6, 15, 'المدينة بقت نافورة شوكولاتة.', ''],
    [22.0, 26.0, 'AER_MID', 15, 30, 'بحيرة شوكولاتة عمقها ١٠ أدوار!', ''],
    [26.0, 30.0, 'AER_MID', 30, 50, 'والعمارات العالية بس اللي باينة.', ''],
    [30.0, 38.0, 'AER_MID', 50, 50, 'حد عايز يغطس؟', ''],
  ],
  num: d => d < 0.995 ? AR(Math.round(d * 100)) + ' سم' : AR(Math.floor(d + 1e-6)) + ' م',
  lbl: 'ارتفاع الشوكولاتة',
  stats: d => {
    const s = [d < 0.3 ? 'الناس بتدوق' : 'الناس طلعت فوق'];
    if (d >= 0.5) s.push('الطرق مقفولة');
    if (d >= 6) s.push('ريحة الشوكولاتة في كل حتة');
    return s;
  },
  ask: 'كنت هتاكل لحد يوم كام؟',
  state: d => ({ people: d < 0.4 ? 1 : 0, walkSpeed: d > 0.15 ? 0.3 : 1 }),
  init(C) {
    choc = fill(C, {
      color: 0x4a220c, crest: 0x8c4a1c, rough: 0.3, physical: true, amp: 0.25, wl: 0.05, speed: 0.35,
      mat: { clearcoat: 0.6, clearcoatRoughness: 0.2, envMapIntensity: 0.15, emissive: 0x2a1004, emissiveIntensity: 0.5 },
    });
    choc.mesh.material.envMap = skyEnv(C);
  },
  update(C, st) { choc.set(st.d, st.t); },
});
