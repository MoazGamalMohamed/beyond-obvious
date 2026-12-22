// FS-V «لو بيبي الحوت الأزرق اتربى في شارعك؟» — a newborn blue whale grows up in your street (turned into a canal).
// Facts (NOAA Fisheries, blue whale): calves are born ~7-8 m long and ~2.5 t; they drink only milk and gain about
// 90 kg a day; they are weaned at ~6-7 months at ~16 m; adults reach up to ~30 m, the largest animal known to have
// ever lived. A city bus is ~12 m; an African elephant bull up to ~6 t; an adult person ~80-90 kg.
// Model: length L = 7 + 0.045 d m, mass = 2.5 + 0.09 d t (d in days, 200 days ~ 6.6 months -> 16 m, 20.5 t).
// Stage checks: d35 L 8.6 m > two cars (2 x 4.2 m); d60 7.9 t > 6 t elephant; d112 L 12.0 m (bus).
import { makeEpisode, AR, ARN, clamp } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';

const LEN = d => 7 + 0.045 * d, TON = d => 2.5 + 0.09 * d;
let whale, body, fluke, water, road, bus, elephant, pair = [];
function view(d, t) {
  const L = LEN(d), x = whaleX(t);
  const p = [x - L * 0.45, L * 0.36 + 2.5, 5 + L * 0.95];
  return { p, p2: p, look: [x + L * 0.05, 1.5 + L * 0.22, 0], fov: 55, wob: 0.2 };
}
const whaleX = t => -30 + 1.2 * t;
export default makeEpisode({
  title: 'لو بيبي الحوت الأزرق اتربى في شارعك؟',
  hook: 'ده البيبي… بعد ٢٠٠ يوم!',
  end: 200, hookShot: 'AER_LOW', sound: 'water', reveal: 26.0,
  shots: SHOTS,
  stages: [
    [4.3, 8.0, '', 0, 0, 'النهارده: بيبي حوت أزرق في الشارع.', 'طوله وهو بيتولد حوالي ٧ متر'],
    [8.0, 11.5, '', 0, 20, 'بيزيد حوالي ٩٠ كيلو كل يوم!', 'يعني بيزيد وزن راجل كبير كل يوم'],
    [11.5, 15.0, '', 35, 55, 'أطول من عربيتين ورا بعض.', ''],
    [15.0, 18.5, '', 60, 100, 'أتقل من فيل كبير!', 'الفيل الأفريقي لحد حوالي ٦ طن'],
    [18.5, 22.0, '', 112, 150, 'أطول من أتوبيس!', 'الأتوبيس حوالي ١٢ متر'],
    [22.0, 26.0, '', 150, 185, 'وكل ده من اللبن بس!', ''],
    [26.0, 30.0, '', 185, 200, 'بعد حوالي ٧ شهور: ١٦ متر و٢٠ طن!', ''],
    [30.0, 38.0, '', 200, 200, 'ولما يكبر: ٣٠ متر… أكبر حيوان عاش على الأرض!', ''],
  ],
  num: d => AR(LEN(d).toFixed(1)).replace('.', '٫') + ' متر',
  lbl: 'طول البيبي',
  day: d => 'اليوم ' + AR(Math.floor(d + 1e-6)),
  stats: d => ['الوزن: ' + AR(TON(d).toFixed(1)).replace('.', '٫') + ' طن'],
  ask: 'تسميه إيه؟',
  askSub: 'اكتب الاسم في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: (d, t) => ({ shot: view(d, t), k: 0, people: 0.6, walkSpeed: 0.6 }),
  init(C) {
    const { THREE } = C;
    // body: lathe profile along x (unit length 1), mottled blue-grey with a pale throat
    const prof = [[0, 0], [0.035, 0.01], [0.06, 0.04], [0.072, 0.1], [0.078, 0.2], [0.075, 0.35], [0.065, 0.5], [0.05, 0.65], [0.033, 0.78], [0.018, 0.88], [0.01, 0.95], [0.006, 1]];
    const g = new THREE.LatheGeometry(prof.map(([r, y]) => new THREE.Vector2(r, y)), 28); g.rotateZ(-Math.PI / 2); g.translate(-0.5, 0, 0); g.scale(1, 0.85, 1);
    const tex = canvasTex(C, 256, (c, s) => { c.fillStyle = '#4c74a3'; c.fillRect(0, 0, s, s); const r = C.rng(3);
      for (let i = 0; i < 500; i++) { c.fillStyle = r() < 0.5 ? 'rgba(160,190,215,0.55)' : 'rgba(55,80,110,0.5)'; c.beginPath(); c.ellipse(r() * s, r() * s * 0.6, 2 + r() * 6, 1 + r() * 3, r() * 3, 0, 6.3); c.fill(); }
      const gr = c.createLinearGradient(0, s * 0.62, 0, s); gr.addColorStop(0, 'rgba(200,215,225,0)'); gr.addColorStop(1, 'rgba(215,228,236,1)'); c.fillStyle = gr; c.fillRect(0, s * 0.55, s, s * 0.45);
      c.strokeStyle = 'rgba(120,140,160,0.6)'; for (let y = s * 0.78; y < s; y += 6) { c.beginPath(); c.moveTo(0, y); c.lineTo(s * 0.45, y); c.stroke(); } });
    const mat = new THREE.MeshStandardMaterial({ map: tex, color: 0x6f93c4, roughness: 0.4, metalness: 0.05 });
    whale = new THREE.Group(); body = new THREE.Mesh(g, mat); whale.add(body);
    const fl = new THREE.Shape(); fl.moveTo(0, 0); fl.quadraticCurveTo(0.05, 0.12, 0.02, 0.2); fl.quadraticCurveTo(-0.02, 0.1, -0.07, 0.03); fl.closePath();
    for (const sd of [-1, 1]) { const f = new THREE.Mesh(new THREE.ShapeGeometry(fl), new THREE.MeshStandardMaterial({ color: 0x4a6f96, side: THREE.DoubleSide })); f.rotation.x = sd * 1.97; f.position.set(0.24, -0.03, sd * 0.05); whale.add(f); }
    const fk = new THREE.Shape(); fk.moveTo(0, 0); fk.quadraticCurveTo(0.02, 0.09, -0.06, 0.13); fk.quadraticCurveTo(-0.02, 0.06, -0.01, 0); fk.quadraticCurveTo(-0.02, -0.06, -0.06, -0.13); fk.quadraticCurveTo(0.02, -0.09, 0, 0);
    fluke = new THREE.Mesh(new THREE.ShapeGeometry(fk), new THREE.MeshStandardMaterial({ color: 0x44678c, side: THREE.DoubleSide })); fluke.rotation.x = Math.PI / 2; fluke.position.set(-0.5, 0, 0); whale.add(fluke);
    const eye = new THREE.Mesh(new THREE.SphereGeometry(0.006, 8, 6), new THREE.MeshBasicMaterial({ color: 0x101820 })); for (const sd of [-1, 1]) { const e = eye.clone(); e.position.set(0.37, -0.005, sd * 0.06); whale.add(e); }
    whale.traverse(o => { if (o.isMesh) o.castShadow = true; }); C.scene.add(whale);
    // the street becomes a canal
    C.scene.traverse(o => { if (o.isMesh && o.geometry.type === 'PlaneGeometry' && o.geometry.parameters.width === 1400 && o.geometry.parameters.height === 14) road = o; });
    water = new THREE.Mesh(new THREE.BoxGeometry(1400, 2.4, 14), new THREE.MeshStandardMaterial({ color: 0x2f9fd8, roughness: 0.15, metalness: 0.1, transparent: true, opacity: 0.45 }));
    water.position.set(0, -1.1, 0); C.scene.add(water);
    const floor = new THREE.Mesh(new THREE.PlaneGeometry(1400, 14), new THREE.MeshStandardMaterial({ color: 0x1b5f86 })); floor.rotation.x = -Math.PI / 2; floor.position.y = -2.2; C.scene.add(floor);
    // a bus and an elephant on the bank for comparison (real sizes)
    bus = new THREE.Group(); const bb = new THREE.Mesh(new THREE.BoxGeometry(12, 3, 2.5), new THREE.MeshStandardMaterial({ color: 0xffc400 })); bb.position.y = 1.8; bus.add(bb);
    const bw = new THREE.Mesh(new THREE.BoxGeometry(11.4, 0.9, 2.55), new THREE.MeshStandardMaterial({ color: 0x23323f })); bw.position.y = 2.4; bus.add(bw);
    for (const x of [-4, 4]) for (const z of [-1.2, 1.2]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.5, 0.3, 12), new THREE.MeshStandardMaterial({ color: 0x222222 })); w.rotation.x = Math.PI / 2; w.position.set(x, 0.5, z); bus.add(w); }
    C.scene.add(bus);
    elephant = new THREE.Group(); const em = new THREE.MeshStandardMaterial({ color: 0x8a8c94, flatShading: true });
    const eb = new THREE.Mesh(new THREE.SphereGeometry(1.6, 12, 8), em); eb.scale.set(1.35, 1, 0.9); eb.position.y = 2.6; elephant.add(eb);
    const eh = new THREE.Mesh(new THREE.SphereGeometry(0.9, 10, 8), em); eh.position.set(2.1, 3.0, 0); elephant.add(eh);
    const tr = new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.28, 2.2, 8), em); tr.position.set(2.75, 1.9, 0); tr.rotation.z = 0.15; elephant.add(tr);
    for (const sd of [-1, 1]) { const ear = new THREE.Mesh(new THREE.CircleGeometry(0.9, 10), em); ear.position.set(1.8, 3.1, sd * 0.75); ear.rotation.y = sd * 0.4; elephant.add(ear); }
    for (const [x, z] of [[-1.1, -0.6], [-1.1, 0.6], [1.0, -0.6], [1.0, 0.6]]) { const l = new THREE.Mesh(new THREE.CylinderGeometry(0.38, 0.4, 1.7, 8), em); l.position.set(x, 0.85, z); elephant.add(l); }
    C.scene.add(elephant);
    C.scene.traverse(o => { if (o.isMesh && o.geometry.type === 'PlaneGeometry' && o.geometry.parameters.width === 4 && o.geometry.parameters.height === 0.3) o.visible = false; });   // lane dashes under the canal
    for (const col of [0xe53935, 0x1e88e5]) { const c = C.cars[0].clone(); c.traverse(o => { if (o.isMesh) o.material = o.material.clone(); }); c.children[0].material.color.set(col); c.rotation.y = 0; C.scene.add(c); pair.push(c); }
  },
  update(C, st) {
    const L = LEN(st.d), t = st.t, x = whaleX(t);
    whale.scale.setScalar(L); whale.position.set(x, 0.1 * L + 0.05 * Math.sin(t * 1.1), 0.5 * Math.sin(t * 0.2));
    whale.rotation.z = 0.02 * Math.sin(t * 1.1); fluke.rotation.y = 0.35 * Math.sin(t * 2.2);
    road.visible = false;
    for (const tr of C.trees) { const p = tr.g.position; if (p.z > 7 && p.z < 40 && Math.abs(p.x - x) < 45) tr.g.visible = false; }
    for (const c of C.cars) if (Math.abs(c.position.z) < 7) c.visible = false;
    for (const c of C.caps) c.m.visible = false;
    const tt = t >= 11.5 && t < 15, ee = t >= 15 && t < 18.5, bb = t >= 18.5 && t < 22;
    bus.visible = bb; bus.position.set(x, 0.3, -9.5);
    elephant.visible = ee; elephant.position.set(x + 2, 0.3, -9.8);
    pair.forEach((c, i) => { c.visible = tt; c.position.set(x - 2.2 + i * 4.4, 0.3, -9.4); });
  },
});
