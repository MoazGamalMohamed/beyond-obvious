// FS-V «لو طولك زاد متر كل يوم؟» — you grow 1 m taller every day; the city stays the same.
// Facts: tallest man ever verified: Robert Wadlow (USA), 2.72 m (Guinness World Records); a giraffe up to ~5.5 m;
// one building floor ~3 m; a blue whale up to ~30 m long; Statue of Liberty ground to torch ~93 m, statue itself 46 m.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { cat, walk } from './mech.js';

let hero, kitty;
const HX = -52, HY = 0.012, HZ = 6.4;
const Hh = d => 1.7 + d;
function heroShot(d, t) {
  const h = Hh(d), sw = 0.12 * h * Math.sin(t * 0.5);
  return { p: [HX - 1.5 * h - 3 + sw, HY + 0.5 * h + 0.6, HZ + 1.2 * h + 3], look: [HX + 0.3 * h, HY + 0.62 * h, HZ - 0.2 * h], fov: 58, wob: 0.4 };
}
export default makeEpisode({
  title: 'لو طولك زاد متر كل يوم؟',
  hook: 'ده شكلك بعد ٦٠ يوم!',
  end: 60, hookShot: 'HOOK', sound: 'crowd', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { HOOK: { p: [-150, 30, 95], p2: [-146, 31, 92], look: [-52, 32, 6], fov: 55 } }),
  stages: [
    [4.3, 8.0, 'H', 0, 0, 'النهارده: طولك عادي', 'متوسط طول الراجل حوالي ١٧٠ سم'],
    [8.0, 11.5, 'H', 0, 1.1, 'بقيت أطول راجل في التاريخ!', 'أطول راجل اتسجل: ٢.٧٢ م (أمريكا)'],
    [11.5, 15.0, 'H', 1.1, 4, 'بقيت قد الزرافة.', 'الزرافة طولها لحد ٥.٥ م'],
    [15.0, 18.5, 'H', 4, 10, 'بتبص من شباك الدور الرابع.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'H', 10, 29, 'طولك قد حوت أزرق واقف!', 'الحوت الأزرق طوله لحد ٣٠ م'],
    [22.0, 26.0, 'H', 29, 45, 'قد تمثال الحرية!', 'التمثال نفسه حوالي ٤٦ م'],
    [26.0, 30.0, 'HOOK', 45, 60, 'العمارات العادية بقت تحت وسطك.', ''],
    [30.0, 38.0, 'HOOK', 60, 60, 'هتلاقي هدوم مقاسك فين؟', ''],
  ],
  num: d => Hh(d) < 10 ? AR(Math.round(Hh(d) * 10) / 10) + ' م' : AR(Math.round(Hh(d))) + ' م',
  lbl: 'طولك',
  stats: d => {
    const h = Hh(d), s = [];
    s.push(h < 3 ? 'الباب مش مكفيك' : 'مبقتش داخل أي بيت');
    if (d >= 4) s.push('العربية قد الجزمة');
    if (d >= 20) s.push('الأكل مش مكفيك أبدًا');
    return s;
  },
  ask: 'أول حاجة كنت هتعملها إيه؟',
  state: (d, t) => {
    const o = { walkSpeed: 1, people: 0 };
    if (t >= 4.3 && t < 26.0) { o.shot = heroShot(d, t); o.k = 0; }
    return o;
  },
  init(C) {
    const { THREE } = C, M = c => new THREE.MeshStandardMaterial({ color: c, roughness: 0.7 });
    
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
    hero.userData = { armL, armR }; hero.rotation.y = -2.0;
    hero.position.set(HX, HY, HZ); C.scene.add(hero);
    kitty = cat(C, 0x9aa5b1, 0x6b7785); kitty.g.scale.setScalar(0.85); kitty.g.position.set(HX + 0.6, 0.3, HZ + 0.8); kitty.g.rotation.y = -2.2; C.scene.add(kitty.g);
  },
  update(C, st) {
    const h = Hh(st.d), s = h / 1.7;
    hero.scale.setScalar(s);
    hero.userData.armL.rotation.x = -0.25 - 0.25 * Math.sin(st.t * 1.3); hero.userData.armR.rotation.x = 0.25 + 0.2 * Math.sin(st.t * 1.1);
    if (st.d > 8) hero.userData.armL.rotation.set(-2.6 + 0.4 * Math.sin(st.t * 3), 0, 0);   // waving hello
    walk(kitty, st.t * 0.25, 1); kitty.g.visible = st.d < 6; kitty.legs.forEach(l => { l.rotation.z *= 0.2; });
    kitty.head.rotation.y = -0.5 + 0.3 * Math.sin(st.t * 0.7);
  },
});
