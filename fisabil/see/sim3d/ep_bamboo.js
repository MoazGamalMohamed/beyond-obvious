// FS-V «لو البامبو طلع في الجنينة؟» — a bamboo grove sprouts in the park and grows at the record rate every day.
// Facts: some bamboo species grow up to 91 cm in one day, the fastest-growing plants (Guinness World Records, "fastest
// growing plant"), i.e. about 4 cm an hour; a moso bamboo culm (Phyllostachys edulis) reaches its full height of
// 20+ m in about two months and never grows taller after that (Song et al., Plant Physiology 2016 review; INBAR);
// bamboo is a grass, not a tree. Here every culm keeps the record pace (up to 91 cm/day) for 30 days → ~27 m.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { merged } from './mech.js';

const RATE = 0.91, SEG = 0.5, NSEG = 60, H = d => Math.max(0.3, RATE * d);
let cul = [], segIM, tipIM, leafIM, NC = 0;
export default makeEpisode({
  title: 'لو البامبو طلع في الجنينة؟',
  hook: 'ده شكل الجنينة بعد ٣٠ يوم!',
  end: 30, hookShot: 'BB_WIDE', sound: 'birds', reveal: 22.0,
  shots: Object.assign({}, SHOTS, {
    BB0: { p: [-23.5, 0.9, 45.5], p2: [-23.0, 0.9, 45.0], look: [-20, 0.35, 40.5], fov: 50, wob: 0.03 },
    BB_PPL: { p: [-34, 2.2, 58], p2: [-31, 2.3, 55], look: [-20, 2, 42], fov: 55 },
    BB_UP: { p: [-22, 1.6, 47], p2: [-21.5, 1.6, 46.5], look: [-19, 22, 36], fov: 72 },
    BB_LAMP: { p: [-5, 2.2, -2], p2: [-8, 2.3, -2.5], look: [-30, 8, -11], fov: 62 },
    BB_WIDE: { p: [52, 20, 70], p2: [48, 20, 67], look: [-25, 12, 0], fov: 58 },
    BB_SW: { p: [-42, 1.6, 6.2], p2: [-39, 1.6, 6.2], look: [-28, 2.2, 14], fov: 58 },
  }),
  stages: [
    [4.3, 8.0, 'BB0', 0, 0, 'النهارده: براعم بامبو في الجنينة', 'البامبو مش شجرة… ده نوع من النجيل!'],
    [8.0, 11.5, 'BB_PPL', 0, 3, 'كل يوم بيطول حوالي متر!', 'أسرع نبات في العالم: لحد ٩١ سم في اليوم'],
    [11.5, 15.0, 'BB_SW', 3, 7, 'أطول من الناس!', ''],
    [15.0, 18.5, 'BB_UP', 7, 12, 'غابة بامبو في نص المدينة!', 'يعني حوالي ٤ سم كل ساعة… تقدر تشوفه بيطول'],
    [18.5, 22.0, 'BB_LAMP', 12, 20, 'أعلى من أعمدة النور!', ''],
    [22.0, 26.0, 'BB_WIDE', 20, 30, 'وصل الدور السادس!', ''],
    [26.0, 30.0, 'BB_WIDE', 30, 30, '٢٧ متر في شهر واحد!', 'في الحقيقة بيقف عن الطول بعد شهرين تقريبًا'],
    [30.0, 38.0, 'BB_UP', 30, 30, 'وكل ده بدأ ببراعم صغيرة.', ''],
  ],
  num: d => { const h = H(d); return h < 1 ? AR(Math.round(h * 100)) + ' سم' : AR(Math.round(h)) + ' متر'; },
  lbl: 'طول البامبو',
  day: d => 'اليوم ' + AR(Math.floor(d)),
  stats: d => {
    const s = ['بيطول: ٩١ سم في اليوم'];
    const f = Math.floor(H(d) / 3);
    if (f >= 1) s.push('قد ' + AR(f) + (f === 1 ? ' دور' : f <= 10 ? ' أدوار' : ' دور'));
    return s;
  },
  ask: 'تفتكر البامبو ده يكفي كام باندا؟',
  state: d => ({ people: 1, walkSpeed: 0.6 }),
  init(C) {
    const { THREE } = C, R = C.rng(57);
    const add = (x, z, r) => cul.push([x, z, r, 0.09 + 0.05 * R(), R() * 6.3]);
    add(-20, 40.5, 1); add(-19.4, 40.1, 0.97); add(-20.5, 39.8, 0.98); add(-19.8, 39.3, 0.96);   // hero clump at the camera
    for (let i = 0; i < 520; i++) {                         // grove: ellipse in the park, denser in the middle
      const a = R() * 6.283, q = Math.sqrt(R()), x = -20 + Math.cos(a) * q * 42, z = 42 + Math.sin(a) * q * 20;
      if (Math.hypot(x + 21, z - 47) < 3.5) continue;          // keep the camera spot clear
      add(x, z, 0.78 + 0.2 * R());
    }
    for (let x = -150; x < 150; x += 5 + R() * 4) add(x, 11.2 + R() * 0.8, 0.75 + 0.2 * R());   // shoots along the sidewalk
    for (const lx of [-72, -48, -24, 0]) for (let j = 0; j < 4; j++) add(lx + 2.2 + R() * 1.6, -12.6 - R() * 0.8, 0.9 + 0.08 * R());   // clumps beside the lamps
    for (let j = 0; j < 40; j++) add(-60 + R() * 50, 11.0 + R() * 1.2, 0.8 + 0.15 * R());   // denser along the south sidewalk
    NC = cul.length;
    C.trees.forEach(T => { const p = T.g.position; if (p.z > 12 && p.z < 30 && p.x > -60 && p.x < 0) p.y = -80; });
    const segG = new THREE.CylinderGeometry(1, 1, SEG, 8, 1); segG.translate(0, SEG / 2, 0);
    const pos = segG.attributes.position, col = []; for (let i = 0; i < pos.count; i++) { const y = pos.getY(i); const k = y > SEG * 0.9 ? 0.72 : 1; col.push(0.42 * k, 0.72 * k, 0.24 * k); }
    segG.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
    segIM = new THREE.InstancedMesh(segG, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.45 }), NC * NSEG); segIM.frustumCulled = false; segIM.castShadow = true; C.scene.add(segIM);
    const tipG = new THREE.ConeGeometry(1, 3.2, 8); tipG.translate(0, 1.6, 0);
        tipIM = new THREE.InstancedMesh(tipG, new THREE.MeshStandardMaterial({ color: 0x8f8a45, roughness: 0.8, flatShading: true }), NC); tipIM.frustumCulled = false; C.scene.add(tipIM);
    const parts = [];
    for (let j = 0; j < 6; j++) { const g = new THREE.ConeGeometry(0.12, 1.1, 4); g.scale(1, 1, 0.25); g.rotateZ(-Math.PI / 2 - 0.5 - 0.12 * j); g.translate(0.5 + 0.12 * j, -0.1 * j, 0); g.rotateY((j - 2.5) * 0.45); parts.push(g); }
    const twig = new THREE.CylinderGeometry(0.015, 0.015, 1.4, 4); twig.rotateZ(-Math.PI / 2 + 0.4); twig.translate(0.6, 0.25, 0); parts.push(twig);
    const lg = merged(C, parts.map(g => [g, 0xffffff, {}]));
    leafIM = new THREE.InstancedMesh(lg, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.7, flatShading: true, side: THREE.DoubleSide }), NC * 10); leafIM.frustumCulled = false; C.scene.add(leafIM);
    const c = new THREE.Color(); for (let i = 0; i < NC * 10; i++) leafIM.setColorAt(i, c.setHSL(0.25 + 0.05 * ((i * 7919) % 13) / 13, 0.62, 0.45 + 0.1 * ((i * 31) % 7) / 7));
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t, m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3(), e = new THREE.Euler(), Z = new THREE.Matrix4().makeScale(0, 0, 0);
    for (let i = 0; i < NC; i++) {
      const [x, z, r, rad, yaw] = cul[i], h = Math.max(0.3, RATE * r * d), sway = Math.min(1, h / 20) * 0.012 * Math.sin(t * 0.9 + i);
      const n = Math.min(NSEG, Math.floor(Math.max(0, h - 0.3) / SEG));
      for (let k = 0; k < NSEG; k++) {
        const o = i * NSEG + k;
        if (k >= n) { segIM.setMatrixAt(o, Z); continue; }
        const y = k * SEG, w = rad * (1 - 0.35 * k / NSEG);
        m4.compose(v.set(x + sway * y, y, z), q.setFromEuler(e.set(0, 0, -sway)), s.set(w, 1, w)); segIM.setMatrixAt(o, m4);
      }
      const top = n * SEG, tw = rad * 1.1 * Math.min(1, 0.5 + h);
      m4.compose(v.set(x + sway * top, top, z), q.setFromEuler(e.set(0, yaw, -sway)), s.set(tw, h < 2 ? 0.1 : 0.12, tw)); tipIM.setMatrixAt(i, m4);
      for (let L = 0; L < 10; L++) {                       // leaf sprays on the upper nodes once the culm is tall
        const o = i * 10 + L, fy = 0.45 + 0.05 * L, y = top * fy;
        if (h < 3 + L * 0.6) { leafIM.setMatrixAt(o, Z); continue; }
        const sc = Math.min(1.6, 0.4 + h / 14) * (0.8 + 0.03 * L);
        m4.compose(v.set(x + sway * y, y, z), q.setFromEuler(e.set(0.2 * Math.sin(L * 3.1), yaw + L * 2.39, 0.08 * Math.sin(t * 1.3 + i + L))), s.setScalar(sc)); leafIM.setMatrixAt(o, m4);
      }
    }
    segIM.instanceMatrix.needsUpdate = true; tipIM.instanceMatrix.needsUpdate = true; leafIM.instanceMatrix.needsUpdate = true;
  },
});
