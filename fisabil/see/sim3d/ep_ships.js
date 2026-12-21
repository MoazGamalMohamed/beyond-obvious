// FS-V «لو كل يوم سفينة أكبر رست في شارعك؟» — each day a bigger ship parks in the park across the street.
// Facts: Titanic 269 m long (1912); USS Gerald R. Ford aircraft carrier 333 m, carries 75+ aircraft (US Navy);
// Icon of the Seas (2024) 365 m, 20 decks, about 7,600 guests at most (Royal Caribbean); MSC Irina class container
// ships 400 m, about 24,000 containers (MSC, 2023); Seawise Giant 458 m, the longest ship ever built (scrapped 2010).
// A football pitch is about 105 m long.
import { makeEpisode, AR, clamp } from './story.js';
import { SHOTS } from './shots.js';

const SHIPS = [   // [length m, beam m, name for stats]
  [12, 4, 'مركب صيد'], [100, 18, 'سفينة ركاب'], [269, 28, 'التيتانيك'], [333, 78, 'حاملة طيارات'],
  [365, 65, 'أكبر سفينة سياحية'], [400, 61, 'أكبر سفينة حاويات'], [458, 69, 'سي وايز جاينت'],
];
let G = [];
const Z = 42;
function box(C, g, w, h, d, col, x, y, z, o = {}) {
  const m = new C.THREE.Mesh(new C.THREE.BoxGeometry(w, h, d), new C.THREE.MeshStandardMaterial(Object.assign({ color: col, roughness: 0.7, flatShading: true }, o)));
  m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; g.add(m); return m;
}
function hull(C, g, L, B, H, col, top) {                // pointed bow at +x, flat stern at -x
  const { THREE } = C, s = new THREE.Shape();
  s.moveTo(-L / 2, -B / 2); s.lineTo(L / 2 - B, -B / 2); s.quadraticCurveTo(L / 2, -B / 4, L / 2, 0); s.quadraticCurveTo(L / 2, B / 4, L / 2 - B, B / 2); s.lineTo(-L / 2, B / 2); s.closePath();
  const geo = new THREE.ExtrudeGeometry(s, { depth: H, bevelEnabled: false }); geo.rotateX(-Math.PI / 2);
  const m = new THREE.Mesh(geo, [new THREE.MeshStandardMaterial({ color: top, roughness: 0.8 }), new THREE.MeshStandardMaterial({ color: col, roughness: 0.6, flatShading: true })]);
  m.castShadow = m.receiveShadow = true; g.add(m);
  const band = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: H * 0.25, bevelEnabled: false }).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: 0xb3261e, roughness: 0.7 }));
  band.scale.set(1.002, 1, 1.002); g.add(band);
}
function build(C, i) {
  const { THREE } = C, g = new THREE.Group(), [L, B] = SHIPS[i], R = C.rng(30 + i);
  if (i === 0) { hull(C, g, L, B, 1.6, 0x1e88e5, 0xf5e6c8); box(C, g, 3, 2.2, 2.4, 0xffffff, -2, 2.7, 0); box(C, g, 0.15, 5, 0.15, 0x555555, 2, 3.5, 0); }
  if (i === 1) { hull(C, g, L, B, 8, 0x0d47a1, 0xeeeeee); for (let k = 0; k < 3; k++) box(C, g, L * (0.62 - k * 0.12), 3, B * 0.9, 0xffffff, -L * 0.08, 9.5 + k * 3, 0, { emissive: 0x0, }); box(C, g, 8, 8, 5, 0xffc107, -L * 0.2, 21, 0); }
  if (i === 2) { hull(C, g, L, B, 18, 0x111111, 0xd7c19a); box(C, g, L * 0.62, 10, B * 0.85, 0xf4f1e8, -L * 0.04, 23, 0);
    for (let k = 0; k < 4; k++) { const f = new THREE.Mesh(new THREE.CylinderGeometry(3.2, 3.6, 20, 12), new THREE.MeshStandardMaterial({ color: 0xd98c1f })); f.position.set(-L * 0.24 + k * 30, 38, 0); f.rotation.z = 0.12; f.castShadow = true; g.add(f);
      const tp = new THREE.Mesh(new THREE.CylinderGeometry(3.3, 3.3, 5, 12), new THREE.MeshStandardMaterial({ color: 0x111111 })); tp.position.set(-L * 0.24 + k * 30 + 1.0, 46, 0); tp.rotation.z = 0.12; g.add(tp); } }
  if (i === 3) { hull(C, g, L, B * 0.5, 20, 0x5f6b73, 0x4b555c); box(C, g, L * 0.98, 2, B, 0x76838b, 0, 21, 0); box(C, g, 24, 22, 14, 0x6b7780, -20, 33, -B * 0.38);
    for (let k = 0; k < 40; k++) { const p = new THREE.Group(); box(C, p, 15, 1.6, 2.4, 0xcfd8dc, 0, 0, 0); box(C, p, 4, 0.6, 16, 0xcfd8dc, -1, 0.2, 0); box(C, p, 2, 3, 0.4, 0xcfd8dc, -6.5, 1.2, 0);
      p.position.set(-L * 0.42 + (k % 10) * 26 + R() * 4, 23, -B * 0.3 + Math.floor(k / 10) * 15); p.rotation.y = 0.5; g.add(p); } }
  if (i === 4) { hull(C, g, L, B * 0.75, 16, 0x0d47a1, 0xffffff);
    for (let k = 0; k < 12; k++) box(C, g, L * (0.82 - k * 0.03), 3.2, B * 0.68, k % 2 ? 0xffffff : 0xe3f2fd, -L * 0.04, 17.6 + k * 3.2, 0);
    const sl = [0xff4081, 0x00e5ff, 0xffea00]; for (let k = 0; k < 3; k++) { const t = new THREE.Mesh(new THREE.TorusGeometry(6 + k * 2, 1.2, 8, 20, Math.PI * 1.6), new THREE.MeshStandardMaterial({ color: sl[k] })); t.position.set(-L * 0.3 + k * 9, 60, 8 - k * 8); t.rotation.x = Math.PI / 2; g.add(t); }
    box(C, g, 18, 6, 14, 0x29b6f6, -L * 0.1, 56, 0); }
  if (i === 5) { hull(C, g, L, B, 24, 0x263238, 0x8d2b20); const cc = [0xe53935, 0x1e88e5, 0x43a047, 0xfdd835, 0xfb8c00, 0x8e24aa, 0x00897b, 0xf06292];
    const geo = new THREE.BoxGeometry(12, 2.6, 2.4), n = 22 * 8 * 22; const im = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({ roughness: 0.6, flatShading: true }), n); let q = 0; const m4 = new THREE.Matrix4();
    for (let bx = 0; bx < 26; bx++) for (let lv = 0; lv < 8; lv++) for (let bz = 0; bz < 22; bz++) { if (q >= n) break; if (bx === 21) continue; m4.makeTranslation(-L * 0.42 + bx * 13, 25.3 + lv * 2.6, -B * 0.43 + bz * 2.6); im.setMatrixAt(q, m4); im.setColorAt(q, new THREE.Color(cc[Math.floor(R() * cc.length)])); q++; }
    im.count = q; im.castShadow = true; g.add(im); box(C, g, 14, 28, B * 0.9, 0xf5f5f5, -L * 0.42 + 21 * 13, 38, 0); }
  if (i === 6) { hull(C, g, L, B, 26, 0x1b1b1b, 0x8d2b20); box(C, g, 40, 30, B * 0.8, 0xf5f5f5, -L * 0.43, 41, 0); box(C, g, 8, 14, 8, 0x111111, -L * 0.47, 63, 0);
    for (let k = 0; k < 20; k++) box(C, g, 3, 1.5, B * 0.6, 0x6d4c41, -L * 0.3 + k * 18, 26.8, 0); }
  g.position.set(0, 0, Z); C.scene.add(g); return g;
}
const idx = d => Math.min(6, Math.floor(d + 1e-6));
function shipShot(i, t, hi = 0) {                       // 3/4 view from off the bow, sized to the ship
  const L = SHIPS[i][0], sw = Math.sin(t * 0.3) * 0.04 * L;
  return { p: [0.5 * L + 30 + 0.45 * L + sw, 0.14 * L + 5 + hi * 0.25 * L, Z + 0.55 * L + 14], look: [0.05 * L, 0.12 * L + 4, Z - 0.05 * L], fov: 52 };
}
export default makeEpisode({
  title: 'لو كل يوم سفينة أكبر رست في شارعك؟',
  hook: 'ده شكل الجنينة بعد ٦ أيام!',
  end: 6, hookShot: 'SH_HI', sound: 'water', reveal: 22.0,
  shots: Object.assign({}, SHOTS, {
    SH0: { p: [-30, 4, 4], p2: [-24, 4, 6], look: [0, 1, Z], fov: 50 },
    SH_ST: { p: [-150, 2, -6], p2: [-120, 2, -6], look: [0, 20, Z], fov: 62 },
    SH_HI: { p: [-260, 160, 260], p2: [-240, 150, 240], look: [0, 0, 0], fov: 52 } }),
  stages: [
    [4.3, 8.0, 'SH0', 0, 0, 'النهارده: مركب صيد في الجنينة', 'طوله حوالي ١٢ متر'],
    [8.0, 11.5, 'WIDE', 1, 1, 'كل يوم سفينة أكبر…', 'سفينة ركاب: حوالي ١٠٠ متر'],
    [11.5, 15.0, 'AER_LOW', 2, 2, 'التيتانيك ركنت في الجنينة!', '٢٦٩ متر: أطول من ملعبين ونص كورة'],
    [15.0, 18.5, 'SH_ST', 3, 3, 'حاملة طيارات قدام بيتك.', '٣٣٣ متر… وعليها أكتر من ٧٥ طيارة'],
    [18.5, 22.0, 'WIDE', 4, 4, 'أكبر سفينة سياحية في العالم.', '٢٠ دور… وفيها لحد ٧٦٠٠ راكب'],
    [22.0, 26.0, 'AER_MID', 5, 5, 'سفينة حاويات قد ٤ ملاعب!', 'بتشيل حوالي ٢٤ ألف حاوية'],
    [26.0, 30.0, 'SH_HI', 6, 6, 'أطول سفينة اتبنت في التاريخ!', 'سي وايز جاينت: ٤٥٨ متر'],
    [30.0, 38.0, 'SH_HI', 6, 6, 'أطول من أطول برج هنا ٣ مرات تقريبًا.', ''],
  ],
  num: d => AR(SHIPS[idx(d)][0]) + ' م',
  lbl: 'طول السفينة',
  stats: d => { const i = idx(d), s = [SHIPS[i][2]]; if (i >= 2) s.push('أطول من ملعبين كورة'); if (i >= 6) s.push('أطول من ٤ ملاعب'); return s; },
  ask: 'تحب تركب أنهي سفينة فيهم؟',
  state: (d, t) => { const o = { people: 1, walkSpeed: 0.5 }; if (t < 3.0 || t >= 4.3) { o.shot = shipShot(idx(d), t, t < 3.0 || t >= 26 || idx(d) === 3 ? 1 : 0); o.k = 0; } return o; },
  init(C) {
    for (let i = 0; i < SHIPS.length; i++) G.push(build(C, i));
    for (const b of C.buildings) if (b.z > 80) b.m.visible = false;
    const sc = C.sun.shadow.camera; sc.left = -360; sc.right = 360; sc.top = 360; sc.bottom = -360; sc.far = 1400; sc.updateProjectionMatrix();
  },
  update(C, st) {
    const i = idx(st.d);
    G.forEach((g, k) => { g.visible = k === i; });
    for (const b of C.buildings) if (b.z > 80) b.m.visible = false;
    for (const tr of C.trees) if (tr.g.position.z > 18 && tr.g.position.z < 70) tr.g.visible = false;
  },
});
