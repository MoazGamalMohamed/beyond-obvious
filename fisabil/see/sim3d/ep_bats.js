// FS-V «لو الخفافيش اتضاعفت كل ليلة؟» — 10 bats over the park at sunset, twice as many every evening.
// Facts: Bracken Cave (Texas) holds more than 15 million Mexican free-tailed bats, the world's largest bat colony; it
// eats over 100 tons of crop-pest moths every summer night (Texas Parks & Wildlife). Bats are the only mammals that
// truly fly, and many find insects in the dark by echolocation.
// Bats are drawn ~3x life size (wingspan ~30 cm) so they read on a phone screen.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { merged, canvasTex } from './mech.js';

let im, lit = [], S = [];
const NB = 24000, N = d => 10 * Math.pow(2, d), CX = -20, CZ = 40;
export default makeEpisode({
  title: 'لو الخفافيش اتضاعفت كل ليلة؟',
  hook: 'ده شكل السما بعد ٢١ ليلة!',
  end: 21, hookShot: 'AER_LOW', sound: 'wind', reveal: 22.0,
  day: d => 'الليلة ' + AR(Math.floor(d + 1e-6)),
  shots: Object.assign({}, SHOTS, {
    BAT: { p: [-15, 2.2, 50], p2: [-16, 2.4, 48.5], look: [-20, 7, 40], fov: 62 },
    SWIRL: { p: [15, 42, 80], p2: [8, 44, 76], look: [-20, 55, -10], fov: 62 },
  }),
  stages: [
    [4.3, 8.0, 'BAT', 0, 0, 'الليلة: ١٠ خفافيش فوق الجنينة', 'الخفاش هو الحيوان الثديي الوحيد اللي بيطير بجد'],
    [8.0, 11.5, 'BAT', 0, 6, 'كل ليلة العدد بيتضاعف…', 'بيلاقي الحشرات في الضلمة بالصدى'],
    [11.5, 15.0, 'SWIRL', 6, 11, 'إعصار خفافيش فوق الجنينة!', ''],
    [15.0, 18.5, 'WIDE', 11, 15, 'السما بقت سودا وهي بتطير.', ''],
    [18.5, 22.0, 'AER_LOW', 15, 18, 'مفيش ناموسة واحدة في المدينة!', ''],
    [22.0, 26.0, 'SWIRL', 18, 21, 'أكتر من مليون خفاش!', ''],
    [26.0, 30.0, 'AER_LOW', 21, 21, 'وده أكبر من أكبر مستعمرة في العالم!', 'كهف براكن في تكساس: أكتر من ١٥ مليون خفاش'],
    [30.0, 38.0, 'SWIRL', 21, 21, 'بياكلوا أطنان حشرات كل ليلة.', 'مستعمرة براكن بتاكل أكتر من ١٠٠ طن في الليلة'],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الخفافيش',
  stats: d => {
    const s = [d < 11 ? 'الناس بتتفرج' : 'الناس جوه البيوت'];
    if (d >= 15) s.push('مفيش ناموس خالص');
    if (d >= 18) s.push('المزارعين مبسوطين');
    return s;
  },
  ask: 'بتخاف من الخفافيش؟',
  state: d => ({ people: d < 11 ? 0.6 : 0 }),
  init(C) {
    const { THREE } = C, R = C.rng(9);
    const L = canvasTex(C, 512, (g2, s) => { g2.fillStyle = '#000'; g2.fillRect(0, 0, s, s);
      for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) if (R() < 0.4) { g2.fillStyle = R() < 0.7 ? '#ffd27a' : '#fff1c9'; g2.fillRect(i * 64 + 14, j * 64 + 14, 36, 34); } });
    L.wrapS = L.wrapT = THREE.RepeatWrapping; L.colorSpace = THREE.SRGBColorSpace;
    for (const b of C.buildings) for (const k of [0, 4]) {
      const m = b.m.material[k], t = L.clone(); t.needsUpdate = true;
      const src = k === 0 ? b.texD : b.tex; t.repeat.set(src.repeat.x / 8, src.repeat.y / 8); t.offset.set(R() * 0.5, R() * 0.5);
      m.emissiveMap = t; m.emissive.set(0xffffff); m.emissiveIntensity = 0.6; m.needsUpdate = true; lit.push(m);
    }
    for (const tr of C.trees) { const q = tr.g.position; if (Math.hypot(q.x - CX, q.z - CZ) < 26) q.y = -80; }
    // bat: body + ears + two scalloped wings in the x-z plane (span along z), facing +x
    const wing = side => { const sh = new THREE.Shape(); sh.moveTo(0.04, 0); sh.lineTo(0.02, 0.45 * side); sh.lineTo(-0.05, 0.38 * side);
      sh.lineTo(-0.08, 0.26 * side); sh.lineTo(-0.11, 0.14 * side); sh.lineTo(-0.1, 0); sh.lineTo(0.04, 0);
      const g = new THREE.ShapeGeometry(sh); g.rotateX(Math.PI / 2); return g; };
    const geo = merged(C, [
      [new THREE.SphereGeometry(0.05, 8, 6), 0x2a1d1a, { s: [1.6, 0.8, 0.8] }],
      [new THREE.SphereGeometry(0.035, 8, 6), 0x2a1d1a, { p: [0.08, 0.02, 0] }],
      [new THREE.ConeGeometry(0.015, 0.05, 4), 0x2a1d1a, { p: [0.08, 0.06, 0.018] }], [new THREE.ConeGeometry(0.015, 0.05, 4), 0x2a1d1a, { p: [0.08, 0.06, -0.018] }],
      [wing(1), 0x3b2a25], [wing(-1), 0x3b2a25],
    ]);
    geo.scale(3, 3, 3);
    im = new THREE.InstancedMesh(geo, new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide }), NB);
    im.frustumCulled = false; C.scene.add(im);
    for (let i = 0; i < NB; i++) S.push([R(), R(), R(), R(), R()]);
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t, n = Math.min(NB, Math.round(N(d)));
    // sunset sky that darkens as the swarm grows
    const dark = Math.min(1, Math.max(0, (d - 12) / 9));
    const sky = new THREE.Color(0xff9a6b).lerp(new THREE.Color(0x5a3a6e), 0.35 + 0.4 * dark);
    C.scene.fog.color.copy(sky); C.scene.background = sky; C.scene.fog.near = 200; C.scene.fog.far = 1600;
    C.sun.intensity = 1.1 - 0.6 * dark; C.sun.color.set(0xffb07a); C.hemi.intensity = 0.7 - 0.25 * dark; C.hemi.color.set(0xffc3a0);
    // swarm: a rising swirl over the park that widens into a cloud over the whole city
    const spread = Math.min(1, Math.log2(Math.max(1, N(d) / 10)) / 20);
    const rad = 3 + 260 * spread * spread, top = 6 + 140 * spread;
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), sc = new THREE.Vector3();
    for (let i = 0; i < NB; i++) {
      if (i >= n) { m4.makeScale(0, 0, 0); im.setMatrixAt(i, m4); continue; }
      const r = S[i], h = r[2], col = 0.15 + 0.85 * h;                        // the swirl widens with height
      const w = (0.35 + 0.5 * r[3]) * (r[4] < 0.5 ? 1 : -0.6);
      const a = r[0] * 6.283 + t * w, rr = rad * (0.25 * col + 0.75 * Math.sqrt(r[1]) * col);
      v.set(CX + Math.cos(a) * rr, 3 + h * top + 1.5 * Math.sin(t * 2 + r[1] * 30), CZ * (1 - spread * 0.9) + Math.sin(a) * rr * 0.8);
      e.set(0.2 * Math.sin(t * 3 + i), -a - Math.sign(w) * Math.PI / 2, 0); q.setFromEuler(e);
      const flap = 0.45 + 0.55 * Math.abs(Math.sin(t * 14 + r[3] * 40));
      sc.set(1, 1, flap); m4.compose(v, q, sc); im.setMatrixAt(i, m4);
    }
    im.instanceMatrix.needsUpdate = true;
  },
});
