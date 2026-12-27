// FS-V «لو السما مطرت بلالين مية؟» — the sky rains water balloons; they burst on the street and the water they carry
// adds 10 cm a day (the drains can't keep up).
// Physics: a 0.3 kg water balloon ~8 cm wide reaches a terminal speed of v = sqrt(2mg / (rho Cd A))
//   = sqrt(2 x 0.3 x 9.8 / (1.2 x 0.47 x 0.005)) ~ 46 m/s ~ 165 km/h (sphere Cd 0.47) -> "faster than 100 km/h".
// Floods: about 30 cm of moving water can float a car and 60 cm can sweep most cars away (US NWS "Turn Around Don't
// Drown"). Stage checks (water = 10 cm x d): d3 30 cm (cars start to float), d6 60 cm, d10 1 m (into ground floors).
import { makeEpisode, AR, clamp } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, loose } from './mech.js';

const W = d => 0.1 * d;
let water, drops = [], floaters = [], splash, cars0 = [], hero, hsp;
const COLS = [0xff4d6d, 0xffd23a, 0x3ad1ff, 0x7cf07c, 0xff9f1a, 0xb28dff];
export default makeEpisode({
  title: 'لو السما مطرت بلالين مية؟',
  hook: 'ده شارعك… بعد ٢٥ يوم!',
  end: 25, hookShot: 'AER_LOW', sound: 'rain', reveal: 26.0,
  shots: Object.assign({}, SHOTS, {
    LOW: { p: [-11, 2.6, 9.5], p2: [-10.5, 2.6, 9.2], look: [-4.6, 1.9, 3.6], fov: 58, wob: 0.1 },
  }),
  stages: [
    [4.3, 8.0, 'LOW', 0, 0, 'النهارده: بالونة مية وقعت… وفرقعت!', 'من السحاب بتوصل أسرع من ١٠٠ كيلو في الساعة'],
    [8.0, 11.5, 'STREET', 0, 3, 'كل يوم ١٠ سنتي مية في الشارع.', 'البلاعات مش ملاحقة'],
    [11.5, 15.0, 'ROAD', 3, 6, 'العربيات بدأت تعوم!', 'حوالي ٣٠ سنتي مية تقدر تشيل عربية'],
    [15.0, 18.5, 'FACADE', 6, 10, 'الشارع بقى نهر.', ''],
    [18.5, 22.0, 'WIDE', 10, 15, 'المية دخلت الدور الأرضي.', ''],
    [22.0, 26.0, 'AER_LOW', 15, 20, 'البلالين اللي ما فرقعتش بتعوم.', ''],
    [26.0, 30.0, 'PARK', 20, 24, 'الجنينة بقت حمام سباحة!', ''],
    [30.0, 38.0, 'AER_MID', 24, 25, 'مدينة ملونة… ومبلولة!', ''],
  ],
  num: d => (W(d) < 1 ? AR(Math.round(W(d) * 100)) + ' سم' : AR(W(d).toFixed(1)).replace('.', '٫') + ' متر'),
  lbl: 'المية في الشارع',
  ask: 'تحدف بالونة على مين؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: d < 1 ? 0.8 : 0, walkSpeed: 1.3 }),
  init(C) {
    const { THREE } = C, geo = new THREE.SphereGeometry(0.5, 12, 9); geo.scale(1, 1.15, 1);
    for (let i = 0; i < COLS.length; i++) {
      const m = new THREE.MeshStandardMaterial({ color: COLS[i], roughness: 0.25, metalness: 0.05, emissive: COLS[i], emissiveIntensity: 0.18 });
      drops.push(rain(C, { N: 160, box: 46, height: 34, speed: 16, size: 0.16, geo, mat: m, seed: 60 + i }));
      floaters.push(loose(C, { N: 260, geo, mat: m, size: 0.32, bob: 0.03, spin: 0.2, seed: 80 + i }));
    }
    water = fill(C, { color: 0x3aa6ff, rough: 0.15, amp: 0.05, wl: 0.25, speed: 0.6, mat: { transparent: true, opacity: 0.78 } });
    // bursting splashes: a ring of droplets that pops at random spots near the camera every few frames
    splash = new THREE.InstancedMesh(new THREE.SphereGeometry(0.05, 6, 4), new THREE.MeshBasicMaterial({ color: 0xbfe6ff }), 600);
    splash.frustumCulled = false; C.scene.add(splash);
    for (const c of C.cars) cars0.push([c, c.position.y, c.rotation.y]);
    // the first balloon: falls into the shot and bursts at t = 6.2 s
    hero = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: 0xff4d6d, roughness: 0.25, emissive: 0xff4d6d, emissiveIntensity: 0.2 })); hero.scale.setScalar(0.18); C.scene.add(hero);
    hsp = new THREE.InstancedMesh(new THREE.SphereGeometry(0.05, 6, 4), new THREE.MeshBasicMaterial({ color: 0x9fd8ff }), 120); hsp.frustumCulled = false; C.scene.add(hsp);
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t, h = W(d), cp = C.camera.position;
    water.set(h > 0.02 ? h + 0.08 : 0, t);
    const rate = t < 4.3 ? 0.6 : d < 0.01 ? 0.08 : 0.7;
    for (const r of drops) r.set(rate, t, h, 1);
    for (const l of floaters) l.set(h + 0.1, t, d > 12);
    // cars float once the water passes ~30 cm, then drift and turn
    for (const [c, y0, r0] of cars0) { const f = clamp((h - 0.3) / 0.3); c.position.y = y0 + Math.max(0, h - 0.3) * f + 0.03 * Math.sin(t * 2 + c.position.x) * f; c.rotation.y = r0 + 0.25 * f * Math.sin(c.position.x * 0.7); c.rotation.z = 0.04 * f * Math.sin(t + c.position.x); }
    // splashes (cycle of 0.6 s, 20 bursts of 30 drops)
    const m4 = new THREE.Matrix4(), v = new THREE.Vector3(), q = new THREE.Quaternion(), s = new THREE.Vector3(1, 1, 1);
    for (let b = 0; b < 20; b++) {
      const ph = ((t + b * 0.031) / 0.6) % 1, seed = Math.floor((t + b * 0.031) / 0.6) * 31 + b * 7;
      const bx = cp.x + ((Math.sin(seed * 12.9898) * 43758.5453) % 1) * 30, bz = cp.z - 12 + ((Math.sin(seed * 78.233) * 43758.5453) % 1) * 18;
      for (let k = 0; k < 30; k++) { const a = k / 30 * 6.283, r = ph * 1.6, up = 3.5 * ph - 6 * ph * ph;
        v.set(bx + Math.cos(a) * r, h + 0.05 + Math.max(0, up), bz + Math.sin(a) * r); s.setScalar(ph < 0.9 ? 1 : 0); m4.compose(v, q, s); splash.setMatrixAt(b * 30 + k, m4); }
    }
    splash.instanceMatrix.needsUpdate = true;
    const TB = 6.2, HX = -5, HZ = 4.5, R2 = C.rng(5);
    hero.visible = t > 4.3 && t < TB; hero.position.set(HX, Math.max(0.1, 0.1 + 46 * (TB - t)), HZ);
    for (let k = 0; k < 120; k++) { const a = R2() * 6.283, sp = 1 + R2() * 3, vu = 1.5 + R2() * 3, u = t - TB;
      if (u < 0 || u > 1.2 || t < 4.3) { s.setScalar(0); v.set(0, -1e4, 0); } else { s.setScalar(1.3); v.set(HX + Math.cos(a) * sp * u, Math.max(0.03, 0.1 + vu * u - 4.9 * u * u), HZ + Math.sin(a) * sp * u); }
      m4.compose(v, q, s); hsp.setMatrixAt(k, m4); }
    hsp.instanceMatrix.needsUpdate = true;
  },
});
