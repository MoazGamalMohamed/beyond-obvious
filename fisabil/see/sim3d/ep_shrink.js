// FS-V «لو الناس قصرت ١٠ سم كل يوم؟» — every person loses 10 cm of height a day; the city stays the same.
// Facts: shortest adult man ever verified: Chandra Bahadur Dangi (Nepal), 54.6 cm (Guinness World Records).
// Everyday sizes: 7-year-old ~120 cm, house cat ~25 cm at the shoulder, kerb ~15-30 cm, phone ~15 cm.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { cat, walk } from './mech.js';

let hero, kitty;
const HX = -52, HY = 0.012, HZ = 6.4;                 // hero stands on the road, right at the kerb of the south sidewalk
const Hh = d => Math.max(0.05, 1.7 - 0.1 * d);        // hero height (m)
function heroShot(d, t) {
  const h = Hh(d), sw = 0.15 * h * Math.sin(t * 0.5);
  return { p: [HX - 2.2 * h - 0.06 + sw, HY + 0.6 * h + 0.02, HZ - 1.4 * h - 0.05], look: [HX + 0.4 * h, HY + 0.95 * h, HZ + 0.5 * h], fov: 60, wob: Math.min(1, h * 0.3) };
}
export default makeEpisode({
  title: 'لو الناس قصرت ١٠ سم كل يوم؟',
  hook: 'ده شكلك بعد ١٦ يوم!',
  end: 16.5, hookShot: 'HOOK', sound: 'crowd', reveal: 15.0,
  shots: Object.assign({}, SHOTS, { HOOK: { p: [-52.3, 0.035, 6.25], p2: [-52.28, 0.035, 6.26], look: [-51.43, 0.22, 6.75], fov: 70, wob: 0.01 } }),
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: الناس طولها عادي', 'متوسط طول الراجل حوالي ١٧٠ سم'],
    [8.0, 11.5, 'H', 0, 5, 'كل يوم ١٠ سم أقصر…', 'طفل عنده ٧ سنين: حوالي ١٢٠ سم'],
    [11.5, 15.0, 'H', 5, 11.5, 'بقيت أقصر من أقصر راجل في التاريخ!', 'أقصر راجل اتسجل: ٥٥ سم (نيبال)'],
    [15.0, 18.5, 'H', 11.5, 14, 'القطة بقت أطول منك!', 'القطة طولها حوالي ٢٥ سم'],
    [18.5, 22.0, 'H', 14, 15.5, 'الرصيف بقى حيطة.', 'الرصيف حوالي ٣٠ سم'],
    [22.0, 26.0, 'H', 15.5, 16.2, 'بقيت قد الموبايل!', 'الموبايل حوالي ١٥ سم'],
    [26.0, 30.0, 'HOOK', 16.2, 16.5, 'ولا حد شايفك…', ''],
    [30.0, 38.0, 'HOOK', 16.5, 16.5, 'والقطة بقت قد ديناصور!', ''],
  ],
  num: d => AR(Math.round(Hh(d) * 100)) + ' سم',
  lbl: 'طولك',
  stats: d => {
    const h = Hh(d), r = 1.5 / h, s = [];
    s.push(r < 1.5 ? 'العربية قدك تقريبًا' : 'العربية أطول منك ' + AR(Math.round(r)) + ' مرات');
    if (d >= 4) s.push('مبقتش طايل الأسانسير');
    if (d >= 12) s.push('القطة بتبصلك كأنك فار');
    return s;
  },
  ask: 'أول حاجة كنت هتعملها إيه؟',
  state: (d, t) => {
    const o = { walkSpeed: 1 };
    if (t >= 8.0 && t < 26.0) { o.shot = heroShot(d, t); o.k = 0; }
    return o;
  },
  init(C) {
    const { THREE } = C, M = c => new THREE.MeshStandardMaterial({ color: c, roughness: 0.7 });
    C.camera.near = 0.01; C.camera.far = 3000;
    hero = new THREE.Group();
    const part = (geo, c, x, y, z) => { const m = new THREE.Mesh(geo, M(c)); m.position.set(x, y, z); m.castShadow = true; hero.add(m); return m; };
    // a 1.7 m person (feet at y = 0, facing +x toward the camera side)
    part(new THREE.CylinderGeometry(0.075, 0.07, 0.8, 10), 0x2c3e50, 0, 0.4, 0.1); part(new THREE.CylinderGeometry(0.075, 0.07, 0.8, 10), 0x2c3e50, 0, 0.4, -0.1);
    part(new THREE.BoxGeometry(0.16, 0.07, 0.11), 0xffffff, 0.04, 0.035, 0.1); part(new THREE.BoxGeometry(0.16, 0.07, 0.11), 0xffffff, 0.04, 0.035, -0.1);
    part(new THREE.CylinderGeometry(0.19, 0.17, 0.6, 12), 0xe74c3c, 0, 1.1, 0);
    const armL = new THREE.Group(), armR = new THREE.Group(); armL.position.set(0, 1.36, 0.23); armR.position.set(0, 1.36, -0.23); hero.add(armL, armR);
    for (const a of [armL, armR]) { const m = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.045, 0.62, 8), M(0xe74c3c)); m.position.y = -0.3; a.add(m);
      const hnd = new THREE.Mesh(new THREE.SphereGeometry(0.055, 8, 6), M(0xe0ac69)); hnd.position.y = -0.63; a.add(hnd); }
    part(new THREE.CylinderGeometry(0.05, 0.05, 0.08, 8), 0xe0ac69, 0, 1.43, 0);
    part(new THREE.SphereGeometry(0.13, 14, 12), 0xe0ac69, 0, 1.56, 0);
    const hair = part(new THREE.SphereGeometry(0.135, 14, 12, 0, 6.3, 0, 1.4), 0x3b2314, -0.01, 1.58, 0);
    for (const z of [0.045, -0.045]) { part(new THREE.SphereGeometry(0.024, 8, 6), 0xffffff, 0.115, 1.58, z); part(new THREE.SphereGeometry(0.012, 6, 5), 0x111111, 0.135, 1.58, z); }
    part(new THREE.TorusGeometry(0.035, 0.008, 6, 10, Math.PI), 0x8a3b2e, 0.12, 1.52, 0).rotation.set(Math.PI, Math.PI / 2, 0);
    hero.userData = { armL, armR }; hero.rotation.y = -0.6;
    hero.position.set(HX, HY, HZ); C.scene.add(hero);
    kitty = cat(C, 0x9aa5b1, 0x6b7785); kitty.g.scale.setScalar(0.85); kitty.g.position.set(HX + 0.6, 0.3, HZ + 0.8); kitty.g.rotation.y = -2.2; C.scene.add(kitty.g);
  },
  update(C, st) {
    const h = Hh(st.d), s = h / 1.7;
    hero.scale.setScalar(s);
    hero.userData.armL.rotation.x = -0.25 - 0.25 * Math.sin(st.t * 1.3); hero.userData.armR.rotation.x = 0.25 + 0.2 * Math.sin(st.t * 1.1);
    if (st.d > 13) hero.userData.armL.rotation.set(-2.6 + 0.4 * Math.sin(st.t * 6), 0, 0);   // waving for help
    walk(kitty, st.t * 0.25, 1); kitty.legs.forEach(l => { l.rotation.z *= 0.2; });
    kitty.head.rotation.y = -0.5 + 0.3 * Math.sin(st.t * 0.7);
    for (const p of C.people) p.g.scale.setScalar((h / 2.1));
  },
});
