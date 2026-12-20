// FS-V «لو السحاب نزل لتحت شوية كل يوم؟» — every day the clouds sink 50 m lower, until they sit in the street.
// Facts: a typical fluffy cumulus cloud holds about 500 tonnes of water droplets (USGS / NCAR estimates) and floats
// because the droplets are tiny (~0.01 mm) and rising air holds them up; fog is simply a cloud at ground level.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';

let clouds = [];
const ALT = d => Math.max(0, 1000 - 50 * d);           // cloud base height (m)
export default makeEpisode({
  title: 'لو السحاب نزل ٥٠ متر كل يوم؟',
  hook: 'ده شكل الشارع بعد ٢٠ يوم!',
  end: 20, hookShot: 'STREETC', shots: Object.assign({}, SHOTS, { SKY: { p: [-170, 40, 300], p2: [-150, 42, 280], look: [0, 240, -150], fov: 74 }, STREETC: { p: [-70, 2, 9], p2: [-60, 2, 8.5], look: [30, 8, -2], fov: 60 } }), sound: 'wind', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'SKY', 0, 0, 'النهارده: السحاب على ارتفاع كيلو', 'السحابة العادية شايلة حوالي ٥٠٠ طن مية!'],
    [8.0, 11.5, 'SKY', 0, 10, 'كل يوم بينزل ٥٠ متر…', ''],
    [11.5, 15.0, 'SKY', 10, 16.8, 'السحاب لمس أطول الأبراج.', 'نقطة السحاب أصغر من حبة الرمل ١٠٠ مرة'],
    [15.0, 18.5, 'FACADE', 16.8, 19, 'العمارات دخلت جوه السحاب.', ''],
    [18.5, 22.0, 'STREETC', 19, 20, 'السحاب قاعد في الشارع!', 'الشبورة = سحابة على الأرض'],
    [22.0, 26.0, 'STREETC', 20, 20, 'مش شايف العربية اللي قدامك.', ''],
    [26.0, 30.0, 'UP', 20, 20, 'وكل حاجة مبلولة.', ''],
    [30.0, 38.0, 'STREETC', 20, 20, 'إيدك جوه سحابة!', ''],
  ],
  num: d => ALT(d) >= 1000 ? 'كيلو' : AR(Math.round(ALT(d))) + ' م',
  lbl: 'ارتفاع السحاب',
  stats: d => { const s = []; if (d >= 15) s.push('أطول الأبراج في السحاب'); if (d >= 18) s.push('الشوارع شبورة'); if (d >= 19.5) s.push('الطيارات واقفة'); return s; },
  ask: 'كنت هتجري جوه السحاب؟',
  state: d => ({ people: 1, walkSpeed: d > 18 ? 0.5 : 1 }),
  init(C) {
    const { THREE } = C, R = C.rng(3);
    const mat = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 1, flatShading: true, emissive: 0xdfe8f4, emissiveIntensity: 0.8, transparent: true, opacity: 1 });
    for (let i = 0; i < 70; i++) {
      const g = new THREE.Group(), x = -900 + R() * 1800, z = -900 + R() * 1300;
      for (let k = 0; k < 7; k++) { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(28 + R() * 34, 1), mat); m.position.set(k * 30 - 90 + R() * 20, R() * 25, R() * 40 - 20); m.scale.y = 0.6; g.add(m); }
      g.position.set(x, 0, z); g.userData.y0 = R() * 60; C.scene.add(g); clouds.push(g);
    }
  },
  update(C, st) {
    const { THREE } = C, a = ALT(st.d);
    for (const g of clouds) { g.position.y = a + g.userData.y0 + 20; g.position.x += 0; }
    const fog = Math.max(0, Math.min(1, (60 - a) / 60));   // once the clouds touch the street: thick fog
    C.scene.fog.near = 400 * (1 - fog) + 4 * fog; C.scene.fog.far = 3200 * (1 - fog) + 45 * fog;
    const c = new THREE.Color(0xb3e1ff).lerp(new THREE.Color(0xeef2f6), Math.min(1, st.d / 15 * 0.4 + fog * 0.6)); C.scene.fog.color.copy(c); C.scene.background = c;
    C.sun.intensity = 2.5 * (1 - 0.5 * fog);
    for (const g of clouds) g.visible = fog < 0.9;
  },
});
