// FS-V «لو بنينا زي النمل الأبيض؟» — termites build mounds ~1,000x their own length. At the same ratio a 1.7 m human
// would build a 1.7 km tower. We build it in the park, 100 m a day.
// Facts: a worker termite is ~5 mm long; Macrotermes / cathedral termite mounds reach ~8-9 m (1,000-1,800x the
// builder); mounds breathe through their porous walls and chimneys, driven by wind and the daily heat swing
// (Turner & Soar 2008; King, Ocko & Mahadevan, PNAS 112, 11589 (2015)); Harare's Eastgate Centre (1996) copied the
// idea to cool itself with little air-conditioning. Eiffel Tower 330 m; Burj Khalifa 828 m; low clouds ~1-2 km.
// Stage checks (H = 100 m x d): d3.4 340 m > 330; d8.3 830 m > 828; d14 1.4 km (cloud layer).
import { makeEpisode, AR, ARN, clamp } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';
import { glowTex } from './aprkit.js';

const HT = d => Math.max(8, 100 * d), CZ = 40;
let mound, clouds, mini, eif, burj;
function view(d, t) {
  if (d < 1 && t < 8) return { p: [16, 3, 60], p2: [15, 3.2, 58], look: [0, 7.5, 40], fov: 55 };
  const H = HT(d) + 6, sw = Math.sin(t * 0.22) * H * 0.04;
  const p = [H * 0.45 + 30 + sw, 4 + H * 0.28, CZ + 40 + H * 1.15];
  return { p, p2: p, look: [0, H * 0.48, CZ], fov: 55 };
}
export default makeEpisode({
  title: 'لو بنينا زي النمل الأبيض؟',
  hook: 'ده برج قد بيت النمل… بعد ١٧ يوم!',
  end: 17, hookShot: 'AER_MID', sound: 'wind', reveal: 26.0,
  shots: SHOTS,
  stages: [
    [4.3, 8.0, '', 0, 0, 'النهارده: بيت نمل أبيض طوله ٨ متر.', 'النملة اللي بنته طولها حوالي نص سنتي'],
    [8.0, 11.5, '', 0, 2, 'لو بنينا بنفس النسبة… كل يوم ١٠٠ متر.', 'بيتهم أطول منهم حوالي ١٠٠٠ مرة'],
    [11.5, 15.0, '', 3.4, 5, 'أطول من برج إيفل!', 'برج إيفل ٣٣٠ متر'],
    [15.0, 18.5, '', 8.3, 9.5, 'أطول من برج خليفة!', 'البرج ٨٢٨ متر'],
    [18.5, 22.0, '', 10, 12, 'فيه مداخن بتهوي البيت كله… من غير تكييف.', 'مبنى في زيمبابوي اتبنى بنفس الفكرة'],
    [22.0, 26.0, '', 14, 15.5, 'راسه وسط السحاب!', ''],
    [26.0, 30.0, '', 15.5, 16.6, 'كيلو و٧٠٠ متر!', ''],
    [30.0, 38.0, '', 16.6, 17, 'ده بيت النمل… لو كنا قدهم!', ''],
  ],
  num: d => ARN(HT(d)) + ' متر',
  lbl: 'طول البرج',
  stats: d => d < 1 ? ['بيت النمل الحقيقي'] : ['زي ما النملة بتبني'],
  ask: 'تسكن في الدور الكام؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: (d, t) => ({ shot: view(d, t), k: 0, people: 0.7 }),
  init(C) {
    const { THREE } = C, R = C.rng(17);
    const tex = canvasTex(C, 256, (g, s) => { for (let y = 0; y < s; y += 4) { g.fillStyle = ['#b5653a', '#a8592f', '#c27447', '#9c4f2a', '#b86a3c'][Math.floor(R() * 5)]; g.fillRect(0, y, s, 4); }
      for (let i = 0; i < 90; i++) { g.fillStyle = 'rgba(70,30,15,0.85)'; g.beginPath(); g.ellipse(R() * s, R() * s, 3 + R() * 4, 5 + R() * 6, 0, 0, 6.3); g.fill(); } });
    tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(3, 6);
    const mat = new THREE.MeshStandardMaterial({ map: tex, roughness: 1, flatShading: true });
    // unit mound 1 m tall: a lumpy main spire + side spires + chimneys (cathedral mound shape)
    mound = new THREE.Group();
    const spire = (r0, r1, h, x, z, seed) => { const g = new THREE.CylinderGeometry(r1, r0, h, 14, 12); const P = g.attributes.position, rr = C.rng(seed);
      for (let i = 0; i < P.count; i++) { const y = P.getY(i), k = 1 + 0.14 * Math.sin(y / h * 19 + rr() * 2) + 0.07 * (rr() - 0.5); P.setX(i, P.getX(i) * k); P.setZ(i, P.getZ(i) * k); }
      g.computeVertexNormals(); const m = new THREE.Mesh(g, mat); m.position.set(x, h / 2, z); m.castShadow = true; mound.add(m); return m; };
    spire(0.22, 0.02, 1.0, 0, 0, 1); spire(0.16, 0.02, 0.72, 0.17, 0.06, 2); spire(0.15, 0.02, 0.6, -0.15, 0.08, 3);
    spire(0.12, 0.015, 0.52, 0.05, -0.16, 4); spire(0.1, 0.01, 0.42, -0.08, -0.13, 5); spire(0.34, 0.2, 0.16, 0, 0, 6);
    for (let i = 0; i < 9; i++) { const a = R() * 6.28, r = 0.08 + R() * 0.12; const h = new THREE.Mesh(new THREE.CircleGeometry(0.012 + R() * 0.01, 10), new THREE.MeshBasicMaterial({ color: 0x2a140a }));
      const y = 0.15 + R() * 0.55; h.position.set(Math.cos(a) * r * (1 - y * 0.6), y, Math.sin(a) * r * (1 - y * 0.6)); h.lookAt(Math.cos(a) * 3, y, Math.sin(a) * 3); mound.add(h); }
    mound.position.set(0, 0, CZ); C.scene.add(mound);
    // a person for scale next to the real mound on day 0
    mini = new THREE.Group(); const b = new THREE.Mesh(new THREE.CylinderGeometry(0.25, 0.28, 1.1, 8), new THREE.MeshStandardMaterial({ color: 0x1e88e5 })); b.position.y = 0.95;
    const hd = new THREE.Mesh(new THREE.SphereGeometry(0.2, 10, 8), new THREE.MeshStandardMaterial({ color: 0xc98b5e })); hd.position.y = 1.65; mini.add(b); mini.add(hd);
    mini.position.set(4.2, 0, CZ + 3); C.scene.add(mini);
    // famous towers beside it for scale (true heights; they stay, the mound grows)
    const ext = (pts, h, col) => { const sh = new THREE.Shape(); pts.forEach(([x, y], i) => i ? sh.lineTo(x, y) : sh.moveTo(x, y)); sh.closePath();
      const g = new THREE.ExtrudeGeometry(sh, { depth: 0.06, bevelEnabled: false }); g.scale(h, h, h);
      const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0.6, depthTest: false, depthWrite: false })); m.renderOrder = 5; C.scene.add(m); return m; };
    eif = ext([[-0.38, 0], [-0.2, 0], [-0.1, 0.17], [0.1, 0.17], [0.2, 0], [0.38, 0], [0.16, 0.2], [0.07, 0.45], [0.03, 0.75], [0.006, 1], [-0.006, 1], [-0.03, 0.75], [-0.07, 0.45], [-0.16, 0.2]], 330, 0xffffff);
    burj = ext([[-0.09, 0], [0.09, 0], [0.07, 0.3], [0.05, 0.55], [0.03, 0.75], [0.012, 0.88], [0.003, 1], [-0.003, 1], [-0.012, 0.88], [-0.03, 0.75], [-0.05, 0.55], [-0.07, 0.3]], 828, 0xbfe6ff);
    const cp = []; for (let i = 0; i < 420; i++) cp.push((R() - 0.5) * 5000, 1150 + R() * 350, CZ - 2500 + R() * 4200);
    const cg = new THREE.BufferGeometry(); cg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(cp), 3));
    clouds = new THREE.Points(cg, new THREE.PointsMaterial({ map: glowTex(C, 'rgba(255,255,255,0.95)', 'rgba(255,255,255,0)', 64), size: 900, sizeAttenuation: true, transparent: true, depthWrite: false, fog: false }));
    C.scene.add(clouds);
  },
  update(C, st) {
    const H = HT(st.d); mound.scale.set(H * 0.9, H, H * 0.9);
    mini.visible = H < 60;
    eif.visible = st.d >= 3 && st.d < 8.2; burj.visible = st.d >= 8.2; eif.position.set(-0.14 * H, 0, CZ); burj.position.set(0.16 * H, 0, CZ);
    for (const b of C.buildings) b.m.visible = !(b.z > 60);
    for (const tr of C.trees) { const p = tr.g.position; if (Math.hypot(p.x, (p.z - CZ)) < 0.36 * H + 2 || (H < 60 && p.z > CZ - 5 && Math.abs(p.x - 15) < 30)) tr.g.visible = false; }
    const dist = (H + 6) * 1.3;
    C.camera.near = Math.max(0.3, dist * 0.003); C.camera.far = dist * 6 + 4000; C.camera.updateProjectionMatrix();
    C.scene.fog.near = Math.max(300, dist * 1.4); C.scene.fog.far = Math.max(1500, dist * 6);
    clouds.visible = H > 700; clouds.material.opacity = clamp((H - 700) / 500) * 0.9;
    C.sun.shadow.camera.far = 4000; C.sun.shadow.camera.updateProjectionMatrix();
  },
});
