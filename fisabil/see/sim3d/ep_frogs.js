// FS-V «لو السما مطرت ضفادع؟» — a frog rain that never stops: one new layer of frogs (8 cm) a day.
// Facts: June 2005, Odzaci (Serbia): thousands of small frogs fell in a storm (widely reported); waterspouts can lift
// small animals from ponds and drop them far away (Met Office, "can it rain frogs"). A common frog ~ 6-9 cm.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, canvasTex, frogGeo } from './mech.js';

let carpet, drops, hop, hopS = [];
const LAYER = 0.08, H = d => LAYER * d;              // height of the frog carpet (m)
const N_HOP = 3500;
export default makeEpisode({
  title: 'لو السما مطرت ضفادع؟',
  hook: 'ده شكل المدينة بعد ٤٠ يوم!',
  end: 40, hookShot: 'HOOK', shots: Object.assign({}, SHOTS, { HOOK: { p: [-24, 6.5, 16], p2: [-20, 6, 14], look: [8, 2.5, -6], fov: 55 } }), sound: 'rain', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: يوم عادي', 'صربيا ٢٠٠٥: آلاف الضفادع نزلت مع المطر'],
    [8.0, 11.5, 'STREET', 0, 0.3, 'أول ضفدع نزل من السما!', 'الضفدع طوله حوالي ٨ سم'],
    [11.5, 15.0, 'ROAD', 0.3, 3, 'الشارع اتملى ضفادع.', 'الإعصار فوق البحيرة بيشفط الضفادع ويرميها بعيد'],
    [15.0, 18.5, 'FACADE', 3, 12, 'العربيات بتغرق في الضفادع.', 'العربية طولها ١.٥ م'],
    [18.5, 22.0, 'AER_LOW', 12, 22, 'المدينة كلها بقت خضرا.', ''],
    [22.0, 26.0, 'AER_MID', 22, 38, 'الدور الأرضي اختفى!', 'الدور الواحد ٣ م'],
    [26.0, 30.0, 'AER_MID', 38, 40, 'والضفادع لسه بتنزل…', ''],
    [30.0, 38.0, 'HOOK', 40, 40, 'المدينة بقت بركة ضفادع!', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(+H(d).toFixed(1)) + ' م',
  lbl: 'ارتفاع الضفادع في الشارع',
  stats: d => {
    const s = ['عدد الضفادع: ' + (d < 0.01 ? 'صفر' : bigWords(Math.round(270000 * 200 * Math.max(d, 0.0005))))];
    if (d >= 0.3) s.push('مفيش مكان تحط رجلك');
    if (d >= 3) s.push('العربيات مش بتتحرك');
    return s;
  },
  ask: 'كنت هتخرج من البيت يوم كام؟',
  state: d => ({ people: d < 0.3 ? 1 : d < 2 ? 0.3 : 0, walkSpeed: d > 0.05 ? 2 : 1 }),
  init(C) {
    const { THREE } = C, geo = frogGeo(C), mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.45, flatShading: true });
    carpet = fill(C, {
      color: 0xffffff, rough: 0.6, amp: 0.05, wl: 0.4, speed: 0.6,
      tex: () => canvasTex(C, 256, (g, n) => {
        g.fillStyle = '#2f8f3a'; g.fillRect(0, 0, n, n); const R = C.rng(3);
        for (let i = 0; i < 220; i++) {
          const x = R() * n, y = R() * n, a = R() * 6.3, s = 9 + R() * 5;
          g.fillStyle = ['#4cc15a', '#3fb54a', '#6bd46f', '#2f9e3e'][i % 4];
          g.beginPath(); g.ellipse(x, y, s, s * 0.7, a, 0, 6.3); g.fill();
          g.fillStyle = '#fff'; for (const k of [-1, 1]) { g.beginPath(); g.arc(x + Math.cos(a) * s * 0.7 - Math.sin(a) * k * 4, y + Math.sin(a) * s * 0.7 + Math.cos(a) * k * 4, 2.6, 0, 6.3); g.fill(); }
          g.fillStyle = '#111'; for (const k of [-1, 1]) { g.beginPath(); g.arc(x + Math.cos(a) * s * 0.8 - Math.sin(a) * k * 4, y + Math.sin(a) * s * 0.8 + Math.cos(a) * k * 4, 1.2, 0, 6.3); g.fill(); }
        }
      }), rep: 400,
    });
    drops = rain(C, { N: 900, box: 40, height: 40, speed: 12, size: 1.6, geo, mat });
    hop = new THREE.InstancedMesh(geo, mat, N_HOP); hop.frustumCulled = false; C.scene.add(hop);
    const R = C.rng(44);
    for (let i = 0; i < N_HOP; i++) hopS.push([R(), R(), R(), R()]);
  },
  update(C, st) {
    const { THREE } = C, h = H(st.d);
    carpet.set(h > 0.1 ? h : 0, st.t);
    drops.set(st.d < 0.005 ? 0 : Math.min(1, 0.15 + st.d / 3), st.t, h, 1);
    // frogs hopping on top of the carpet, around the camera
    const cp = C.camera.position, n = Math.floor(N_HOP * Math.min(1, st.d / 1.5)), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3();
    const box = Math.max(30, Math.min(160, cp.y * 2));
    for (let i = 0; i < N_HOP; i++) {
      const r = hopS[i];
      if (i >= n) { m4.makeScale(0, 0, 0); hop.setMatrixAt(i, m4); continue; }
      const ph = (st.t * (0.6 + r[3]) + r[0] * 7) % 1, jump = ph < 0.3 ? Math.sin(ph / 0.3 * Math.PI) * 0.25 : 0;
      const head = r[2] * 6.3, x = cp.x + (r[0] - 0.5) * box + Math.cos(head) * st.t * 0.4, z = cp.z - box * 0.35 + (r[1] - 0.5) * box + Math.sin(head) * st.t * 0.4;
      q.setFromAxisAngle(new THREE.Vector3(0, 1, 0), -head); s.setScalar(1.6);
      m4.compose(v.set(x, h + jump, z), q, s); hop.setMatrixAt(i, m4);
    }
    hop.instanceMatrix.needsUpdate = true;
    // a grey storm sky while it rains
    const k = Math.min(1, st.d * 2) * 0.55;
    C.scene.fog.color.lerp(new THREE.Color(0x8a96a3), k); C.scene.background = C.scene.fog.color;
    C.sun.intensity = 2.5 * (1 - 0.45 * k);
  },
});
