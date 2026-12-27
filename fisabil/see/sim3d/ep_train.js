// FS-V «لو عربيات القطر اتضاعفت كل يوم؟» — a train with one wagon today; every day twice as many wagons.
// Facts: the longest train ever ran in Western Australia in 2001 (BHP iron ore): 682 wagons, about 7.3 km long, pulled
// by 8 locomotives (Guinness World Records). A freight wagon is about 11 m long.
import { makeEpisode, AR, ARN, bigWords } from './story.js';
import { SHOTS } from './shots.js';

let rail, wag, loco, PATH = [], CUM = [];
const WL = 11, NW = 4200, W = d => Math.round(Math.pow(2, d)), LEN = d => (W(d) + 1) * WL;
function buildPath() {                                     // station -> east along the road -> spiral around the city
  for (let x = 0; x <= 650; x += 5) PATH.push([x, 2.5]);
  const cx = 0, cz = -80, R0 = Math.hypot(650 - cx, 2.5 - cz), th0 = Math.atan2(2.5 - cz, 650 - cx), b = 34 / (2 * Math.PI);
  for (let f = 0.004; f < 80; f += 0.004) { const R = R0 + b * f, th = th0 - f; PATH.push([cx + R * Math.cos(th), cz + R * Math.sin(th)]); }
  CUM = [0]; for (let i = 1; i < PATH.length; i++) CUM.push(CUM[i - 1] + Math.hypot(PATH[i][0] - PATH[i - 1][0], PATH[i][1] - PATH[i - 1][1]));
}
function at(s) {                                           // position + heading at arc length s
  let lo = 0, hi = CUM.length - 1; s = Math.max(0, Math.min(CUM[hi], s));
  while (hi - lo > 1) { const m = (lo + hi) >> 1; if (CUM[m] < s) lo = m; else hi = m; }
  const k = (s - CUM[lo]) / Math.max(1e-6, CUM[hi] - CUM[lo]), a = PATH[lo], b = PATH[hi];
  return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, Math.atan2(-(b[1] - a[1]), b[0] - a[0])];
}
const kmTxt = m => m < 1000 ? ARN(Math.round(m)) + ' م' : AR(+(m / 1000).toFixed(m < 10000 ? 1 : 0)) + ' كيلو';
export default makeEpisode({
  title: 'لو عربيات القطر اتضاعفت كل يوم؟',
  hook: 'ده شكل القطر بعد ١٢ يوم!',
  end: 12, hookShot: 'MAP', sound: 'city', reveal: 22.0,
  shots: Object.assign({}, SHOTS, {
    TR0: { p: [-26, 6, 26], p2: [-22, 6, 24], look: [12, 1.5, 2.5], fov: 50 },
    TRL: { p: [200, 80, 230], p2: [220, 76, 210], look: [330, 0, 0], fov: 55 },
    MAP: { p: [300, 1900, 1500], p2: [280, 1850, 1450], look: [0, 0, -100], fov: 55 } }),
  stages: [
    [4.3, 8.0, 'TR0', 0, 0, 'النهارده: قطر بعربية واحدة', 'العربية طولها حوالي ١١ متر'],
    [8.0, 11.5, 'AER_LOW', 0, 5, 'كل يوم عدد العربيات بيتضاعف…', ''],
    [11.5, 15.0, 'TRL', 5, 7, 'القطر بقى أطول من ٣ ملاعب كورة!', ''],
    [15.0, 18.5, 'AER_HI', 7, 9, 'القطر طلع برة المدينة.', ''],
    [18.5, 22.0, 'MAP', 9.5, 10, 'كسر رقم أطول قطر في التاريخ!', 'أستراليا ٢٠٠١: ٦٨٢ عربية… طوله حوالي ٧ كيلو'],
    [22.0, 26.0, 'MAP', 10, 11, 'القطر لف حوالين المدينة.', ''],
    [26.0, 30.0, 'MAP', 11, 12, 'بقى أطول من ٢٠ كيلو!', ''],
    [30.0, 38.0, 'MAP', 12, 12, 'وكل ده بدأ بعربية واحدة.', ''],
  ],
  num: d => bigWords(W(d)),
  lbl: 'عدد العربيات',
  stats: d => { const s = ['طوله: ' + kmTxt(LEN(d))]; if (d >= 6) s.push('عشان يعدي المزلقان: ' + AR(Math.max(1, Math.round(LEN(d) / 1000))) + ' دقيقة'); return s; },
  ask: 'استنيت قطر قد إيه عند المزلقان؟',
  state: d => ({ people: 1 }),
  init(C) {
    const { THREE } = C; buildPath();
    const cols = [0x1e88e5, 0xfdd835, 0x43a047, 0xfb8c00, 0x8e24aa, 0xe53935, 0x00acc1];
    wag = new THREE.InstancedMesh(new THREE.BoxGeometry(WL - 1, 3.2, 3), new THREE.MeshStandardMaterial({ roughness: 0.6, flatShading: true }), NW);
    wag.castShadow = true; wag.frustumCulled = false; C.scene.add(wag);
    for (let i = 0; i < NW; i++) wag.setColorAt(i, new THREE.Color(cols[i % cols.length]));
    loco = new THREE.Group();
    const lb = new THREE.Mesh(new THREE.BoxGeometry(14, 3.8, 3.2), new THREE.MeshStandardMaterial({ color: 0xd32f2f, flatShading: true })); lb.position.y = 2.6; loco.add(lb);
    const cab = new THREE.Mesh(new THREE.BoxGeometry(4, 1.6, 3.2), new THREE.MeshStandardMaterial({ color: 0xffeb3b })); cab.position.set(-3, 5.2, 0); loco.add(cab);
    const nose = new THREE.Mesh(new THREE.BoxGeometry(1.5, 2.4, 3.2), new THREE.MeshStandardMaterial({ color: 0x212121 })); nose.position.set(7.6, 2, 0); loco.add(nose);
    loco.traverse(o => { if (o.isMesh) o.castShadow = true; }); C.scene.add(loco);
    // the rail line itself (thin dark ribbon along the whole path)
    const pts = PATH.filter((_, i) => i % 3 === 0).map(p => new THREE.Vector3(p[0], 0.25, p[1]));
    rail = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), pts.length * 2, 1.2, 3, false), new THREE.MeshStandardMaterial({ color: 0x5d4037 }));
    rail.scale.y = 0.2; C.scene.add(rail);
    for (const c of C.cars) if (Math.abs(c.position.z - 3.4) < 0.5) c.visible = false;     // clear the lane the train uses
  },
  update(C, st) {
    const { THREE } = C, n = Math.min(NW, W(st.d)), L = LEN(st.d), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0);
    const WS = Math.max(1, C.camera.position.y / 350);                   // seen from very high, draw the wagons wider so the line reads
    rail.scale.set(1, 0.2, 1);
    const [lx, lz, lh] = at(L - 7); loco.position.set(lx, 0, lz); loco.rotation.y = lh;
    for (let i = 0; i < NW; i++) {
      if (i >= n) { m4.makeScale(0, 0, 0); wag.setMatrixAt(i, m4); continue; }
      const [x, z, h] = at(L - 14 - WL * (i + 0.5)); q.setFromAxisAngle(up, h); m4.compose(new THREE.Vector3(x, 2.3, z), q, new THREE.Vector3(1, WS, WS)); wag.setMatrixAt(i, m4);
    }
    wag.instanceMatrix.needsUpdate = true;
    rail.geometry.setDrawRange(0, Math.ceil(rail.geometry.index.count * Math.min(1, (L + 30) / CUM[CUM.length - 1]) / 3) * 3);
    for (const c of C.cars) if (Math.abs(c.position.z - 3.4) < 0.5) c.visible = false;
    const hi = C.camera.position.y > 300; C.scene.fog.near = hi ? 2500 : 300; C.scene.fog.far = hi ? 6000 : 1600;
    C.camera.far = 8000; C.camera.updateProjectionMatrix();
  },
});
