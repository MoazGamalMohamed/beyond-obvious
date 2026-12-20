// FS-V «لو الريح زادت درجة كل يوم؟» — the wind climbs one step of the Beaufort scale every day, 0 → 12.
// Facts: the Beaufort wind force scale (Francis Beaufort, 1805) runs 0-12; land descriptions and speeds from the
// UK Met Office: 4 = raises dust and loose paper; 6 = umbrellas used with difficulty; 8 = twigs broken off trees;
// 10 = trees uprooted, considerable damage; 12 = hurricane force, 118 km/h and more. Strongest gust ever measured
// (not in a tornado): 408 km/h, Barrow Island, Australia, Cyclone Olivia, 10 April 1996 (WMO archive).
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';

const KMH = [0, 3, 8, 15, 24, 33, 44, 55, 68, 81, 95, 110, 125];
const B = d => Math.max(0, Math.min(12, d));
const speed = d => { const b = B(d), i = Math.min(11, Math.floor(b)); return KMH[i] + (KMH[i + 1] - KMH[i]) * (b - i); };
const ND = 2600;
let flag, flagGeo, flagBase, debris, dS = [], fallers = [];
export default makeEpisode({
  title: 'لو الريح زادت درجة كل يوم؟',
  hook: 'ده شكل المدينة بعد ١٢ يوم!',
  end: 12, hookShot: 'WD_HOOK', sound: 'wind', reveal: 22.0,
  shots: Object.assign({}, SHOTS, {
    FLAG: { p: [-12, 4, 40], p2: [-13, 4.2, 38.5], look: [-22, 6.5, 30], fov: 55 },
    WD_TREES: { p: [-58, 5, 80], p2: [-50, 5, 74], look: [-20, 4, 36], fov: 55 },
    WD_HOOK: { p: [-25, 16, 84], p2: [-22, 15, 78], look: [-12, 3, 28], fov: 58 },
    WD_FALL: { p: [20, 9, 72], p2: [14, 8.5, 66], look: [-10, 1, 34], fov: 55 },
    WD_ST: { p: [-60, 4, 11.5], p2: [-52, 4, 11.2], look: [20, 3, 2], fov: 58 },
  }),
  stages: [
    [4.3, 8.0, 'FLAG', 0, 0, 'النهارده: ولا نسمة', 'مقياس بوفورت للريح من ٠ لـ ١٢… اتعمل سنة ١٨٠٥'],
    [8.0, 11.5, 'WD_TREES', 0, 4, 'الريح بتزيد درجة كل يوم…', 'درجة ٣: ورق الشجر بيتهز طول الوقت'],
    [11.5, 15.0, 'WD_ST', 4, 6, 'التراب والورق طايرين!', ''],
    [15.0, 18.5, 'FLAG', 6, 8, 'الفروع الكبيرة بتتهز!', ''],
    [18.5, 22.0, 'WD_TREES', 8, 10, 'فروع الشجر بتتكسر!', 'المشي عكس الريح بقى صعب جدًا'],
    [22.0, 26.0, 'WD_FALL', 10, 12, 'الشجر بيتخلع من جدره!', ''],
    [26.0, 30.0, 'WD_ST', 12, 12, 'درجة ١٢: قوة إعصار!', 'أقوى ريح اتقاست على الأرض: ٤٠٨ كم/س… أستراليا ١٩٩٦'],
    [30.0, 38.0, 'WD_HOOK', 12, 12, 'ودي آخر درجة في المقياس.', ''],
  ],
  num: d => AR(Math.round(speed(d))) + ' كم/س',
  lbl: 'سرعة الريح',
  stats: d => {
    const s = ['درجة بوفورت: ' + AR(Math.floor(B(d) + 1e-6))];
    if (d >= 7) s.push('مفيش حد ماشي في الشارع');
    if (d >= 10) s.push('الكهربا قاطعة');
    return s;
  },
  ask: 'إيه أقوى ريح شفتها في حياتك؟',
  state: d => ({ people: d < 6 ? 1 : d < 7 ? 0.4 : 0, walkSpeed: d < 6 ? 1 : 0.5 }),
  init(C) {
    const { THREE } = C, R = C.rng(41);
    const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.1, 10, 8), new THREE.MeshStandardMaterial({ color: 0xdfe3ea, metalness: 0.5, roughness: 0.3 }));
    pole.position.set(-22, 5, 30); pole.castShadow = true; C.scene.add(pole);
    flagGeo = new THREE.PlaneGeometry(3, 2, 16, 8); flagGeo.translate(1.5, -1, 0); flagBase = flagGeo.attributes.position.array.slice();
    const fc = document.createElement('canvas'); fc.width = 96; fc.height = 64; const g = fc.getContext('2d');
    for (let i = 0; i < 5; i++) { g.fillStyle = i % 2 ? '#ffffff' : '#ff6a13'; g.fillRect(i * 96 / 5, 0, 96 / 5 + 1, 64); }
    const ft = new THREE.CanvasTexture(fc); ft.colorSpace = THREE.SRGBColorSpace;
    flag = new THREE.Mesh(flagGeo, new THREE.MeshStandardMaterial({ map: ft, side: THREE.DoubleSide, roughness: 0.8 }));
    flag.position.set(-22, 9.9, 30); flag.castShadow = true; C.scene.add(flag);
    // flying leaves, paper and (later) twigs
    debris = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, roughness: 0.9 }), ND);
    debris.frustumCulled = false; C.scene.add(debris);
    const col = new THREE.Color();
    for (let i = 0; i < ND; i++) {
      const kind = i % 10 < 6 ? 0 : i % 10 < 8 ? 1 : 2;      // leaf / paper / twig
      dS.push({ r: [R(), R(), R(), R(), R()], kind });
      debris.setColorAt(i, col.setHex(kind === 0 ? [0x6aa84f, 0xe69138, 0xf1c232, 0x93c47d][i % 4] : kind === 1 ? 0xf8f8f8 : 0x6b4a2b));
    }
    // a quarter of park/street trees will be uprooted after force 10
    C.trees.forEach((t, i) => { if (!t.born && R() < 0.28) fallers.push({ t, at: 10 + R() * 1.8, dir: R() < 0.5 ? 1 : 0.8 }); });
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t, b = B(d), sp = speed(d) / 3.6;   // m/s
    // trees: steady lean + gusts; some topple after force 10
    const lean = 0.0016 * Math.pow(b, 2.1), gust = 0.004 * b * b / 12;
    for (const tr of C.trees) { if (tr.born) continue; const x = tr.g.position.x;
      tr.g.rotation.z = -(lean + gust * (1 + Math.sin(t * (2 + b * 0.3) + x * 0.3))); tr.g.rotation.x = 0; }
    for (const f of fallers) { const k = Math.max(0, Math.min(1, (d - f.at) / 0.35)); if (k > 0) f.t.g.rotation.z = -(lean + (1.45 - lean) * k * k) * f.dir; }
    // flag: hangs limp at 0, flies straight out by force 6, rippling faster with speed
    const out = Math.min(1, b / 6), P = flagGeo.attributes.position.array;
    for (let i = 0; i < P.length; i += 3) {
      const x0 = flagBase[i], y0 = flagBase[i + 1], u = x0 / 3;
      const droop = (1 - out) * 1.35;                        // rotate the cloth down around the pole
      const xr = x0 * Math.cos(droop), yr = y0 - x0 * Math.sin(droop);
      const amp = (0.05 + 0.25 * out) * u, w = 3 + b * 0.9;
      P[i] = xr; P[i + 1] = yr; P[i + 2] = Math.sin(u * 7 - t * w) * amp + (b > 0.2 ? 0 : 0.02 * Math.sin(t));
    }
    flagGeo.attributes.position.needsUpdate = true; flagGeo.computeVertexNormals();
    // debris streams along +x around the camera
    const cp = C.camera.position, m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s = new THREE.Vector3();
    const nLeaf = b < 3 ? 0 : Math.min(ND, Math.round(ND * Math.min(1, (b - 2.5) / 7)));
    for (let i = 0; i < ND; i++) {
      const D = dS[i], r = D.r;
      const allowed = D.kind === 2 ? b >= 8 : D.kind === 1 ? b >= 4 : b >= 3;
      if (i >= nLeaf || !allowed) { m4.makeScale(0, 0, 0); debris.setMatrixAt(i, m4); continue; }
      const L = 160, vx = sp * (0.6 + 0.5 * r[0]);
      const x = cp.x - L / 2 + (((r[1] * L + vx * t) % L) + L) % L;
      const z = cp.z - 40 + r[2] * 45;
      const y = 0.3 + r[3] * (2 + b * 1.6) + Math.sin(t * 3 + r[4] * 20) * 0.6;
      e.set(t * 6 * r[3] + r[4] * 6, t * 4 * r[0], t * 5 * r[2]); q.setFromEuler(e);
      const sz = D.kind === 0 ? 0.28 : D.kind === 1 ? 0.5 : 0.9;
      m4.compose(v.set(x, y, z), q, s.set(sz, D.kind === 2 ? 0.1 : sz * 0.7, 1)); debris.setMatrixAt(i, m4);
    }
    debris.instanceMatrix.needsUpdate = true;
    if (debris.instanceColor) debris.instanceColor.needsUpdate = true;
    // dust and storm: sky darkens and turns tan, visibility drops
    const dust = Math.max(0, Math.min(1, (b - 6) / 6)), storm = Math.max(0, Math.min(1, (b - 8.5) / 3.5));
    const fc = new THREE.Color(0xcfe6ff).lerp(new THREE.Color(0xc9b48f), dust * 0.8).lerp(new THREE.Color(0x6f7480), storm * 0.7);
    C.scene.fog.color.copy(fc); C.scene.background = fc;
    C.scene.fog.near = 120 - 100 * dust; C.scene.fog.far = 900 - 650 * dust;
    C.sun.intensity = 2.5 * (1 - 0.6 * storm); C.hemi.intensity = 1.1 * (1 - 0.35 * storm);
  },
});
