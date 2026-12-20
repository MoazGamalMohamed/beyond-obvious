// FS-V «لو الشوارع اتملت كور ملونة؟» — ball-pit balls fill the city, 1 m higher every day.
// Facts: ball-pit balls ~7 cm across, a few grams each; random packing ~64 % -> ~3,500 balls per m³,
// only ~30 kg per m³ (water: 1,000 kg) -> a person can't float on them, you sink (granular "fluid").
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { fill, canvasTex } from './mech.js';

let pit, top, tS = [];
const N_TOP = 2600, COLS = [0xff3b3b, 0xffd60a, 0x2ec4f1, 0x37d67a, 0xff7ad9, 0xff9f1c, 0x9b5de5];
export default makeEpisode({
  title: 'لو الشوارع اتملت كور ملونة؟',
  hook: 'ده شكل المدينة بعد ٤٠ يوم!',
  end: 40, hookShot: 'AER_LOW', shots: SHOTS, sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: شوارع عادية', 'كورة الملاهي قطرها حوالي ٧ سم'],
    [8.0, 11.5, 'STREET', 0, 0.5, 'الكور طالعة من كل حتة!', ''],
    [11.5, 15.0, 'ROAD', 0.5, 2, 'العربيات بتغطس في الكور.', 'المتر المكعب فيه حوالي ٣٬٥٠٠ كورة'],
    [15.0, 18.5, 'FACADE', 2, 7, 'مش هتعرف تعوم… هتغطس!', 'متر الكور وزنه ٣٠ كيلو بس… والمية ١٬٠٠٠'],
    [18.5, 22.0, 'AER_LOW', 7, 15, 'الدور التاني اختفى.', 'الدور الواحد ٣ م'],
    [22.0, 26.0, 'AER_MID', 15, 30, 'المدينة بقت ملاهي عملاقة!', ''],
    [26.0, 30.0, 'AER_HI', 30, 40, 'بس أطول العمارات لسه باينة.', ''],
    [30.0, 38.0, 'AER_LOW', 40, 40, 'مين ينزل الأول؟', ''],
  ],
  num: d => d < 0.995 ? AR(Math.round(d * 100)) + ' سم' : AR(Math.floor(d + 1e-6)) + ' م',
  lbl: 'ارتفاع الكور في الشارع',
  stats: d => {
    const s = ['عدد الكور: ' + (d < 0.005 ? 'صفر' : bigWords(270000 * d * 3500))];
    if (d >= 0.5) s.push('العربيات واقفة');
    if (d >= 2) s.push('الناس في البلكونات');
    return s;
  },
  ask: 'كنت هتنط من أنهي دور؟',
  state: d => ({ people: d < 0.3 ? 1 : 0, walkSpeed: d > 0.05 ? 0.4 : 1 }),
  init(C) {
    const { THREE } = C;
    pit = fill(C, {
      color: 0xffffff, rough: 0.35, amp: 0.06, wl: 0.3, speed: 0.4,
      tex: () => canvasTex(C, 256, (g, n) => {
        const R = C.rng(6);
        for (let i = 0; i < 40; i++) { g.fillStyle = '#' + COLS[i % COLS.length].toString(16).padStart(6, '0'); g.fillRect(R() * n - 20, R() * n - 20, 60, 60); }
        for (let i = 0; i < 900; i++) { const x = R() * n, y = R() * n, r = 8, c = '#' + COLS[i % COLS.length].toString(16).padStart(6, '0');
          const gr = g.createRadialGradient(x - 3, y - 3, 1, x, y, r); gr.addColorStop(0, '#ffffff'); gr.addColorStop(0.25, c); gr.addColorStop(1, c);
          g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, 6.3); g.fill(); }
      }), rep: 260,
    });
    pit.mesh.material.map.anisotropy = C.renderer.capabilities.getMaxAnisotropy();
    top = new THREE.InstancedMesh(new THREE.SphereGeometry(0.035, 12, 9), new THREE.MeshStandardMaterial({ roughness: 0.3 }), N_TOP);
    top.frustumCulled = false; top.castShadow = true; C.scene.add(top);
    const R = C.rng(17), c = new THREE.Color();
    for (let i = 0; i < N_TOP; i++) { tS.push([R(), R(), R(), R()]); top.setColorAt(i, c.setHex(COLS[i % COLS.length])); }
  },
  update(C, st) {
    const { THREE } = C, h = st.d;
    pit.set(h > 0.02 ? h + 0.08 : 0, st.t);
    // loose balls bouncing on top, around the camera (scale 2 so they read from far)
    const cp = C.camera.position, box = Math.max(10, Math.min(120, (cp.y - h) * 1.8)), sc = Math.max(1, box / 25);
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3();
    const n = h < 0.005 ? 0 : N_TOP;
    for (let i = 0; i < N_TOP; i++) {
      const r = tS[i];
      if (i >= n) { m4.makeScale(0, 0, 0); top.setMatrixAt(i, m4); continue; }
      const b = Math.abs(Math.sin(st.t * (2 + r[3] * 3) + r[0] * 9)) * 0.08 * sc;
      m4.compose(v.set(cp.x + (r[0] - 0.5) * box, h + 0.03 * sc + b, cp.z - box * 0.45 + (r[1] - 0.5) * box), q, s.setScalar(sc)); top.setMatrixAt(i, m4);
    }
    top.instanceMatrix.needsUpdate = true;
  },
});
