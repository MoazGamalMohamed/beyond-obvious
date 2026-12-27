// FS-V «لو مدينتك طلعت لفوق ١٠٠ متر كل يوم؟» — the whole city lifts off on its rock and rises 100 m a day.
// Facts: air cools ~6.5 °C per km of height (ICAO standard atmosphere); air pressure halves at ~5.5 km (standard
// atmosphere: p/p0 = (1 - 2.2558e-5 h)^5.256); low clouds sit ~1-2 km up; altitude sickness can start above ~2,500 m
// (NHS / CDC Yellow Book); La Rinconada, Peru, the highest town, ~5,100 m; Everest 8,849 m (2020 survey).
// Start: 25 °C on the ground. Stage checks: d40 4.0 km -> 25 - 26 = -1 °C (below zero, snow); d51.5 5.15 km > 5,100 m;
//   d55 5.5 km -> p = 0.50; d88.5 8.85 km > 8,849 m (-32.5 °C).
import { makeEpisode, AR, ARN, clamp } from './story.js';
import { SHOTS } from './shots.js';
import { glowTex, sky } from './aprkit.js';
import { canvasTex } from './mech.js';

const HM = d => 100 * d, TC = h => 25 - 6.5 * h / 1000, PR = h => Math.pow(1 - 2.2558e-5 * h, 5.256);
let rock, clouds, roofs = [], earth, grass;
const tTxt = c => c >= 0 ? 'الحرارة: ' + AR(Math.round(c)) + '°' : 'الحرارة: تحت الصفر بـ' + AR(Math.round(-c)) + '°';
function rel(p, look, fov = 55) { return { p, look, fov, rel: true }; }
const VIEWS = {                                          // camera relative to the city's height (y + H)
  AER: rel([120, 150, 190], [0, 30, -60]),
  SIDE: rel([760, 120, 900], [0, -60, -60], 52),
  BELOW: rel([520, -260, 640], [0, -40, -60], 58),
  STR: rel([-70, 1.7, 7.5], [30, 4, -2], 55),
  ROOF: rel([-60, 70, 60], [40, 20, -40], 55),
  FAR: rel([1500, 500, 1900], [0, -150, -60], 50),
};
const ORDER = [['AER', 4.3], ['SIDE', 8], ['SIDE', 11.5], ['STR', 15], ['ROOF', 18.5], ['BELOW', 22], ['SIDE', 26], ['FAR', 30]];
function view(d, t) {
  let v = VIEWS.FAR;
  if (t >= 3) for (const [n, t0] of ORDER) if (t >= t0) v = VIEWS[n];
  const h = HM(d), sw = Math.sin(t * 0.25) * 12;
  const p = [v.p[0] + sw, v.p[1] + h, v.p[2]];
  return { p, p2: p, look: [v.look[0], v.look[1] + h, v.look[2]], fov: v.fov, wob: 0.3 };
}
export default makeEpisode({
  title: 'لو مدينتك طلعت لفوق ١٠٠ متر كل يوم؟',
  hook: 'دي مدينتك… بعد ٩٠ يوم!',
  end: 90, hookShot: 'AER_MID', sound: 'wind', reveal: 26.0,
  shots: SHOTS,
  stages: [
    [4.3, 8.0, '', 0, 0, 'النهارده: مدينتك على الأرض.', ''],
    [8.0, 11.5, '', 0, 6, 'كل يوم بتطلع ١٠٠ متر لفوق.', ''],
    [11.5, 15.0, '', 10, 16, 'المدينة طايرة وسط السحاب.', 'السحاب الواطي على ١ لـ٢ كيلو'],
    [15.0, 18.5, '', 25, 32, 'فوق ٢٥٠٠ متر… ناس كتير بيدوخوا.', 'دوار المرتفعات'],
    [18.5, 22.0, '', 40, 46, 'تحت الصفر… والتلج غطى الأسطح.', 'كل كيلو لفوق الجو بيبرد حوالي ٦٫٥ درجة'],
    [22.0, 26.0, '', 51.5, 54, 'أعلى من أعلى مدينة في الدنيا!', 'لا رينكونادا في بيرو: حوالي ٥١٠٠ متر'],
    [26.0, 30.0, '', 55, 70, 'كل نفس فيه نص الهوا بس!', 'على ٥٫٥ كيلو ضغط الهوا بيبقى النص'],
    [30.0, 38.0, '', 88.5, 90, 'أعلى من قمة إفرست!', 'إفرست ٨٨٤٩ متر'],
  ],
  num: d => ARN(HM(d)) + ' متر',
  lbl: 'ارتفاع مدينتك',
  stats: d => { const h = HM(d); return [tTxt(TC(h)), 'الهوا: ' + AR(Math.round(PR(h) * 100)) + '٪ من العادي']; },
  ask: 'تفضل في مدينتك لحد أنهي يوم؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: (d, t) => ({ shot: view(d, t), k: 0, people: d > 30 ? 0.2 : 0.7 }),
  init(C) {
    const { THREE } = C, R = C.rng(73);
    // the rock under the city (inverted cone, flattened top under the whole street grid)
    const g = new THREE.ConeGeometry(420, 260, 28, 6); const P = g.attributes.position;
    for (let i = 0; i < P.count; i++) { const y = P.getY(i); if (y < 129) { P.setX(i, P.getX(i) * (0.92 + R() * 0.16)); P.setZ(i, P.getZ(i) * (0.92 + R() * 0.16)); P.setY(i, y + (R() - 0.5) * 14); } }
    g.computeVertexNormals();
    const tex = canvasTex(C, 256, (c, s) => { for (let y = 0; y < s; y += 8) { c.fillStyle = ['#7a5a3a', '#8d6b47', '#6b4b30', '#9a7a55', '#5e4630'][(y / 8) % 5]; c.fillRect(0, y, s, 8); } });
    rock = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ map: tex, flatShading: true, roughness: 1 }));
    rock.rotation.x = Math.PI; rock.scale.set(1.75, 1, 1.05); rock.position.set(0, -131, -60); C.world.add(rock);
    const top = new THREE.Mesh(new THREE.CylinderGeometry(420, 420, 2, 28), new THREE.MeshStandardMaterial({ color: 0x86c06c }));
    top.scale.set(1.75, 1, 1.05); top.position.set(0, -1.2, -60); C.world.add(top);
    // the ground far below: fields patchwork
    const ft = canvasTex(C, 512, (c, s) => { const r = C.rng(5); for (let i = 0; i < 16; i++) for (let j = 0; j < 16; j++) { c.fillStyle = ['#7fb35d', '#a8c66c', '#6c9e4f', '#c9b77a', '#8cc07a', '#5f8f45'][Math.floor(r() * 6)]; c.fillRect(i * 32, j * 32, 32, 32); }
      c.strokeStyle = '#4f7fbf'; c.lineWidth = 6; c.beginPath(); c.moveTo(0, 300); c.bezierCurveTo(150, 200, 300, 420, 512, 280); c.stroke(); });
    ft.wrapS = ft.wrapT = THREE.RepeatWrapping; ft.repeat.set(60, 60);
    earth = new THREE.Mesh(new THREE.PlaneGeometry(120000, 120000), new THREE.MeshStandardMaterial({ map: ft, roughness: 1 }));
    earth.rotation.x = -Math.PI / 2; earth.position.y = -0.6; C.scene.add(earth);
    grass = C.scene.children.find(o => o.isMesh && o.geometry.type === 'PlaneGeometry' && o.geometry.parameters.width === 9000);
    // white roofs and tree caps that fade in below 0 °C
    for (const b of C.buildings) { const m = new THREE.Mesh(new THREE.BoxGeometry(b.w * 0.98, 0.6, b.d * 0.98), new THREE.MeshStandardMaterial({ color: 0xf7fbff, roughness: 1 }));
      m.position.set(b.x, b.h + 0.3, b.z); C.world.add(m); roofs.push(m); }
    // cloud deck 1-2 km
    const cp = []; for (let i = 0; i < 500; i++) cp.push((R() - 0.5) * 14000, 1000 + R() * 900, -60 + (R() - 0.5) * 14000);
    const cg = new THREE.BufferGeometry(); cg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(cp), 3));
    clouds = new THREE.Points(cg, new THREE.PointsMaterial({ map: glowTex(C, 'rgba(255,255,255,0.95)', 'rgba(255,255,255,0)', 64), size: 700, sizeAttenuation: true, transparent: true, depthWrite: false, fog: false }));
    C.scene.add(clouds);
  },
  update(C, st) {
    const { THREE } = C, h = HM(st.d), cold = clamp(-TC(h) / 3);
    C.world.position.y = h; earth.visible = h > 2; if (grass) grass.visible = h <= 2;
    C.sun.position.set(-120, 200 + h, 90); C.sun.target.position.set(0, h, 0); C.sun.target.updateMatrixWorld();
    for (const r of roofs) { r.visible = cold > 0.02; r.scale.y = Math.max(0.01, cold); }
    for (const tr of C.trees) for (const o of tr.g.children) if (o.geometry && o.geometry.type === 'IcosahedronGeometry' && o.material.color.getHex() === 0xf7fbff) { o.visible = cold > 0.02; o.scale.y = Math.max(0.001, cold); }
    const hi = clamp(h / 9000), skyc = new THREE.Color(0x9fd3ff).lerp(new THREE.Color(0x3f7ee0), hi);
    const camH = C.camera.position.y, far = Math.max(1600, camH * 6 + 2500);
    C.camera.far = far * 2; C.camera.near = 0.5; C.camera.updateProjectionMatrix();
    sky(C, skyc, 600 + camH * 0.6, far);
    C.scene.fog.color.copy(new THREE.Color(0xd5ebff).lerp(new THREE.Color(0x9cc4f0), hi));
    clouds.visible = h > 300;
    C.hemi.intensity = 1.1 + 0.2 * hi;
  },
});
