// FS-V «لو كريستال الكهف طلع في شارعك؟» — giant gypsum (selenite) crystals like those of Naica's Cave of the Crystals
// start growing out of the street, the biggest one 1 m longer every day.
// Facts: Naica, Chihuahua, Mexico — the largest known natural crystals, gypsum, up to ~12 m long and ~55 t
// (García-Ruiz et al., Geology 35, 327 (2007)); they grew over hundreds of thousands of years in ~55 °C water
// (Van Driessche et al., PNAS 108, 15721 (2011)). Gypsum density ~2.3 t/m3; with Naica's shape (width ~0.12 x length)
// mass: hexagonal prism of circumradius 0.07 L -> 2.3 x 2.598 x (0.07 L)^2 x L ~ 0.029 L^3 t -> 12 m gives ~51 t.
// Stage checks (L = 1 + d m at stage start): d2 3 m (taller than anyone on the street), d6 7 m (leans out over the
//   road lane), d11 12 m (Naica size), d18 19 m (sixth floor, 3 m per floor), d26 27 m.
import { makeEpisode, AR, ARN, clamp } from './story.js';
import { SHOTS } from './shots.js';

const LEN = d => 1 + d, MASS = L => 0.0293 * L * L * L;
let cr = [];
const CX = 0, CZ0 = 9.5;
export default makeEpisode({
  title: 'لو كريستال الكهف طلع في شارعك؟',
  hook: 'ده شارعك… بعد ٣٠ يوم!',
  end: 30, hookShot: 'CAVE', sound: 'water', reveal: 26.0,
  shots: Object.assign({}, SHOTS, {
    CLOSE: { p: [3.6, 1.2, 11.2], p2: [3.3, 1.25, 11.0], look: [0, 1.5, 8.6], fov: 55, wob: 0.05 },
    AER2: { p: [45, 45, 75], p2: [40, 42, 70], look: [0, 8, 4], fov: 55 },
    STR2: { p: [-12, 2.2, 15], p2: [-10, 2.4, 14], look: [0, 2.5, 7], fov: 58 },
    ROAD2: { p: [13, 2.5, -7], p2: [11, 2.6, -6.5], look: [0, 3.2, 6], fov: 60 },
    CAVE: { p: [-38, 16, 40], p2: [-32, 15, 36], look: [2, 8, 4], fov: 58 },
    FAC2: { p: [30, 26, 40], p2: [26, 25, 37], look: [0, 14, 0], fov: 58 },
  }),
  stages: [
    [4.3, 8.0, 'CLOSE', 0, 0, 'النهارده: كريستالة طلعت من الرصيف.', 'جبس… زي كريستال كهف نايكا'],
    [8.0, 11.5, 'CLOSE', 0, 2, 'كل يوم بتطول متر.', ''],
    [11.5, 15.0, 'STR2', 2, 6, 'أطول من أي حد في الشارع.', ''],
    [15.0, 18.5, 'ROAD2', 6, 10.5, 'مالت فوق الشارع… والعربيات بتعدي تحتها.', ''],
    [18.5, 22.0, 'CAVE', 11, 16, 'قد أكبر كريستال في الدنيا!', 'كهف نايكا في المكسيك: ١٢ متر و٥٥ طن'],
    [22.0, 26.0, 'FAC2', 18, 23, 'وصلت للدور السادس.', 'كريستال نايكا كبر في مئات آلاف السنين'],
    [26.0, 30.0, 'AER2', 26, 28, 'الشارع بقى كهف كريستال!', ''],
    [30.0, 38.0, 'CAVE', 28, 30, 'تقف تتصور جنبها؟', ''],
  ],
  num: d => (LEN(d) < 2 ? AR(LEN(d).toFixed(1)).replace('.', '٫') : AR(Math.floor(LEN(d)))) + ' متر',
  lbl: 'طول أكبر كريستالة',
  stats: d => { const t = MASS(LEN(d)); return ['وزنها: ' + (t < 1 ? 'أقل من طن' : ARN(t) + ' طن')]; },
  ask: 'تحط الكريستالة دي فين؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: d < 2.5 ? 0 : 0.25, walkSpeed: 0.6 }),
  init(C) {
    const { THREE } = C, R = C.rng(44);
    const pal = [0x8fe3ff, 0xeefbff, 0xffa8dc, 0xc3a8ff, 0xfff09a, 0x9dffd4];
    const geo = new THREE.CylinderGeometry(1, 1, 1, 6, 1); geo.translate(0, 0.5, 0);
    const tip = new THREE.ConeGeometry(1, 1, 6, 1); tip.translate(0, 0.5, 0);
    // the hero crystal + a cluster around it; each has its own start day, growth share and angle
    // [x, z, start day, growth share, lean, heading]  — the hero leans out over the road (towards -z)
    const spots = [[CX, CZ0, 0, 1, 0.9, 0], [CX + 1.2, CZ0 + 0.8, 0.3, 0.7, 0.5, 2.2], [CX - 1.4, CZ0 + 0.5, 0.6, 0.6, 0.6, -2.0], [CX + 0.4, CZ0 + 1.6, 1, 0.55, 0.35, 3.0]];
    for (let i = 0; i < 14; i++) spots.push([CX + (R() - 0.5) * 3, CZ0 + 0.5 + R() * 2, R() * 3, 0.35 + R() * 0.4, 0.2 + R() * 0.9, R() * 6.28, 1.5]);
    for (let i = 0; i < 46; i++) { const a = R() * 6.28, r = 3 + R() * 34; spots.push([CX + Math.cos(a) * r * 1.3, CZ0 + 6 + Math.sin(a) * r * 0.8, 1 + r * 0.35 + R() * 4, 0.35 + R() * 0.5, 0.2 + R() * 0.8, R() * 6.28]); }
    spots.forEach((s, i) => {
      const mat = new THREE.MeshPhongMaterial({ color: pal[i % pal.length], emissive: pal[i % pal.length], emissiveIntensity: 0.45, shininess: 120, specular: 0xffffff, transparent: true, opacity: 0.82, flatShading: true });
      const g = new THREE.Group(), body = new THREE.Mesh(geo, mat), cap = new THREE.Mesh(tip, mat); g.add(body); g.add(cap);
      g.position.set(s[0], 0.1, s[1]); g.rotation.order = 'YXZ'; g.rotation.set(-s[4], s[5], 0); C.scene.add(g);
      cr.push({ g, body, cap, born: s[2], share: s[3], fat: s[6] || 1.3 });
    });
  },
  update(C, st) {
    const L = LEN(st.d);
    for (const c of cr) {
      const l = Math.max(0, (L - c.born) * c.share + (c.born === 0 ? 0 : 0));
      c.g.visible = l > 0.05; if (!c.g.visible) continue;
      const w = Math.max(0.05, 0.07 * l * (c === cr[0] ? 1 : c.fat)), tl = 1.6 * w;
      c.body.scale.set(w, Math.max(0.01, l - tl), w); c.cap.scale.set(w, tl, w); c.cap.position.y = Math.max(0.01, l - tl);
    }
  },
});
