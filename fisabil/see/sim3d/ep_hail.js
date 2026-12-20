// FS-V «لو حبة البرد كبرت سنتي كل يوم؟» — every day the hailstones are 1 cm wider.
// Facts: record hailstone (USA): Vivian, South Dakota, 23 July 2010, 20 cm across, 0.88 kg (NOAA/NWS).
// Everyday sizes: marble ~1.5 cm, ping-pong ball 4 cm, tennis ball 6.7 cm, football 22 cm.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { rain, fill, canvasTex } from './mech.js';

let drops, layer, lying, lyS = [], cabs = [], crack;
const N_LY = 1800;
const D = d => 1 + d;                                // hailstone diameter (cm)
const thing = c => c < 1.6 ? 'قد حبة الحمص' : c < 4 ? 'قد البلية' : c < 6.7 ? 'قد كورة بينج بونج' : c < 20 ? 'قد كورة التنس'
  : c < 22 ? 'قد الرقم القياسي!' : c < 50 ? 'أكبر من كورة القدم' : 'قد كرسي';
export default makeEpisode({
  title: 'لو حبة البرد كبرت سنتي كل يوم؟',
  hook: 'ده شكل المدينة بعد ٦٠ يوم!',
  end: 60, hookShot: 'HOOK', sound: 'rain', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { HOOK: { p: [-30, 9, 20], p2: [-26, 8.5, 18], look: [6, 3, -8], fov: 55 } }),
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: برد صغير قد الحمص', 'أكبر حبة برد اتسجلت: ٢٠ سم (أمريكا ٢٠١٠)'],
    [8.0, 11.5, 'STREET', 0, 3, 'كل يوم الحبة أكبر سنتي…', ''],
    [11.5, 15.0, 'ROAD', 3, 7, 'قد كورة التنس: إزاز العربيات بيتكسر.', 'كورة التنس ٦.٧ سم'],
    [15.0, 18.5, 'ROAD', 7, 19, 'كسرت الرقم القياسي!', 'حبة الرقم القياسي وزنها حوالي ٩٠٠ جرام'],
    [18.5, 22.0, 'HOOK', 19, 30, 'أكبر من كورة القدم!', 'كورة القدم ٢٢ سم'],
    [22.0, 26.0, 'FACADE', 30, 45, 'السقف مش مستحمل.', ''],
    [26.0, 30.0, 'AER_LOW', 45, 60, 'الشوارع بقت ملعب تلج.', ''],
    [30.0, 38.0, 'HOOK', 60, 60, 'حبة البرد قد كرسي!', ''],
  ],
  num: d => AR(Math.floor(D(d) + 1e-6)) + ' سم',
  lbl: 'قطر حبة البرد',
  day: null,
  stats: d => {
    const c = D(d), s = [thing(c)];
    if (c >= 6.7) s.push('إزاز العربيات اتكسر');
    if (c >= 30) s.push('الأسقف بتتخرم');
    return s;
  },
  ask: 'كنت هتستخبى فين؟',
  state: d => ({ people: d < 2 ? 0.4 : 0, walkSpeed: 2.4 }),
  init(C) {
    const { THREE } = C;
    const mat = new THREE.MeshPhysicalMaterial({ color: 0xeaf6ff, roughness: 0.25, transmission: 0, clearcoat: 1, emissive: 0x9fc9e6, emissiveIntensity: 0.35, flatShading: true });
    drops = rain(C, { N: 1600, box: 45, height: 45, speed: 30, size: 1, geo: new THREE.IcosahedronGeometry(0.5, 1), mat });
    lying = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.5, 1), mat, N_LY); lying.frustumCulled = false; lying.castShadow = true; C.scene.add(lying);
    const R = C.rng(12); for (let i = 0; i < N_LY; i++) lyS.push([R(), R(), R(), R()]);
    crack = canvasTex(C, 128, (g, n) => {
      g.fillStyle = '#d9ecf8'; g.fillRect(0, 0, n, n); g.strokeStyle = '#ffffff'; g.lineWidth = 2; const R2 = C.rng(4);
      for (let k = 0; k < 3; k++) { const cx = R2() * n, cy = R2() * n;
        for (let i = 0; i < 9; i++) { g.beginPath(); g.moveTo(cx, cy); let x = cx, y = cy; const a = R2() * 6.3;
          for (let j = 0; j < 5; j++) { x += Math.cos(a + (R2() - 0.5)) * 12; y += Math.sin(a + (R2() - 0.5)) * 12; g.lineTo(x, y); } g.stroke(); } }
    });
    crack.colorSpace = THREE.SRGBColorSpace;
    for (const car of C.cars) { const cab = car.children[1]; cabs.push([cab, cab.material, cab.material.clone()]); cabs[cabs.length - 1][2].map = crack; cabs[cabs.length - 1][2].color.set(0xffffff); }
    layer = fill(C, { color: 0xffffff, rough: 0.5, amp: 0.04, wl: 0.6, speed: 0,
      tex: () => canvasTex(C, 256, (g, n) => {
        g.fillStyle = '#cfe2ef'; g.fillRect(0, 0, n, n); const R = C.rng(8);
        for (let i = 0; i < 260; i++) { const x = R() * n, y = R() * n, r = 5 + R() * 9;
          const gr = g.createRadialGradient(x - r * 0.3, y - r * 0.3, 1, x, y, r); gr.addColorStop(0, '#ffffff'); gr.addColorStop(1, '#a9c6da');
          g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, 6.3); g.fill(); }
      }), rep: 300,
    });
  },
  update(C, st) {
    const { THREE } = C, c = D(st.d) / 100;          // diameter in metres
    drops.set(st.t < 4.3 && st.t > 3 ? 0 : 0.35 + 0.65 * Math.min(1, st.d / 10), st.t, 0, Math.max(c, 0.02));
    const gy = Math.min(0.6, 0.04 + st.d * 0.01);
    layer.set(gy + 0.1, st.t);
    const cp = C.camera.position, box = Math.max(40, Math.min(140, cp.y * 2.2)), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), sc = new THREE.Vector3();
    const n = Math.floor(N_LY * Math.min(1, 0.25 + st.d / 6));
    for (let i = 0; i < N_LY; i++) {
      const r = lyS[i];
      if (i >= n) { m4.makeScale(0, 0, 0); lying.setMatrixAt(i, m4); continue; }
      const sz = Math.max(c, 0.02) * (0.7 + 0.6 * r[3]);
      q.setFromAxisAngle(v.set(r[0], r[1], r[2]).normalize(), r[3] * 6);
      m4.compose(v.set(cp.x + (r[0] - 0.5) * box, gy + sz * 0.4, cp.z - box * 0.4 + (r[1] - 0.5) * box), q, sc.setScalar(sz)); lying.setMatrixAt(i, m4);
    }
    lying.instanceMatrix.needsUpdate = true;
    for (const [cab, m0, m1] of cabs) cab.material = D(st.d) >= 6.7 ? m1 : m0;
    const k = 0.5;
    C.scene.fog.color.lerp(new THREE.Color(0x7d8a99), k); C.scene.background = C.scene.fog.color;
    C.sun.intensity = 1.6;
  },
});
