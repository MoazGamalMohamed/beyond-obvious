// FS-V «لو السلحفاة سرعتها اتضاعفت كل يوم؟» — a giant tortoise at ~0.3 km/h, twice as fast every day.
// Facts: giant tortoises walk at about 0.3 km/h; people walk ~5 km/h; fastest train (maglev, Japan 2015) 603 km/h;
// speed of sound at sea level ~1,235 km/h; ISS ~28,000 km/h; escape speed from Earth ~40,000 km/h (11.2 km/s);
// 1968 Soviet Zond 5 carried two tortoises around the Moon and back: the first animals to circle the Moon.
import { makeEpisode, AR, bigWords, seg, io } from './story.js';
import { SHOTS } from './shots.js';
import { merged } from './mech.js';

let tt, legs = [], cone, streaks, sS = [], flame;
const END = 17.1, Z0 = 0;
const kmh = d => 0.3 * Math.pow(2, d);
const vis = d => Math.min(kmh(d) / 3.6, 60);          // on-screen speed (m/s), capped so the camera can follow
const rise = d => d < 16 ? 0 : 55 * Math.pow(d - 16, 2);
const STAGES = [
  [4.3, 8.0, 'T', 0, 0, 'النهارده: سلحفاة بطيئة جدًا', 'السلحفاة العملاقة بتمشي حوالي ٠.٣ كم في الساعة'],
  [8.0, 11.5, 'T', 0, 6, 'كل يوم سرعتها بتتضاعف…', 'الإنسان بيمشي حوالي ٥ كم في الساعة'],
  [11.5, 15.0, 'T', 6, 9, 'سبقت العربيات!', 'عربية في المدينة: حوالي ٦٠ كم في الساعة'],
  [15.0, 18.5, 'T', 9, 11.1, 'أسرع من أسرع قطر في العالم!', 'أسرع قطر: حوالي ٦٠٠ كم في الساعة'],
  [18.5, 22.0, 'T', 11.1, 12.4, 'كسرت حاجز الصوت!', 'الصوت بيمشي حوالي ١٢٠٠ كم في الساعة'],
  [22.0, 26.0, 'T', 12.4, 16, 'أسرع من محطة الفضاء!', 'محطة الفضاء: حوالي ٢٨ ألف كم في الساعة'],
  [26.0, 30.0, 'UP', 16, END, 'السلحفاة طارت من الأرض!', 'عشان تهرب من جاذبية الأرض: حوالي ٤٠ ألف كم في الساعة'],
  [30.0, 38.0, 'UP', END, END, 'رايحة الفضاء… زي جدودها!', 'سنة ١٩٦٨ سلحفتين لفوا حوالين القمر ورجعوا سالمين'],
];
const dAt = t => { const s = STAGES.find(x => t >= x[0] && t < x[1]) || STAGES[STAGES.length - 1];
  return s[3] + (s[4] - s[3]) * io(seg(t, s[0] + 0.3, s[1] - 0.3)); };
const XS = [];                                         // turtle x along the road, integrated once (stills-safe)
for (let i = 0, x = -60; i <= 38 * 60; i++) { XS.push(x); const t = i / 60; if (t >= 4.3) x += vis(dAt(t)) / 60; }
const X = t => { const x = XS[Math.max(0, Math.min(XS.length - 1, Math.round(t * 60)))]; return -150 + ((x + 150) % 300 + 300) % 300; };
function tShot(d, t) {
  const x = X(t), fast = Math.min(1, Math.max(0, (Math.log2(kmh(d)) - 5) / 6));
  return { p: [x - 3.2 - 2.5 * fast, 1.1 + 0.9 * fast, Z0 + 1.9 - 0.3 * fast], look: [x + 0.8, 0.35, Z0], fov: 52 + 12 * fast, wob: 0.3 };
}
function upShot(d) {
  const y = rise(d);
  return { p: [-25.5, Math.max(1.5, y - 2.5), 5.5], look: [-20, y + 1.2, 0], fov: 58, wob: 0.3 };
}
export default makeEpisode({
  title: 'لو سرعة السلحفاة اتضاعفت كل يوم؟',
  hook: 'دي السلحفاة بعد ١٧ يوم!',
  end: END, hookShot: 'HOOK', sound: 'wind', reveal: 18.5,
  shots: Object.assign({}, SHOTS, { HOOK: upShot(END), T: { p: [-63.2, 1.1, 1.9], look: [-59.2, 0.35, 0], fov: 52 }, UP: { p: [-28, 3, 22], look: [-20, 1, 0], fov: 62 } }),
  stages: STAGES,
  num: d => kmh(d) < 10 ? AR(Math.round(kmh(d) * 10) / 10) : bigWords(Math.round(kmh(d))),
  lbl: 'كم في الساعة',
  stats: d => {
    const s = [];
    if (kmh(d) < 5) s.push('أبطأ من إنسان ماشي'); else if (kmh(d) < 60) s.push('أسرع من إنسان بيجري');
    if (d >= 8) s.push('العربيات بتتسابق معاها… وبتخسر');
    if (d >= 12.1) s.push('كل الشبابيك بتترج');
    if (d >= 16) s.push('السلحفاة بقت صاروخ');
    return s;
  },
  ask: 'تفتكر السلحفاة كانت هتروح فين الأول؟',
  state: (d, t) => {
    if (t >= 4.3 && t < 26) return { shot: tShot(d, t), k: 0 };
    if (t >= 26) return { shot: upShot(d), k: 0 };
    return {};
  },
  init(C) {
    const { THREE } = C, G = 0x4f7d3a, D = 0x2f4f22, S = 0xa48a5c, K = 0x111111, W = 0xffffff;
    tt = new THREE.Group(); C.scene.add(tt);
    const shell = merged(C, [
      [new THREE.SphereGeometry(0.5, 16, 10, 0, 6.3, 0, 1.45), G, { s: [1.15, 0.85, 0.95] }],
      [new THREE.CylinderGeometry(0.56, 0.58, 0.08, 16), D, { p: [0, 0.03, 0], s: [1.15, 1, 0.95] }],
      ...[[0, 0.43, 0], [0.28, 0.33, 0.18], [0.28, 0.33, -0.18], [-0.28, 0.33, 0.18], [-0.28, 0.33, -0.18], [0, 0.3, 0.33], [0, 0.3, -0.33], [0.42, 0.2, 0], [-0.42, 0.2, 0]]
        .map(p => [new THREE.CylinderGeometry(0.14, 0.15, 0.05, 6), D, { p, r: [Math.atan2(p[2], 0.45) * 1.2, 0, -Math.atan2(p[0], 0.45) * 1.2] }]),
    ]);
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6, flatShading: true });
    const sh = new THREE.Mesh(shell, mat); sh.position.y = 0.25; sh.castShadow = true; tt.add(sh);
    const head = new THREE.Mesh(merged(C, [
      [new THREE.CylinderGeometry(0.1, 0.12, 0.35, 10), S, { p: [0.15, 0, 0], r: [0, 0, -1.2] }],
      [new THREE.SphereGeometry(0.14, 12, 10), S, { p: [0.36, 0.08, 0], s: [1.25, 0.95, 1] }],
      [new THREE.SphereGeometry(0.035, 8, 6), W, { p: [0.45, 0.14, 0.08] }], [new THREE.SphereGeometry(0.035, 8, 6), W, { p: [0.45, 0.14, -0.08] }],
      [new THREE.SphereGeometry(0.018, 6, 5), K, { p: [0.475, 0.145, 0.09] }], [new THREE.SphereGeometry(0.018, 6, 5), K, { p: [0.475, 0.145, -0.09] }],
      [new THREE.TorusGeometry(0.05, 0.01, 5, 10, Math.PI), K, { p: [0.5, 0.05, 0], r: [Math.PI, Math.PI / 2, 0] }],
    ]), mat); head.position.set(0.5, 0.35, 0); head.castShadow = true; tt.add(head); tt.userData.head = head;
    for (const [x, z] of [[0.32, 0.35], [0.32, -0.35], [-0.32, 0.35], [-0.32, -0.35]]) {
      const pv = new THREE.Group(); pv.position.set(x, 0.3, z); tt.add(pv);
      const l = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.1, 0.32, 8), new THREE.MeshStandardMaterial({ color: S, roughness: 0.8 }));
      l.position.y = -0.16; l.castShadow = true; pv.add(l); legs.push(pv);
    }
    // vapour (Mach) cone, shown once the turtle breaks the sound barrier
    cone = new THREE.Mesh(new THREE.ConeGeometry(1.2, 2.4, 32, 1, true), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0, depthWrite: false, side: THREE.DoubleSide }));
    cone.rotation.z = Math.PI / 2; cone.position.set(-0.5, 0.4, 0); tt.add(cone);
    flame = new THREE.Mesh(new THREE.ConeGeometry(0.35, 1.8, 16, 1, true), new THREE.MeshBasicMaterial({ color: 0xffa62b, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending }));
    flame.rotation.z = Math.PI / 2; flame.position.set(-1.4, 0.35, 0); tt.add(flame);
    streaks = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 0.015, 0.015), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0, depthWrite: false }), 260);
    streaks.frustumCulled = false; C.scene.add(streaks);
    const R = C.rng(9); for (let i = 0; i < 260; i++) sS.push([R(), R(), R(), R()]);
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t, y = rise(d), v = kmh(d);
    const x = t >= 26 || t < 4.3 ? -20 : X(t);
    tt.position.set(x, y, Z0);
    tt.rotation.z = y > 0 ? Math.min(1.35, 0.25 + (d - 16) * 1.1) : 0;
    const ph = t * Math.min(40, 1.5 + v * 0.6);
    legs.forEach((l, i) => { l.rotation.z = (y > 0 ? 0.9 : 0.45 * Math.sin(ph + (i % 3 ? Math.PI : 0))); });
    tt.userData.head.rotation.z = 0.08 * Math.sin(t * 1.3);
    const mach = Math.max(0, Math.min(1, (v - 1100) / 600));
    cone.material.opacity = 0.35 * mach * (0.85 + 0.15 * Math.sin(t * 40)); cone.scale.setScalar(1 + 0.05 * Math.sin(t * 30));
    flame.material.opacity = y > 0.05 ? 0.9 : 0; flame.scale.set(1, 1 + 0.25 * Math.sin(t * 50), 1);
    const sp = Math.max(0, Math.min(1, (Math.log2(v) - 5.5) / 3));
    streaks.material.opacity = 0.55 * sp;
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), p = new THREE.Vector3(), s = new THREE.Vector3();
    if (y > 0) q.setFromAxisAngle(p.set(0, 0, 1), tt.rotation.z);
    for (let i = 0; i < 260; i++) {
      const r = sS[i], len = 1 + 5 * sp, u = ((r[0] - t * (1.5 + 3 * sp)) % 1 + 1) % 1;
      if (sp <= 0) { m4.makeScale(0, 0, 0); streaks.setMatrixAt(i, m4); continue; }
      const off = new THREE.Vector3((u - 0.5) * 30, (r[1] - 0.2) * 4, (r[2] - 0.5) * 8);
      if (y > 0) off.applyQuaternion(q);
      m4.compose(p.set(x, y, Z0).add(off), q, s.set(len, 1, 1)); streaks.setMatrixAt(i, m4);
    }
    streaks.instanceMatrix.needsUpdate = true;
  },
});
