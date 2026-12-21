// FS-V «لو قطر الملاهي طلع أعلى كل يوم؟» — a roller coaster in the park; its first hill gets 20 m higher every day.
// Physics: rolling down from height h with no friction, speed at the bottom v = sqrt(2 g h) (energy conservation):
//   10 m -> 50 km/h, 90 m -> 151 km/h, 210 m -> 231 km/h, 330 m -> 290 km/h, 390 m -> 315 km/h.
// Facts: Falcons Flight (Six Flags Qiddiya City, Saudi Arabia, opened 31 Dec 2025) is the tallest coaster, 163 m, and
// reaches ~250 km/h with a launch (park data); Eiffel Tower 330 m; a 30-storey block ~90 m (3 m a floor); Japan's
// Shinkansen run up to 320 km/h in service.
// Stage checks (h = 10 + 20 d): d4 90 m; d7.7 164 m > 163 m; d10 210 m; d16 330 m; d19 390 m (315 km/h ~ 320).
import { makeEpisode, AR, ARN, clamp } from './story.js';
import { SHOTS } from './shots.js';

const HT = d => 10 + 20 * d, KMH = h => Math.sqrt(2 * 9.81 * h) * 3.6, CZ = 40;
let rails, car, curve, supports, eif;
function track(C) {                                     // unit track (lift hill height 1), x from -1.2 .. 1.6
  const { THREE } = C, P = [[-1.3, 0.03], [-1.0, 0.03], [-0.55, 0.55], [-0.12, 1.0], [0.0, 1.0], [0.12, 0.9], [0.32, 0.1], [0.45, 0.04], [0.62, 0.5], [0.78, 0.52], [0.95, 0.1], [1.08, 0.05], [1.2, 0.25], [1.32, 0.26], [1.45, 0.06], [1.65, 0.03]];
  return new THREE.CatmullRomCurve3(P.map(([x, y], i) => new THREE.Vector3(x, y, 0.06 * Math.sin(i * 0.9))), false, 'catmullrom', 0.3);
}
function view(d, t) {
  const H = HT(d), sw = Math.sin(t * 0.22) * H * 0.05;
  const p = [-H * 0.25 + sw, H * 0.35 + 2, CZ + 25 + H * 1.55];
  return { p, p2: p, look: [H * 0.15, H * 0.45, CZ], fov: 58 };
}
export default makeEpisode({
  title: 'لو قطر الملاهي طلع أعلى كل يوم؟',
  hook: 'ده قطر الملاهي… بعد ٢٠ يوم!',
  end: 20, hookShot: 'AER_MID', sound: 'wind', reveal: 26.0,
  shots: SHOTS,
  stages: [
    [4.3, 8.0, '', 0, 0, 'النهارده: قطر ملاهي صغير.', 'نازل من ١٠ متر… حوالي ٥٠ كيلو في الساعة'],
    [8.0, 11.5, '', 0, 2, 'كل يوم أول طلعة بتعلى ٢٠ متر.', ''],
    [11.5, 15.0, '', 4, 6, 'أعلى من عمارة ٣٠ دور!', ''],
    [15.0, 18.5, '', 7.7, 9, 'أعلى من أعلى قطر ملاهي في الدنيا!', 'فالكونز فلايت في السعودية: ١٦٣ متر'],
    [18.5, 22.0, '', 10, 13, 'في النزلة: أكتر من ٢٣٠ كيلو في الساعة!', 'كل ما تطلع أعلى… تنزل أسرع'],
    [22.0, 26.0, '', 16, 17, 'أعلى من برج إيفل!', 'برج إيفل ٣٣٠ متر'],
    [26.0, 30.0, '', 19, 19.6, 'قد سرعة القطر الطلقة!', 'القطر الطلقة في اليابان لحد ٣٢٠ كيلو'],
    [30.0, 38.0, '', 19.6, 20, 'النزلة لوحدها حوالي ١٠ ثواني!', 'زي ما تقع من فوق عمارة ١٣٠ دور'],
  ],
  num: d => ARN(HT(d)) + ' متر',
  lbl: 'ارتفاع أول طلعة',
  stats: d => ['السرعة تحت: ' + ARN(KMH(HT(d))) + ' كيلو/ساعة'],
  ask: 'تركب… ولا تتفرج من تحت؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: (d, t) => ({ shot: view(d, t), k: 0, people: 0.8, walkSpeed: 0.6 }),
  init(C) {
    const { THREE } = C;
    curve = track(C);
    const geo = new THREE.TubeGeometry(curve, 400, 0.006, 6, false);
    rails = new THREE.Group();
    for (const dz of [-0.012, 0.012]) { const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: 0xff2d55, roughness: 0.4 })); m.position.z = dz; rails.add(m); }
    const spine = new THREE.Mesh(new THREE.TubeGeometry(curve, 400, 0.01, 8, false), new THREE.MeshStandardMaterial({ color: 0xffd23a, roughness: 0.4 })); spine.position.y = -0.012; rails.add(spine);
    // white supports every few metres down to the ground
    supports = new THREE.Group();
    for (let i = 0; i <= 80; i++) { const p = curve.getPointAt(i / 80); if (p.y < 0.05) continue;
      const s = new THREE.Mesh(new THREE.CylinderGeometry(0.004, 0.006, p.y, 6), new THREE.MeshStandardMaterial({ color: 0xf4f6fa })); s.position.set(p.x, p.y / 2 - 0.012, p.z); supports.add(s);
      if (i % 3 === 0 && p.y > 0.2) for (let k = 1; k < 4; k++) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.003, 0.003, 0.05), new THREE.MeshStandardMaterial({ color: 0xf4f6fa })); b.position.set(p.x, p.y * k / 4, p.z); supports.add(b); } }
    rails.add(supports);
    rails.position.set(0, 0, CZ); C.scene.add(rails);
    // the train: 5 cars (2.6 m each, drawn bigger on tall days so it stays visible), riders' heads
    car = new THREE.Group(); const cols = [0x1e88e5, 0xffd23a, 0x7cf07c, 0xff8ad8, 0xff9f1a];
    for (let k = 0; k < 5; k++) { const c = new THREE.Group(); const b = new THREE.Mesh(new THREE.BoxGeometry(2.4, 0.9, 1.6), new THREE.MeshStandardMaterial({ color: cols[k], roughness: 0.4 })); b.position.y = 0.6; c.add(b);
      for (const z of [-0.4, 0.4]) { const h = new THREE.Mesh(new THREE.SphereGeometry(0.22, 10, 8), new THREE.MeshStandardMaterial({ color: 0xc98b5e })); h.position.set(0, 1.3, z); c.add(h); }
      car.add(c); }
    C.scene.add(car);
    const sh = new THREE.Shape(); [[-0.38, 0], [-0.2, 0], [-0.1, 0.17], [0.1, 0.17], [0.2, 0], [0.38, 0], [0.16, 0.2], [0.07, 0.45], [0.03, 0.75], [0.006, 1], [-0.006, 1], [-0.03, 0.75], [-0.07, 0.45], [-0.16, 0.2]].forEach(([x, y], i) => i ? sh.lineTo(x, y) : sh.moveTo(x, y));
    const eg = new THREE.ShapeGeometry(sh); eg.scale(330, 330, 1);
    eif = new THREE.Mesh(eg, new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.6, depthTest: false, depthWrite: false })); eif.renderOrder = 5; C.scene.add(eif);
  },
  update(C, st) {
    const { THREE } = C, H = HT(st.d), t = st.t;
    rails.scale.set(H, H, Math.max(H, 60));
    // the train: crawls up the lift hill, then runs with v = sqrt(2 g (H - y)); a 1D march along the track
    // in every stage the train tops the hill ~1.2 s in and dives into the valley (keeps it in the frame)
    const L = curve.getLength() * H, ST = [0, 4.3, 8, 11.5, 15, 18.5, 22, 26, 30, 38];
    let a = 0, b = 4.3; for (let i = 0; i < ST.length - 1; i++) if (t >= ST[i] && t < ST[i + 1]) { a = ST[i]; b = ST[i + 1]; }
    const u = (t - a) / (b - a), s = u < 0.3 ? 0.17 + 0.09 * (u / 0.3) : 0.26 + 0.26 * Math.pow((u - 0.3) / 0.7, 1.3);
    const sc = Math.max(1, H / 35);
    car.children.forEach((c, k) => { const sk = clamp(s - k * 2.7 * sc / L, 0, 1), p = curve.getPointAt(sk), tg = curve.getTangentAt(sk);
      c.position.set(p.x * H, p.y * H + 0.2 * sc, CZ + p.z * Math.max(H, 60)); c.rotation.set(0, 0, Math.atan2(tg.y, tg.x)); c.scale.setScalar(sc); c.visible = true; });
    eif.visible = t >= 22 && t < 26; eif.position.set(0.38 * H, 0, CZ);
    for (const b of C.buildings) b.m.visible = !(b.z > 60);
    for (const tr of C.trees) { const p = tr.g.position; if (p.z > 12 && p.x > -1.35 * H && p.x < 1.7 * H) tr.g.visible = false; }
    const dist = H * 1.7 + 30;
    C.camera.far = dist * 5 + 3000; C.camera.updateProjectionMatrix();
    C.scene.fog.near = Math.max(200, dist * 1.3); C.scene.fog.far = Math.max(1200, dist * 5);
  },
});
