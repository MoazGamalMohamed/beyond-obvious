// FS-V «لو كل حبة ذرة في المدينة فرقعت فشار؟» — popcorn falls and piles up, 1 m higher a day.
// Facts: a kernel pops at about 180 °C, when the water inside turns to steam and bursts the hull (Virot & Ponomarenko,
// J. R. Soc. Interface 2015); popped, it takes up roughly 30-40 times the kernel's volume.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, canvasTex, merged } from './mech.js';

let pile, drops, loose, lS = [];
const NL = 2500;
export default makeEpisode({
  title: 'لو السما مطرت فشار؟',
  hook: 'ده شكل المدينة بعد ٤٠ يوم!',
  end: 40, hookShot: 'AER_LOW', shots: SHOTS, sound: 'rain', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: يوم عادي', 'حبة الذرة بتفرقع على حوالي ١٨٠ درجة'],
    [8.0, 11.5, 'STREET', 0, 0.4, 'السما بتمطر فشار!', 'الفشار بياخد مكان ٣٠ ضعف حبة الدرة'],
    [11.5, 15.0, 'ROAD', 0.4, 2, 'العربيات غطست في الفشار.', 'العربية طولها ١.٥ م'],
    [15.0, 18.5, 'FACADE', 2, 7, 'الشبابيك اتقفلت بالفشار.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 7, 15, 'المدينة بقت علبة فشار عملاقة!', ''],
    [22.0, 26.0, 'AER_MID', 15, 30, 'الفشار عدى العمارات العادية.', ''],
    [26.0, 30.0, 'AER_MID', 30, 40, 'بس أطول الأبراج باينة.', ''],
    [30.0, 38.0, 'AER_LOW', 40, 40, 'محتاجين فيلم طويل جدًا!', ''],
  ],
  num: d => d < 0.995 ? AR(Math.round(d * 100)) + ' سم' : AR(Math.floor(d + 1e-6)) + ' م',
  lbl: 'ارتفاع الفشار',
  stats: d => {
    const s = [d < 0.2 ? 'الناس بتاكل' : 'الناس شبعت'];
    if (d >= 0.4) s.push('الطرق مقفولة');
    if (d >= 7) s.push('ريحة زبدة في كل حتة');
    return s;
  },
  ask: 'بتحب الفشار مالح ولا بالكراميل؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: d < 0.3 ? 1 : 0, walkSpeed: d > 0.05 ? 1.8 : 1 }),
  init(C) {
    const { THREE } = C;
    const W = 0xfff4d6, Y = 0xf3c96b;               // a popped kernel: a few puffy lumps
    const geo = merged(C, [
      [new THREE.IcosahedronGeometry(0.012, 1), W, { p: [0, 0, 0] }], [new THREE.IcosahedronGeometry(0.01, 1), W, { p: [0.012, 0.004, 0.002] }],
      [new THREE.IcosahedronGeometry(0.009, 1), W, { p: [-0.006, 0.01, 0.008] }], [new THREE.IcosahedronGeometry(0.008, 1), W, { p: [0.002, -0.006, -0.011] }],
      [new THREE.IcosahedronGeometry(0.005, 0), Y, { p: [-0.012, -0.004, 0] }],
    ]);
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.9, flatShading: true });
    drops = rain(C, { N: 1200, box: 40, height: 40, speed: 5, size: 3, geo, mat });
    loose = new THREE.InstancedMesh(geo, mat, NL); loose.frustumCulled = false; C.scene.add(loose);
    const R = C.rng(3); for (let i = 0; i < NL; i++) lS.push([R(), R(), R(), R()]);
    pile = fill(C, { color: 0xffffff, rough: 0.95, amp: 0.1, wl: 0.35, speed: 0,
      tex: () => canvasTex(C, 256, (g, n) => {
        g.fillStyle = '#c9a25a'; g.fillRect(0, 0, n, n); const R2 = C.rng(5);
        for (let i = 0; i < 700; i++) { const x = R2() * n, y = R2() * n;
          for (let k = 0; k < 4; k++) { const r = 3 + R2() * 4; const gr = g.createRadialGradient(x - 1, y - 1, 0.5, x, y, r);
            gr.addColorStop(0, '#fffdf3'); gr.addColorStop(1, R2() < 0.15 ? '#e8b85a' : '#f3e3c0'); g.fillStyle = gr;
            g.beginPath(); g.arc(x + (R2() - 0.5) * 7, y + (R2() - 0.5) * 7, r, 0, 6.3); g.fill(); } }
      }), rep: 220 });
    pile.mesh.material.map.anisotropy = C.renderer.capabilities.getMaxAnisotropy();
  },
  update(C, st) {
    const { THREE } = C, h = st.d;
    pile.set(h > 0.03 ? h + 0.1 : 0, st.t);
    drops.set(st.d < 0.003 ? 0 : 0.6, st.t, h, 1);
    const cp = C.camera.position, box = Math.max(8, Math.min(90, (cp.y - h) * 1.6)), sc = Math.max(3, box / 6);
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3();
    for (let i = 0; i < NL; i++) {
      const r = lS[i];
      if (h < 0.01) { m4.makeScale(0, 0, 0); loose.setMatrixAt(i, m4); continue; }
      q.setFromAxisAngle(v.set(r[1], r[2], r[3]).normalize(), r[0] * 6);
      m4.compose(v.set(cp.x + (r[0] - 0.5) * box, h + 0.01 * sc, cp.z - box * 0.45 + (r[1] - 0.5) * box), q, s.setScalar(sc)); loose.setMatrixAt(i, m4);
    }
    loose.instanceMatrix.needsUpdate = true;
  },
});
