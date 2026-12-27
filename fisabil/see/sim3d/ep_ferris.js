// FS-V «لو عجلة الملاهي كبرت الضعف كل يوم؟» — a Ferris wheel in the park, twice as tall every day.
// Height H = 80 m x 2^d. Facts: the first Ferris wheel (Chicago, 1893) was ~80 m tall; London Eye 135 m; Ain Dubai,
// the tallest observation wheel, ~250 m (Guinness 2021); Burj Khalifa 828 m (CTBUH); low clouds form around 1-2 km;
// Everest 8,849 m (2020 survey); airliners cruise around 10-12 km; above ~3-4 km people need extra oxygen to stay
// alert (FAA rules require oxygen for pilots above ~12,500 ft, 3.8 km).
// Stage checks (H at stage start): d1.65 251 m > 250; d3.4 845 m > 828; d5 2.6 km (clouds); d6.8 8.9 km > 8,849 m;
//   d7 10.2 km (cruise height); d7.2 11.8 km.
import { makeEpisode, AR, clamp } from './story.js';
import { SHOTS } from './shots.js';
import { glowTex } from './aprkit.js';

const H0 = 80, HT = d => H0 * Math.pow(2, d), CZ = 42;
let wheel, rot, cabs, NC = 2400, clouds, trails = [];
const MARKS = [[135, 'عين لندن'], [250, 'عين دبي'], [828, 'برج خليفة'], [8849, 'قمة إفرست'], [10000, 'الطيارات']];
const hTxt = h => h < 1000 ? AR(Math.round(h)) + ' متر' : AR((h / 1000).toFixed(1)).replace('.', '٫') + ' كيلو';
function view(d, t) {
  const H = HT(d) + 10;
  const p = [20 + H * 0.42 + Math.sin(t * 0.2) * H * 0.03, 4 + H * 0.3, CZ + 40 + H * 1.25];
  return { p, p2: p, look: [0, H * 0.5, CZ], fov: 52 };
}
export default makeEpisode({
  title: 'لو عجلة الملاهي كبرت الضعف كل يوم؟',
  hook: 'دي عجلة الملاهي… بعد ٧ أيام!',
  end: 7.3, hookShot: 'AER_MID', sound: 'wind', reveal: 26.0,
  shots: SHOTS,
  stages: [
    [4.3, 8.0, '', 0, 0, 'النهارده: عجلة قد أول عجلة في التاريخ.', 'شيكاغو ١٨٩٣: حوالي ٨٠ متر'],
    [8.0, 11.5, '', 0, 1.2, 'كل يوم طولها بيبقى الضعف.', ''],
    [11.5, 15.0, '', 1.65, 2.2, 'أعلى من أكبر عجلة في الدنيا!', 'عين دبي: حوالي ٢٥٠ متر'],
    [15.0, 18.5, '', 3.4, 4.0, 'أعلى من برج خليفة!', 'البرج ٨٢٨ متر'],
    [18.5, 22.0, '', 5.0, 5.8, 'الكابينة اللي فوق جوه السحاب.', ''],
    [22.0, 26.0, '', 6.8, 7.0, 'أعلى من قمة إفرست!', 'إفرست ٨٨٤٩ متر'],
    [26.0, 30.0, '', 7.0, 7.2, 'قد ارتفاع الطيارات!', 'الطيارات بتطير على حوالي ١٠ كيلو'],
    [30.0, 38.0, '', 7.2, 7.3, 'هتحتاج أكسجين عشان تركبها!', 'فوق ٤ كيلو الهوا بيخف'],
  ],
  num: d => hTxt(HT(d)),
  lbl: 'طول العجلة',
  stats: d => { const H = HT(d), m = MARKS.filter(x => H >= x[0]).pop(); return m ? ['أعلى من: ' + m[1]] : []; },
  ask: 'تركبها لحد فين؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: (d, t) => ({ shot: view(d, t), k: 0, people: 1 }),
  init(C) {
    const { THREE } = C;
    wheel = new THREE.Group(); rot = new THREE.Group(); wheel.add(rot); C.scene.add(wheel);
    const steel = new THREE.MeshLambertMaterial({ color: 0xf2f4f8, emissive: 0x9aa6b8, emissiveIntensity: 0.25 });
    const red = new THREE.MeshLambertMaterial({ color: 0xff4d6d, emissive: 0x802030, emissiveIntensity: 0.3 });
    const R = 36;                                          // unit wheel: 80 m tall, rim radius 36 m, hub at 40 m
    for (const z of [-3, 3]) { const rim = new THREE.Mesh(new THREE.TorusGeometry(R, 0.8, 8, 96), red); rim.position.z = z; rot.add(rim); }
    const hubR = new THREE.Mesh(new THREE.TorusGeometry(R * 0.35, 0.5, 6, 48), steel); rot.add(hubR);
    for (let i = 0; i < 32; i++) {
      const a = i / 32 * Math.PI * 2, sp = new THREE.Mesh(new THREE.CylinderGeometry(0.25, 0.25, R, 5), steel);
      sp.position.set(Math.cos(a) * R / 2, Math.sin(a) * R / 2, (i % 2 ? 3 : -3)); sp.rotation.z = a - Math.PI / 2; rot.add(sp);
    }
    const hub = new THREE.Mesh(new THREE.CylinderGeometry(2.2, 2.2, 9, 16), steel); hub.rotation.x = Math.PI / 2; wheel.add(hub);
    for (const [sx, sz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) {
      const a = new THREE.Vector3(sx * 24, -40, sz * 9), b = new THREE.Vector3(0, 0, sz * 4.5), L = a.distanceTo(b);
      const leg = new THREE.Mesh(new THREE.CylinderGeometry(0.9, 1.3, L, 8), steel);
      leg.position.copy(a).add(b).multiplyScalar(0.5); leg.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), b.clone().sub(a).normalize()); wheel.add(leg);
    }
    cabs = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1.2, 1), new THREE.MeshLambertMaterial({ color: 0xffffff, emissive: 0x333333 }), NC);
    const pal = [0xffd23a, 0x3ad1ff, 0x7cf07c, 0xff8ad8, 0xff9f1a, 0xb28dff], c = new THREE.Color();
    for (let i = 0; i < NC; i++) cabs.setColorAt(i, c.set(pal[i % pal.length]));
    cabs.frustumCulled = false; C.scene.add(cabs);
    // clouds at 1.5-2.5 km, contrails at ~10.5 km
    const R2 = C.rng(91), cp = [];
    for (let i = 0; i < 260; i++) cp.push((R2() - 0.5) * 16000, 1500 + R2() * 1000, CZ - 8000 + R2() * 12000);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(cp), 3));
    clouds = new THREE.Points(g, new THREE.PointsMaterial({ map: glowTex(C, 'rgba(255,255,255,0.95)', 'rgba(255,255,255,0)', 64), size: 1100, sizeAttenuation: true, transparent: true, depthWrite: false, fog: false }));
    C.scene.add(clouds);
    for (let i = 0; i < 4; i++) {
      const tr = new THREE.Mesh(new THREE.BoxGeometry(3000, 25, 25), new THREE.MeshBasicMaterial({ color: 0xffffff, fog: false, transparent: true, opacity: 0.9 }));
      tr.position.set(-3500 + i * 2200, 8600 + i * 420, CZ - 600 - i * 300); tr.rotation.z = 0.05 * (i - 1.5); tr.scale.set(1.6, 7, 1); C.scene.add(tr); trails.push(tr);
      const pl = new THREE.Mesh(new THREE.BoxGeometry(60, 12, 60), new THREE.MeshBasicMaterial({ color: 0xffffff, fog: false })); pl.position.set(1500, 0, 0); tr.add(pl);
    }
  },
  update(C, st) {
    const { THREE } = C, H = HT(st.d), s = H / H0, ang = st.t * 0.12;
    wheel.position.set(0, 40 * s, CZ); wheel.scale.setScalar(s); rot.rotation.z = ang;
    const Rw = 36 * s, n = Math.min(NC, Math.max(32, Math.round(2 * Math.PI * Rw / 14))), cs = Math.max(4.2, H / 110);
    const m = new THREE.Matrix4(), q = new THREE.Quaternion(), p = new THREE.Vector3(), sc = new THREE.Vector3(cs, cs, cs);
    for (let i = 0; i < NC; i++) {
      if (i >= n) { sc.set(0, 0, 0); p.set(0, -1e5, 0); m.compose(p, q, sc); cabs.setMatrixAt(i, m); continue; }
      const a = ang + i / n * Math.PI * 2; p.set(Math.cos(a) * Rw, 40 * s + Math.sin(a) * Rw - cs * 0.7, CZ + 0); sc.set(cs, cs, cs); m.compose(p, q, sc); cabs.setMatrixAt(i, m);
    }
    cabs.instanceMatrix.needsUpdate = true;
    const dist = (H + 10) * 1.4;
    C.camera.near = Math.max(0.5, dist * 0.004); C.camera.far = dist * 6 + 6000; C.camera.updateProjectionMatrix();
    C.scene.fog.near = Math.max(400, dist * 1.5); C.scene.fog.far = Math.max(1600, dist * 6);
    clouds.material.opacity = clamp((st.d - 3.6) / 1.2) * 0.9; clouds.visible = st.d > 3.6;
    const hi = clamp((st.d - 4) / 3), skyc = new THREE.Color(0x8fd0ff).lerp(new THREE.Color(0x2f6fd6), hi);
    C.scene.background = skyc; C.scene.fog.color.copy(new THREE.Color(0xcfe9ff).lerp(new THREE.Color(0x9cc6f0), hi));
    for (const tr of trails) { tr.visible = st.d > 6.3; tr.children[0].position.x = 1500; }
    for (const b of C.buildings) if (b.z > 60) b.m.visible = false;
    const sh = C.sun.shadow.camera; sh.far = 3000; sh.updateProjectionMatrix();
  },
});
