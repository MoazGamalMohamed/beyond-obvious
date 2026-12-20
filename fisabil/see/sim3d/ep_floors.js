// FS-V010 «لو كل عمارة زادت دور كل يوم؟» — every building in the city gains one floor (3 m) a day.
// Facts: Eiffel Tower 330 m; Burj Khalifa 828 m, 163 floors (CTBUH); low clouds (cumulus) usually start
// around 600-1,500 m up.
import { makeEpisode, AR, ARN } from './story.js';
import { SHOTS } from './shots.js';

let clouds;
const TALL = 168;                        // tallest building at day 0 (m)
const top = d => TALL + 3 * d;
function highShot(d, k) {                // camera that rises with the skyline
  const h = top(d);
  return { p: [-0.5 * h - 160, 0.5 * h + 60, 1.5 * h + 420], look: [60, 0.42 * h, -60], fov: 50 };
}
export default makeEpisode({
  title: 'لو كل عمارة زادت دور كل يوم؟',
  hook: 'ده شكل المدينة بعد ٣٠٠ يوم!',
  end: 300, hookShot: 'HOOK', sound: 'wind', reveal: 26.0,
  shots: Object.assign({}, SHOTS, { HOOK: { p: [-700, 660, 2100], p2: [-650, 640, 2000], look: [60, 450, -60], fov: 50 } }),
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: بيوت وعمارات عادية', 'الدور الواحد = ٣ م'],
    [8.0, 11.5, 'STREET', 0, 4, 'كل يوم دور زيادة…', ''],
    [11.5, 15.0, 'UP', 4, 20, 'الشمس مبقتش بتوصل للشارع.', ''],
    [15.0, 18.5, 'HIGH', 20, 60, 'البيت الصغير بقى برج.', 'بيت ٤ أدوار + ٦٠ يوم = ٦٤ دور'],
    [18.5, 22.0, 'HIGH', 60, 110, 'العمارات العادية عدّت برج إيفل!', 'برج إيفل ٣٣٠ م'],
    [22.0, 26.0, 'HIGH', 110, 220, 'أطول عمارة وصلت لبرج خليفة!', 'برج خليفة ٨٢٨ م - ١٦٣ دور'],
    [26.0, 30.0, 'HIGH', 220, 290, 'المدينة دخلت في السحاب.', 'السحاب الواطي بيبدأ من حوالي ٦٠٠ م'],
    [30.0, 38.0, 'HIGH', 290, 300, 'وأنت لسه ساكن في الدور الأرضي!', ''],
  ],
  num: d => '+' + ARN(Math.floor(d + 1e-6)),
  lbl: 'أدوار زيادة في كل عمارة',
  stats: d => {
    const s = ['أطول عمارة: ' + ARN(top(d)) + ' م'];
    if (d >= 8) s.push('الشارع في الضل طول اليوم');
    if (d >= 60) s.push('الأسانسير بقى رحلة');
    return s;
  },
  ask: 'كنت هتسكن في الدور الكام؟',
  state: (d, t) => {
    const o = { people: d < 10 ? 1 : 0.5 };
    if (t >= 15.0 && t < 38.0) { o.shot = highShot(d); o.k = 0; }
    return o;
  },
  init(C) {
    const { THREE } = C, R = C.rng(31);
    clouds = new THREE.Group();
    const mat = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 1, flatShading: true, emissive: 0xdde8f5, emissiveIntensity: 0.55 });
    // true-scale landmarks beside the city: Eiffel Tower (330 m) and Burj Khalifa (828 m)
    const eif = new THREE.Group(), brown = new THREE.MeshStandardMaterial({ color: 0x8a6a4a, roughness: 0.8, flatShading: true });
    const e1 = new THREE.Mesh(new THREE.ConeGeometry(62, 300, 4, 1, true), brown); e1.position.y = 150; e1.rotation.y = Math.PI / 4; eif.add(e1);
    const e2 = new THREE.Mesh(new THREE.CylinderGeometry(1.5, 3, 30, 6), brown); e2.position.y = 315; eif.add(e2);
    eif.position.set(-360, 0, 70); C.scene.add(eif);
    const burj = new THREE.Group(), glass = new THREE.MeshStandardMaterial({ color: 0xa9c7e0, roughness: 0.25, metalness: 0.5, flatShading: true });
    let y = 0;
    for (const [r, h] of [[38, 160], [30, 150], [23, 140], [16, 120], [10, 100], [6, 60]]) {
      const m = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.9, r, h, 6), glass); m.position.y = y + h / 2; burj.add(m); y += h;
    }
    const sp = new THREE.Mesh(new THREE.CylinderGeometry(0.8, 4, 828 - y, 6), glass); sp.position.y = y + (828 - y) / 2; burj.add(sp);
    burj.position.set(380, 0, 70); C.scene.add(burj);
    for (let i = 0; i < 60; i++) {
      const g = new THREE.Group(), x = -1600 + R() * 3200, z = -1600 + R() * 2800;
      for (let k = 0; k < 6; k++) {
        const m = new THREE.Mesh(new THREE.IcosahedronGeometry(30 + R() * 40, 1), mat);
        m.position.set(k * 35 - 90 + R() * 20, R() * 25, R() * 40 - 20); m.scale.y = 0.6; g.add(m);
      }
      g.position.set(x, 820 + R() * 160, z); clouds.add(g);
    }
    C.scene.add(clouds);
  },
  update(C, st) {
    for (const b of C.buildings) {
      const h = b.h + 3 * st.d;
      b.m.scale.y = h / b.h; b.m.position.y = h / 2;
      const fl = Math.max(1, Math.round(h / 3));
      b.tex.repeat.y = fl; b.texD.repeat.y = fl;
    }
    clouds.position.x = st.t * 6;
    clouds.visible = st.d > 150 || st.t < 3;
  },
});
