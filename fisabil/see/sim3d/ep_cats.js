// FS-V006 «لو القطط كبرت متر كل يوم؟» — every cat in the city grows 1 m a day.
// Facts: longest domestic cat on record ~120 cm (Barivel, Maine Coon, Guinness World Records 2018);
// cats sleep about 12-16 hours a day; a cat can jump about five times its own height.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { cat, walk } from './mech.js';

const CATS = [   // x, z, colour, stripes, heading
  [-48, 2.5, 0xf4a259, 0xc96f2e, 0], [130, 60, 0x9aa5b1, 0x6b7785, 2.6], [35, -9, 0x2b2b2b, 0x111111, Math.PI],
  [-120, 40, 0xfaf3e3, 0xe8a25c, 0.4], [70, 5, 0xe9c46a, 0xb07d2b, 0.2], [-90, 52, 0xffffff, 0xdddddd, 1.2],
];
let cats = [];
const SH = Object.assign({}, SHOTS, {
  STREET: { p: [-70, 1.2, 7.5], p2: [-64, 1.2, 7.0], look: [-40, 1.0, 2], fov: 55 },
  CATCAR: { p: [-75, 6, 22], p2: [-68, 7, 20], look: [-45, 3, 2], fov: 55 },
});
const H = d => 0.25 + d;          // shoulder height (m)
export default makeEpisode({
  title: 'لو القطط كبرت متر كل يوم؟',
  hook: 'ده شكل المدينة بعد ٦٠ يوم!',
  end: 60, hookShot: 'AER_HI', shots: SH, sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: قطط عادية في الشارع', 'أطول قطة بيتي اتسجلت: ١٢٠ سم'],
    [8.0, 11.5, 'STREET', 0, 0.4, 'القطة بقت قد كلب كبير.', ''],
    [11.5, 15.0, 'CATCAR', 0.4, 2, 'وبعدين قد العربية!', 'العربية طولها ١.٥ م'],
    [15.0, 18.5, 'FACADE', 2, 8, 'بتتمشى جنب العمارات.', 'القطة بتنط ٥ أضعاف طولها!'],
    [18.5, 22.0, 'AER_LOW', 8, 18, 'بقت أطول من البيوت.', 'بيت ٤ أدوار = ١٢ م'],
    [22.0, 26.0, 'AER_MID', 18, 35, 'قطة قد عمارة ١٢ دور!', 'القطط بتنام ١٢ لـ ١٦ ساعة في اليوم'],
    [26.0, 30.0, 'AER_HI', 35, 58, 'المدينة بقت بيت قطط.', ''],
    [30.0, 38.0, 'AER_HI', 58, 60, 'والعمارات بقت لعب ليهم!', ''],
  ],
  num: d => H(d) < 1 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d))) + ' م',
  lbl: 'طول القطة',
  stats: d => {
    const s = [d < 1 ? '٢٬٤٠٠ واحد في الشارع' : d < 3 ? 'الناس بتجري' : 'مفيش حد في الشارع'];
    if (d >= 1) s.push('العربيات واقفة');
    if (d >= 8) s.push('القطط عايزة تاكل');
    return s;
  },
  ask: 'كنت هتربي قطة لحد يوم كام؟',
  state: (d, t) => {
    const o = { people: d < 1 ? 1 : d < 3 ? 0.4 : 0, walkSpeed: d < 1 ? 1 : 2.5 };
    if (t >= 8.0 && t < 26.0) {                       // follow the orange cat; the camera backs off as it grows
      const h = H(d), s = h / 0.3, sp = 0.35 * Math.min(s, 8);
      const cx = -48 + sp * t * 0.2, cz = 2.5, dist = 2.2 + 3.4 * h;
      const side = Math.sin(t * 0.25) * 0.4;
      o.shot = { p: [cx + dist * 0.95, h * 0.55 + 0.5 + dist * 0.18, cz + dist * (0.75 + side)], look: [cx + h * 0.3, h * 0.7, cz], fov: 55 };
      o.k = 0;
    }
    return o;
  },
  init(C) {
    cats = CATS.map(([x, z, c1, c2, rot]) => { const a = cat(C, c1, c2); a.g.position.set(x, 0, z); a.g.rotation.y = rot; C.scene.add(a.g); return Object.assign(a, { x, z, rot }); });
  },
  update(C, st) {
    const s = H(st.d) / 0.3;
    cats.forEach((a, i) => {
      a.g.scale.setScalar(s);
      const sp = 0.35 * Math.min(s, 8);
      a.g.position.set(a.x + Math.cos(a.rot) * sp * st.t * 0.2, 0, a.z - Math.sin(a.rot) * sp * st.t * 0.2);
      walk(a, st.t + i, 0.8);
    });
  },
});
