// FS-V «لو كل مربع في الشطرنج خد ضعف الرز؟» — the wheat-and-chessboard legend, played out in the park with rice.
// Maths: square n holds 2^(n-1) grains; square 64 alone holds 2^63 ≈ 9.2 × 10^18; the whole board 2^64 - 1 ≈ 1.8 × 10^19.
// A grain of milled rice ≈ 25 mg (20-30 mg, long grain); bulk density of rice ≈ 0.75 t/m^3 → 3.3e-8 m^3 per grain;
// piles stand at the angle of repose (~35 deg: height ≈ 0.7 × radius). Whole board ≈ 4.6e11 t; world rice output
// ≈ 0.8 billion t paddy (FAO, 2023) → more than 500 years of the world's rice. The legend (inventor of chess asks a
// king for grain doubled on each square) is told in India and Persia (Ibn Khallikan, 13th c.).
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';

const SQ = 5, BX = -20, BZ = 40, VG = 3.3e-8, NG = 2048;
const sqPos = s => { const r = Math.floor(s / 8), c = r % 2 ? 7 - (s % 8) : s % 8;     // snake order across the board
  return [BX - 3.5 * SQ + c * SQ, BZ + 3.5 * SQ - r * SQ]; };
const WORDS = [[1e18, 'كوينتليون'], [1e15, 'كوادريليون'], [1e12, 'تريليون'], [1e9, 'مليار'], [1e6, 'مليون'], [1e3, 'ألف']];
const words = n => { for (const [v, w] of WORDS) if (n >= v) return AR(Math.floor(n / v)) + ' ' + w; return AR(Math.round(n)); };
let board, cones = [], grains, gS = [], hidden = [];
const SHOT_HOOK = { p: [-9000, 6500, 16000], look: [0, 1500, 0], fov: 45 };
const SHOT_G = { p: [sqPos(0)[0] + 0.08, 0.19, sqPos(0)[1] + 0.1], look: [sqPos(0)[0], 0.14, sqPos(0)[1]], fov: 35, wob: 0.01 };
export default makeEpisode({
  title: 'لو كل مربع في الشطرنج خد ضعف الرز؟',
  hook: 'ده شكل الرز على آخر مربع!',
  end: 63, hookShot: 'CH_HOOK', sound: 'wind', reveal: 22.0,
  day: d => 'المربع ' + AR(Math.min(64, Math.floor(d + 1e-6) + 1)),
  shots: Object.assign({}, SHOTS, {
    CH_HOOK: Object.assign({ p2: [-8000, 6000, 14500] }, SHOT_HOOK),
    CH_G: Object.assign({ p2: [SHOT_G.p[0] + 0.02, 0.185, SHOT_G.p[2] + 0.03] }, SHOT_G),
    CH_B: { p: [BX + 30, 22, BZ + 42], p2: [BX + 24, 20, BZ + 36], look: [BX, 0, BZ], fov: 50 },
    CH_LOW: { p: [BX + 8, 2.4, BZ + 16], p2: [BX + 5, 2.3, BZ + 14], look: [BX - 3, 0.4, BZ + 5], fov: 55 },
    CH_MID: { p: [BX + 130, 70, BZ + 70], p2: [BX + 115, 64, BZ + 62], look: [BX, 12, BZ], fov: 50 },
    CH_FAR: { p: [BX + 900, 600, BZ + 1400], p2: [BX + 800, 550, BZ + 1250], look: [BX, 80, BZ], fov: 50 },
  }),
  stages: [
    [4.3, 8.0, 'CH_G', 0, 0, 'النهارده: حبة رز واحدة على أول مربع', 'حكاية قديمة: مخترع الشطرنج طلب من الملك الرز ده'],
    [8.0, 11.5, 'CH_B', 0, 20, 'كل مربع ضعف اللي قبله…', 'المربع العاشر: ٥١٢ حبة بس… حفنة صغيرة'],
    [11.5, 15.0, 'CH_LOW', 20, 30, 'بقى أكتر من شوال رز!', ''],
    [15.0, 18.5, 'CH_B', 30, 40, 'تل رز أعلى من الناس!', ''],
    [18.5, 22.0, 'CH_MID', 40, 48, 'أعلى من عمارة ٨ أدوار!', ''],
    [22.0, 26.0, 'CH_FAR', 48, 56, 'جبل رز بلع المدينة!', ''],
    [26.0, 30.0, 'CH_HOOK', 56, 63, 'جبل طوله أكتر من كيلو!', 'كل الرقعة = رز أكتر من إنتاج العالم في ٥٠٠ سنة'],
    [30.0, 38.0, 'CH_HOOK', 63, 63, 'وكل ده بدأ بحبة رز واحدة.', ''],
  ],
  num: d => words(Math.pow(2, Math.floor(d + 1e-6))),
  lbl: 'حبة رز في المربع',
  stats: d => {
    const s = [];
    if (d >= 30) s.push('الناس بتتصور مع التل');
    if (d >= 41) s.push('الجنينة اتقفلت');
    return s;
  },
  ask: 'كنت تتوقع الرقم يوصل لكده؟',
  askSub: 'اكتب رأيك في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: (d, t) => {
    const o = { people: d < 41 ? 1 : 0.3 };
    if (t >= 3.0 && t < 4.3) o.shot = t < 3.65 ? SHOT_HOOK : SHOT_G;      // cut under the rewind, no fly-through
    return o;
  },
  init(C) {
    const { THREE } = C, R = C.rng(61);
    const bt = canvasTex(C, 512, (g, n) => { const q = n / 8;
      for (let r = 0; r < 8; r++) for (let c = 0; c < 8; c++) { g.fillStyle = (r + c) % 2 ? '#3b2a1e' : '#f1e3c6'; g.fillRect(c * q, r * q, q, q); }
      g.strokeStyle = '#7a4a1e'; g.lineWidth = 8; g.strokeRect(0, 0, n, n); });
    bt.colorSpace = THREE.SRGBColorSpace;
    board = new THREE.Mesh(new THREE.BoxGeometry(8 * SQ + 1, 0.12, 8 * SQ + 1), [0, 1, 2, 3, 4, 5].map(i =>
      i === 2 ? new THREE.MeshStandardMaterial({ map: bt, roughness: 0.6 }) : new THREE.MeshStandardMaterial({ color: 0x6b3f1d })));
    board.position.set(BX, 0.06, BZ); board.receiveShadow = true; C.scene.add(board);
    const rt = canvasTex(C, 256, (g, n) => { g.fillStyle = '#f2ede0'; g.fillRect(0, 0, n, n);
      for (let i = 0; i < 2500; i++) { g.fillStyle = R() < 0.5 ? '#fffdf6' : '#d9d0bb'; g.save(); g.translate(R() * n, R() * n); g.rotate(R() * 3.14); g.fillRect(-4, -1.5, 8, 3); g.restore(); } });
    rt.wrapS = rt.wrapT = THREE.RepeatWrapping; rt.colorSpace = THREE.SRGBColorSpace;
    for (let s = 0; s < 64; s++) {
      const t = rt.clone(); t.needsUpdate = true;
      const m = new THREE.Mesh(new THREE.ConeGeometry(1, 1, 48, 1), new THREE.MeshStandardMaterial({ map: t, roughness: 0.9, fog: true }));
      m.castShadow = m.receiveShadow = true; m.visible = false; C.scene.add(m); cones.push(m);
    }
    const vast = new THREE.Mesh(new THREE.CircleGeometry(300000, 64), new THREE.MeshStandardMaterial({ color: 0x8fc77a, roughness: 1 }));
    vast.rotation.x = -Math.PI / 2; vast.position.y = -0.08; C.scene.add(vast);
    grains = new THREE.InstancedMesh(new THREE.CapsuleGeometry(0.0011, 0.004, 3, 6), new THREE.MeshStandardMaterial({ color: 0xf6f1e4, roughness: 0.5 }), NG * 2);
    grains.frustumCulled = false; C.scene.add(grains);
    for (let i = 0; i < NG * 2; i++) gS.push([R(), R(), R()]);
  },
  update(C, st) {
    const { THREE } = C, d = st.d, full = Math.floor(d + 1e-6), frac = d - full;
    // piles: every filled square stands as a cone at the angle of repose; the square being filled grows
    let biggest = 0;
    for (let s = 0; s < 64; s++) {
      const m = cones[s], V = s <= full ? Math.pow(2, s) * VG : s === full + 1 ? Math.pow(2, s) * VG * frac : 0;
      const r = Math.cbrt(3 * V / (Math.PI * 0.7)), h = 0.7 * r;
      m.visible = s >= 11 && r > 0.02;
      if (!m.visible) continue;
      const [x, z] = sqPos(s); m.scale.set(r, h, r); m.position.set(x, 0.12 + h / 2, z);
      m.material.map.repeat.set(Math.max(1, r / 0.25), Math.max(1, h / 0.25));
      biggest = Math.max(biggest, h);
    }
    // single grains on the first squares (seen only in the close shots)
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), sc = new THREE.Vector3(1, 1, 1);
    let k = 0;
    for (let s = 0; s < 11 && k < NG * 2; s++) {
      const n = s <= full ? Math.pow(2, s) : s === full + 1 ? Math.floor(Math.pow(2, s) * frac) : 0, [x, z] = sqPos(s);
      for (let i = 0; i < n && k < NG * 2; i++, k++) { const r = gS[k], spread = s === 0 ? 0 : Math.min(2.2, 0.05 * Math.sqrt(n));
        e.set(Math.PI / 2, r[2] * 6.28, 0); q.setFromEuler(e);
        m4.compose(v.set(x + (r[0] - 0.5) * spread, 0.1215 + 0.001 * (i % 3), z + (r[1] - 0.5) * spread), q, sc); grains.setMatrixAt(k, m4); }
    }
    for (; k < NG * 2; k++) { m4.makeScale(0, 0, 0); grains.setMatrixAt(k, m4); }
    grains.instanceMatrix.needsUpdate = true;
    // big views: push the fog out and the far plane back, hide the board once the mountain swallows it
    const far = C.camera.position.length();
    C.camera.far = Math.max(2000, far * 4); C.camera.near = far > 3000 ? 5 : far > 300 ? 0.5 : 0.005; C.camera.updateProjectionMatrix();
    if (far > 300) { C.scene.fog.near = far * 0.9; C.scene.fog.far = far * 4; }
    board.visible = biggest < 30;
    for (const tr of C.trees) if (Math.abs(tr.g.position.x - BX) < 4 * SQ + 4 && Math.abs(tr.g.position.z - BZ) < 4 * SQ + 4) tr.g.visible = false;
  },
});
