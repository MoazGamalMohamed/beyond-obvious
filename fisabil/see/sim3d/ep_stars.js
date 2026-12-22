// FS-V «لو كل يوم نجم تاني مكان الشمس؟» — every day another star takes the Sun's place, set at the distance that
// gives Earth the same warmth, so only its colour and its size in the sky change.
// Facts (NASA / ESA star data): Sun surface ~5,500 °C; Proxima Centauri, the nearest star, a red dwarf ~2,700 °C, would
// look ~3x wider than the Sun from its warm-zone distance; Sirius A ~9,700 °C, 25x brighter than the Sun; Rigel
// ~12,000 °C, ~120,000x brighter; Sirius B, a white dwarf about the size of Earth, ~25,000 °C. Hotter stars look bluer.
import { makeEpisode, AR, ARN } from './story.js';
import { SHOTS } from './shots.js';
import { glowTex } from './aprkit.js';

let disc, glow, glow2;
const SP = [30, 430, 1500], RS = 30;
//            name                    temp °C   size vs Sun   light colour
const STARS = [['الشمس', 5500, 1, 0xfff4ea], ['بروكسيما (قزم أحمر)', 2700, 3.2, 0xff8a3c], ['الشعرى اليمانية', 9700, 0.34, 0xd2deff],
  ['رجل الجبار', 12000, 0.23, 0xbcd0ff], ['الشعرى ب (قزم أبيض)', 25000, 0.04, 0xa8bcff]];
const idx = d => Math.min(4, Math.floor(d + 1e-6));
const tTxt = c => c >= 10000 ? AR(Math.round(c / 1000)) + ' ألف°' : ARN(c) + '°';
const SUNV = { p: [-30, 2.4, -6], p2: [-22, 2.6, -5], look: [30, 290, 1500], fov: 62 };
export default makeEpisode({
  title: 'لو كل يوم نجم تاني مكان الشمس؟',
  hook: 'ده شكل الضهر بعد ٤ أيام!',
  end: 4, hookShot: 'SUNV', sound: 'wind', reveal: 26.0,
  shots: Object.assign({}, SHOTS, { SUNV, SUNW: { p: [200, 120, -230], p2: [190, 122, -215], look: [30, 150, 1500], fov: 62 } }),
  stages: [
    [4.3, 8.0, 'SUNV', 0, 0, 'النهارده: شمسنا العادية', 'سطحها حوالي ٥٥٠٠ درجة'],
    [8.0, 11.5, 'STREET', 0, 0, 'كل يوم نجم تاني مكانها… بنفس الدفا.', 'بنحطه على المسافة اللي تدفينا زي الشمس'],
    [11.5, 15.0, 'SUNV', 1, 1, 'قزم أحمر: أكبر ٣ مرات في السما!', 'أقرب نجم لينا: حوالي ٢٧٠٠ درجة'],
    [15.0, 18.5, 'AER_LOW', 1, 1, 'والدنيا كلها لونها برتقاني.', ''],
    [18.5, 22.0, 'SUNW', 2, 2, 'الشعرى: نجم أبيض صغير في السما.', 'أسخن من شمسنا… حوالي ٩٧٠٠ درجة'],
    [22.0, 26.0, 'AER_MID', 3, 3, 'رجل الجبار: نقطة زرقا قوية!', 'أنور من الشمس حوالي ١٢٠ ألف مرة'],
    [26.0, 30.0, 'SUNV', 4, 4, 'قزم أبيض: نجم قد الأرض بس!', 'حوالي ٢٥ ألف درجة'],
    [30.0, 38.0, 'SUNV', 4, 4, 'والشمس بقت نقطة صغيرة.', ''],
  ],
  num: d => tTxt(STARS[idx(d)][1]),
  lbl: 'حرارة سطح النجم',
  day: d => 'اليوم ' + AR(idx(d)),
  stats: d => { const s = STARS[idx(d)]; return [s[0], 'حجمه في السما: ' + (s[2] === 1 ? 'العادي' : s[2] > 1 ? AR(+s[2].toFixed(0)) + ' مرات قد الشمس' : 'أصغر من الشمس')]; },
  ask: 'تختار أنهي نجم مكان الشمس؟',
  state: d => ({ people: 1 }),
  init(C) {
    const { THREE } = C;
    disc = new THREE.Mesh(new THREE.CircleGeometry(RS, 64), new THREE.MeshBasicMaterial({ color: 0xffffff, fog: false, transparent: true, depthWrite: false, toneMapped: false }));
    disc.position.set(...SP); disc.lookAt(new THREE.Vector3(...SUNV.p)); disc.renderOrder = 3; C.scene.add(disc);
    const mk = () => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex(C), fog: false, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); s.position.set(...SP); s.renderOrder = 2; C.scene.add(s); return s; };
    glow = mk(); glow2 = mk();
  },
  update(C, st) {
    const { THREE } = C, s = STARS[idx(st.d)], col = new THREE.Color(s[3]);
    disc.scale.setScalar(Math.max(0.06, s[2])); disc.material.color.copy(col).lerp(new THREE.Color(0xffffff), 0.35);
    glow.material.color.copy(col); glow.scale.setScalar(RS * (2.2 + 4 * Math.sqrt(s[2])));
    glow2.material.color.copy(col); glow2.scale.setScalar(RS * 12); glow2.material.opacity = 0.35;
    C.sun.color.copy(col); C.sun.intensity = 2.5; C.hemi.color.copy(col).lerp(new THREE.Color(0xdfefff), 0.15);
    const sky = new THREE.Color(0x9fd3ff).lerp(col, 0.65); C.scene.background = sky; C.scene.fog.color.copy(sky.clone().lerp(new THREE.Color(0xffffff), 0.2));
    C.sun.position.set(SP[0] * 0.15, SP[1] * 0.4, SP[2] * 0.12);
    const cp = C.camera.position; for (const k of C.cars) k.visible = Math.hypot(k.position.x - cp.x, k.position.z - cp.z) > 16;
  },
});
