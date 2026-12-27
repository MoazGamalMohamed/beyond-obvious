// FS-V «لو كل يوم طيارة أكبر نزلت في شارعك؟» — each day a bigger plane parks in the park across the street.
// Facts (manufacturer data): Cessna 172 wingspan 11 m, the most-built plane ever; Boeing 737-800 wingspan 35.8 m,
// ~160-189 seats; Airbus A380 wingspan 79.8 m, two full passenger decks, certified for up to 853 passengers, the
// largest airliner; Antonov An-225 Mriya wingspan 88.4 m, max take-off weight 640 t, the heaviest plane ever, destroyed
// at Hostomel in 2022; Stratolaunch Roc wingspan 117 m, the widest wingspan ever flown (first flight 2019), twin
// fuselage. A football pitch is about 105 m long and 68 m wide; the street (road + sidewalks) here is about 22 m.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';

//            span  length  fuse r  name                   look
const P = [[11, 8.3, 0.75, 'سيسنا ١٧٢'], [35.8, 39.5, 2.0, 'بوينج ٧٣٧'], [79.8, 72.7, 3.6, 'إيرباص ٣٨٠'],
  [88.4, 84, 3.4, 'أنتونوف ٢٢٥'], [117, 73, 2.6, 'ستراتولونش']];
const Z0 = 40;
let G = [];
const idx = d => Math.min(4, Math.floor(d + 1e-6));
function mat(C, col, o = {}) { return new C.THREE.MeshStandardMaterial(Object.assign({ color: col, roughness: 0.55, flatShading: true }, o)); }
function fuselage(C, g, L, r, col, x = 0) {
  const { THREE } = C, body = new THREE.Mesh(new THREE.CylinderGeometry(r, r, L * 0.72, 16), mat(C, col));
  body.rotation.x = Math.PI / 2; body.position.set(x, 0, 0); g.add(body);
  const nose = new THREE.Mesh(new THREE.SphereGeometry(r, 16, 10, 0, Math.PI * 2, 0, Math.PI / 2), mat(C, col)); nose.rotation.x = -Math.PI / 2; nose.scale.set(1, 1.6, 1); nose.position.set(x, 0, -L * 0.36); g.add(nose);
  const tail = new THREE.Mesh(new THREE.ConeGeometry(r, L * 0.28, 16), mat(C, col)); tail.rotation.x = Math.PI / 2; tail.position.set(x, r * 0.25, L * 0.36 + L * 0.14); tail.scale.set(1, 1, 0.8); g.add(tail);
  // cockpit windows + a row of cabin windows
  const win = new THREE.Mesh(new THREE.BoxGeometry(r * 1.2, r * 0.35, r * 0.6), mat(C, 0x1b2a3a)); win.position.set(x, r * 0.55, -L * 0.36 - r * 0.6); g.add(win);
  return body;
}
function wing(C, g, span, chord, sweep, y, z, col, thick = 0.4) {
  const { THREE } = C, s = new THREE.Shape(), h = span / 2;
  s.moveTo(0, 0); s.lineTo(h, sweep); s.lineTo(h, sweep + chord * 0.35); s.lineTo(0, chord); s.lineTo(-h, sweep + chord * 0.35); s.lineTo(-h, sweep); s.closePath();
  const m = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: thick, bevelEnabled: false }), mat(C, col));
  m.rotation.x = Math.PI / 2; m.position.set(0, y, z); g.add(m); return m;
}
function fin(C, g, h, chord, x, y, z, col) {
  const { THREE } = C, s = new THREE.Shape(); s.moveTo(0, 0); s.lineTo(chord, 0); s.lineTo(chord, h); s.lineTo(chord * 0.6, h); s.closePath();
  const m = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: 0.3, bevelEnabled: false }), mat(C, col));
  m.rotation.y = -Math.PI / 2; m.position.set(x + 0.15, y, z); g.add(m); return m;
}
function engine(C, g, r, l, x, y, z, col = 0xcfd8dc) {
  const { THREE } = C, e = new THREE.Mesh(new THREE.CylinderGeometry(r, r * 0.85, l, 14), mat(C, col)); e.rotation.x = Math.PI / 2; e.position.set(x, y, z); g.add(e);
  const f = new THREE.Mesh(new THREE.CircleGeometry(r * 0.8, 14), mat(C, 0x263238)); f.position.set(x, y, z - l / 2 - 0.02); f.rotation.y = Math.PI; g.add(f);
}
function build(C, i) {
  const { THREE } = C, g = new THREE.Group(), [S, L, r] = P[i];
  if (i === 0) {           // Cessna 172: high wing, prop
    fuselage(C, g, L, r, 0xffffff); wing(C, g, S, 1.5, 0, r * 1.05, -L * 0.1, 0xffffff, 0.15);
    wing(C, g, 3.4, 1.0, 0.3, 0, L * 0.38, 0xffffff, 0.1); fin(C, g, 1.6, 1.3, 0, 0.2, L * 0.42, 0xd32f2f);
    const stripe = new THREE.Mesh(new THREE.CylinderGeometry(r * 1.01, r * 1.01, L * 0.5, 16, 1, true), mat(C, 0xd32f2f)); stripe.rotation.x = Math.PI / 2; stripe.scale.set(1, 1, 0.12); stripe.position.y = -r * 0.35; g.add(stripe);
    const prop = new THREE.Mesh(new THREE.BoxGeometry(1.9, 0.12, 0.05), mat(C, 0x222222)); prop.position.set(0, 0, -L * 0.36 - r * 1.65); g.add(prop); g.userData.prop = prop;
  }
  if (i === 1) {           // 737: low swept wing, two engines, blue tail
    fuselage(C, g, L, r, 0xf5f7fa); wing(C, g, S, 6, 6, -r * 0.55, -L * 0.08, 0xdfe5ea);
    for (const x of [-6, 6]) engine(C, g, 0.95, 4, x, -r * 1.05, -L * 0.1, 0xb0bec5);
    wing(C, g, 14, 3, 2, r * 0.2, L * 0.36, 0xdfe5ea, 0.2); fin(C, g, 7, 6, 0, r * 0.6, L * 0.3, 0x1565c0);
  }
  if (i === 2) {           // A380: two decks, 4 engines
    const b = fuselage(C, g, L, r, 0xffffff); b.scale.set(1, 1, 1.25);
    wing(C, g, S, 14, 15, -r * 0.7, -L * 0.12, 0xe0e6ec, 0.8);
    for (const x of [-26, -14, 14, 26]) engine(C, g, 1.5, 6, x, -r * 1.2, -L * 0.12 + Math.abs(x) * 0.45, 0xb0bec5);
    wing(C, g, 30, 7, 5, r * 0.4, L * 0.35, 0xe0e6ec, 0.4); fin(C, g, 14, 12, 0, r * 0.9, L * 0.28, 0x00838f);
    for (const yy of [0.25, -0.35]) { const w = new THREE.Mesh(new THREE.BoxGeometry(r * 2.02, 0.35, L * 0.55), mat(C, 0x26323d)); w.position.set(0, yy * r * 1.25, -L * 0.02); w.scale.set(1, 1, 1); g.add(w); }
  }
  if (i === 3) {           // An-225: high wing, 6 engines, twin tail
    fuselage(C, g, L, r, 0xeef1f4); wing(C, g, S, 12, 9, r * 0.9, -L * 0.12, 0xe3e8ec, 0.8);
    for (const x of [-30, -21, -12, 12, 21, 30]) engine(C, g, 1.2, 5.5, x, r * 0.45, -L * 0.12 + Math.abs(x) * 0.28, 0xffd54f);
    wing(C, g, 32, 7, 3, r * 0.9, L * 0.36, 0xe3e8ec, 0.4);
    for (const x of [-16, 16]) fin(C, g, 9, 7, x, r * 0.9, L * 0.4, 0x1e88e5);
    const stripe = new THREE.Mesh(new THREE.BoxGeometry(r * 2.04, 0.9, L * 0.7), mat(C, 0xffc400)); stripe.position.y = -r * 0.1; g.add(stripe);
    const stripe2 = stripe.clone(); stripe2.material = mat(C, 0x1565c0); stripe2.position.y = r * 0.25; g.add(stripe2);
  }
  if (i === 4) {           // Stratolaunch Roc: two fuselages 28 m apart, straight high wing, 6 engines in the middle
    for (const x of [-14, 14]) { const b = fuselage(C, g, L, r, 0xffffff, x); const parts = g.children.slice(-4); parts.forEach(p => { if (p !== b) p.position.x = x; });
      fin(C, g, 12, 8, x, r * 0.6, L * 0.34, 0xf4511e); }
    wing(C, g, S, 9, 0, r * 0.7, -L * 0.1, 0xeceff1, 0.9); wing(C, g, 34, 5, 0, r * 0.7, L * 0.38, 0xeceff1, 0.4);
    for (const x of [-46, -38, -30, 30, 38, 46]) engine(C, g, 1.1, 5.5, x, r * 0.1, -L * 0.13, 0xb0bec5);
  }
  g.position.set(0, r * 1.4 + (i === 0 ? 0.3 : 1.2), Z0); g.rotation.y = Math.PI; /* nose to the south, towards the camera */ g.traverse(o => { if (o.isMesh) o.castShadow = true; }); C.scene.add(g); return g;
}
function planeShot(i, t, hi = 0) {                     // 3/4 front view, sized to the wingspan
  const S = P[i][0], sw = Math.sin(t * 0.3) * 0.03 * S;
  return { p: [-0.55 * S - 4 + sw, 0.16 * S + 2.5 + hi * 0.45 * S, Z0 + 0.75 * S + 8], look: [0, 0.22 * S + 2, Z0 - 0.1 * S], fov: 56 };
}
export default makeEpisode({
  title: 'لو كل يوم طيارة أكبر نزلت في شارعك؟',
  hook: 'ده شكل الجنينة بعد ٤ أيام!',
  end: 4, hookShot: 'PL_HI', sound: 'wind', reveal: 26.0,
  shots: Object.assign({}, SHOTS, { PL_HI: planeShot(4, 0, 1) }),
  stages: [
    [4.3, 8.0, '', 0, 0, 'النهارده: طيارة صغيرة نزلت في الجنينة.', 'سيسنا ١٧٢: جناحها ١١ متر'],
    [8.0, 11.5, '', 0, 0.98, 'كل يوم هتنزل طيارة أكبر.', ''],
    [11.5, 15.0, '', 1, 1, 'بوينج ٧٣٧: جناحها أعرض من الشارع!', 'حوالي ٣٦ متر… وحوالي ١٨٠ راكب'],
    [15.0, 18.5, '', 2, 2, 'إيرباص ٣٨٠: أكبر طيارة ركاب!', 'جناحها حوالي ٨٠ متر… لحد ٨٥٣ راكب'],
    [18.5, 22.0, '', 2, 2, 'فيها دورين ركاب فوق بعض!', ''],
    [22.0, 26.0, '', 3, 3, 'أنتونوف ٢٢٥: أتقل طيارة في التاريخ!', 'لحد ٦٤٠ طن… واتدمرت سنة ٢٠٢٢'],
    [26.0, 30.0, '', 4, 4, 'ستراتولونش: أعرض جناح طار في الدنيا!', '١١٧ متر… أطول من ملعب الكورة'],
    [30.0, 38.0, '', 4, 4, 'جسمين… وجناح واحد!', ''],
  ],
  num: d => AR(Math.round(P[idx(d)][0])) + ' متر',
  lbl: 'عرض الجناح',
  day: d => 'اليوم ' + AR(idx(d)),
  stats: d => [P[idx(d)][3]],
  ask: 'تركب أنهي طيارة فيهم؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: (d, t) => {
    const i = idx(d), side = t >= 18.5 && t < 22 ? 1 : 0, hi = t >= 30 || t < 3 ? 1 : 0;
    const s = planeShot(i, t, hi);
    if (side) { const S = P[2][0]; s.p = [-0.55 * S, 0.05 * S + 3, Z0 + 0.35 * S]; s.look = [0, 0.12 * S + 4, Z0 - 0.05 * S]; }
    return { shot: s, k: 0, people: 0.4 };
  },
  init(C) {
    for (let i = 0; i < P.length; i++) G.push(build(C, i));
    const lawn = new C.THREE.Mesh(new C.THREE.PlaneGeometry(1400, 500), new C.THREE.MeshStandardMaterial({ color: 0x7cc576 }));   // grass beyond the park
    lawn.rotation.x = -Math.PI / 2; lawn.position.set(0, 0.025, 72 + 250); C.scene.add(lawn);
  },
  update(C, st) {
    const i = idx(st.d);
    G.forEach((g, j) => { g.visible = j === i; });
    if (G[0].userData.prop) G[0].userData.prop.rotation.z = st.t * 40;
    for (const b of C.buildings) b.m.visible = !(b.z > 60);
    const [S, L] = P[i];
    for (const tr of C.trees) { const p = tr.g.position; if (Math.abs(p.x) < S / 2 + 4 && Math.abs(p.z - Z0) < L / 2 + 6) tr.g.visible = false; }
  },
});
