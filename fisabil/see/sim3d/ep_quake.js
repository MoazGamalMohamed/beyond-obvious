// FS-V «لو الزلزال زاد درجة كل يوم؟» — today a magnitude-1 quake nobody feels; every day it is one magnitude stronger.
// Facts (USGS Earthquake Hazards Program, "How much bigger is a magnitude 8.7 earthquake than a 5.8?" and "Earthquake
// facts & statistics"; Modified Mercalli scale): each whole step of magnitude releases about 32 times more energy
// (10^1.5) and shakes the ground about 10 times harder; quakes below magnitude 2.5 are usually not felt, and there are
// thousands of them around the world every day; magnitude 4 rattles windows and dishes; 6+ can damage buildings near the
// centre; the strongest earthquake ever recorded was magnitude 9.5 in Valdivia, Chile, on 22 May 1960.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';

const M = d => 1 + d;
const AMP = m => Math.min(0.55, 0.006 * Math.pow(10, 0.5 * (m - 3)));   // camera shake (m): ×10 per 2 steps, capped
const fmt = m => { const i = Math.floor(m + 1e-6), f = Math.round((m - i) * 10); return f === 0 || f === 10 ? AR(f === 10 ? i + 1 : i) : AR(i) + '٫' + AR(f); };
const sh = (t, s) => Math.sin(t * 11.3 + s) + 0.6 * Math.sin(t * 17.9 + 2 * s) + 0.35 * Math.sin(t * 27.1 + 3 * s);
let crack, dust, B0 = [];
export default makeEpisode({
  title: 'لو الزلزال زاد درجة كل يوم؟',
  hook: 'ده شكل المدينة في اليوم التاسع!',
  end: 8, hookShot: 'Q_ROAD', sound: 'rumble', reveal: 26.0,
  shots: Object.assign({}, SHOTS, {
    Q_ST: { p: [-40, 3.0, 11.0], p2: [-34, 3.0, 10.8], look: [20, 4, 2], fov: 58 },
    Q_WIN: { p: [-8, 6, 4], p2: [-6, 6.2, 3], look: [-2, 9, -14], fov: 55 },
    Q_ROAD: { p: [30, 9, 10], p2: [22, 8.5, 8], look: [-10, 1, -3], fov: 55 },
  }),
  stages: [
    [4.3, 8.0, 'Q_ST', 0, 0, 'النهارده: زلزال محدش حس بيه', 'بيحصل آلاف الزلازل الصغيرة دي كل يوم حوالين العالم'],
    [8.0, 11.5, 'Q_ST', 0, 2, 'كل يوم بيزيد درجة…', 'كل درجة = طاقة أكتر حوالي ٣٢ مرة!'],
    [11.5, 15.0, 'Q_WIN', 3, 3.6, 'الشبابيك بتترج!', ''],
    [15.0, 18.5, 'Q_ST', 4, 4.6, 'الناس حاسة بالأرض بتتهز…', 'والهزة نفسها أقوى ١٠ مرات مع كل درجة'],
    [18.5, 22.0, 'Q_ROAD', 5, 5.6, 'الشارع اتشقق!', ''],
    [22.0, 26.0, 'AER_LOW', 6, 7, 'العماير بتتمايل!', ''],
    [26.0, 30.0, 'Q_ROAD', 8, 8, 'درجة ٩!', 'أقوى زلزال اتسجل: ٩٫٥ في تشيلي سنة ١٩٦٠'],
    [30.0, 38.0, 'AER_LOW', 8, 8, 'وكل ده بدأ بهزة محدش حس بيها.', ''],
  ],
  num: d => fmt(M(d)),
  lbl: 'قوة الزلزال (ريختر)',
  day: d => 'اليوم ' + AR(Math.floor(d) + 1),
  stats: d => {
    const m = M(d), s = [];
    if (d >= 1) s.push('أقوى من امبارح ٣٢ مرة');
    s.push(m < 2.5 ? 'محدش بيحس بيه' : m < 4 ? 'حاجات خفيفة بتتهز' : m < 6 ? 'الكل حاسس بيه' : 'خطر على المباني');
    return s;
  },
  ask: 'حسيت بزلزال قبل كده؟',
  state: (d, t) => { const m = M(d); return { people: m < 7 ? 1 : 0.3, walkSpeed: m < 5 ? 1 : 3 }; },
  init(C) {
    const { THREE } = C;
    B0 = C.buildings.map(b => ({ b, ph: (b.x * 0.37 + b.z * 0.11) % 6.28, tilt: (Math.abs(Math.sin(b.x * 12.9 + b.z * 78.2)) < 0.12 && b.h < 30) ? (b.x % 2 ? 1 : -1) : 0 }));
    const tex = canvasTex(C, 512, (g, n) => {
      g.clearRect(0, 0, n, n); g.strokeStyle = '#1b1a1a'; g.lineCap = 'round'; const R = C.rng(9);
      for (let c = 0; c < 6; c++) { let x = R() * n, y = R() * n, a = R() * 6.3; g.lineWidth = 12 + R() * 8; g.beginPath(); g.moveTo(x, y);
        for (let k = 0; k < 26; k++) { a += (R() - 0.5) * 1.1; x += Math.cos(a) * 16; y += Math.sin(a) * 16; g.lineTo(x, y); if (R() < 0.12) { g.lineWidth = Math.max(5, g.lineWidth * 0.8); } }
        g.stroke(); }
    });
    tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(40, 1);
    crack = new THREE.Mesh(new THREE.PlaneGeometry(500, 24), new THREE.MeshBasicMaterial({ map: tex, transparent: true, opacity: 0, depthWrite: false }));
    crack.rotation.x = -Math.PI / 2; crack.position.set(0, 0.04, 0); C.scene.add(crack);
    const N = 5000, pos = new Float32Array(N * 3), R = C.rng(21); this_seed = [];
    for (let i = 0; i < N; i++) this_seed.push([-240 + R() * 480, R() < 0.6 ? -16 - R() * 30 : 12 + R() * 70, R(), R()]);
    dust = new THREE.Points(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(pos, 3)),
      new THREE.PointsMaterial({ color: 0xc9b08a, size: 3.5, transparent: true, opacity: 0, depthWrite: false }));
    dust.frustumCulled = false; C.scene.add(dust);
  },
  update(C, st) {
    const { THREE } = C, t = st.t, m = M(st.d), A = AMP(m), cam = C.camera;
    cam.position.x += A * sh(t, 0); cam.position.y += A * 0.6 * sh(t, 1.7); cam.rotation.z += A * 0.04 * sh(t, 3.1);
    const sway = Math.min(0.022, A * 0.05), perm = Math.max(0, Math.min(1, (m - 7.6) / 0.6)) * 0.05;
    for (const o of B0) {
      const { b } = o, a = sway * Math.sin(t * 4.1 + o.ph) + o.tilt * perm;
      b.m.rotation.z = a; b.m.position.x = b.x - (b.h / 2) * Math.sin(a); b.m.position.y = (b.h / 2) * Math.cos(a);
    }
    C.cars.forEach((c, i) => { c.position.y = Math.max(0, A * 0.5 * sh(t, i)); c.rotation.z = A * 0.08 * sh(t, i + 2); });
    C.trees.forEach((T, i) => { T.g.rotation.z = Math.min(0.12, A * 0.25) * Math.sin(t * 5 + i); });
    crack.material.opacity = Math.max(0, Math.min(1, (m - 5.5) / 0.5));
    crack.scale.set(1, 0.35 + 0.65 * Math.max(0, Math.min(1, (m - 5.5) / 2.5)), 1);
    const dk = Math.max(0, Math.min(1, (m - 7) / 1)), P = dust.geometry.attributes.position.array;
    dust.material.opacity = 0.55 * dk;
    for (let i = 0; i < this_seed.length; i++) { const [x, z, r, q] = this_seed[i], y = ((r * 30 + t * (1 + q)) % 30);
      P[i * 3] = x + 2 * Math.sin(t * 0.5 + i); P[i * 3 + 1] = y; P[i * 3 + 2] = z; }
    dust.geometry.attributes.position.needsUpdate = true;
    if (dk > 0) { const f = new THREE.Color(0xb3e1ff).lerp(new THREE.Color(0xd8c4a2), dk * 0.7); C.scene.fog.color.copy(f); C.scene.background = f; C.scene.fog.near = 60; C.scene.fog.far = 900 - 450 * dk; }
  },
});
let this_seed = [];
