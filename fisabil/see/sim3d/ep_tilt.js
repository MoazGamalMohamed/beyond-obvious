// FS-V «لو مدينتك مالت درجة كل يوم؟» — the whole city tips by one degree a day (north side up, park side down).
// Facts: the Leaning Tower of Pisa leans about 4 degrees today (5.5 before the 1990s repair; Opera della Primaziale
// Pisana); the steepest street in the world, Ffordd Pen Llech in Wales, is 37.45 % = about 20.5 degrees (Guinness 2019);
// dry sand slides at about 34 degrees (angle of repose); rubber on dry asphalt grips up to about mu 0.7 = 35 degrees.
import { makeEpisode, AR, clamp } from './story.js';
import { SHOTS } from './shots.js';

let balls, slab, cars0 = [], bP = [];
const NB = 400, PIV = 130;                           // hinge line: along x at z = PIV (beyond the far-side houses)
const rad = d => d * Math.PI / 180;
function inWorld(s, d) {                                // a shot that stays glued to the tilted ground
  const a = rad(d), f = v => [v[0], v[1] * Math.cos(a) - (v[2] - PIV) * Math.sin(a), v[1] * Math.sin(a) + (v[2] - PIV) * Math.cos(a) + PIV];
  return Object.assign({}, s, { p: f(s.p), p2: s.p2 && f(s.p2), look: f(s.look), look2: s.look2 && f(s.look2) });
}
const GLUED = ['STREET', 'ROAD', 'PARK', 'BALLS'];
const BALLS = { p: [-30, 3, 30], p2: [-26, 3, 28], look: [-10, 0, 48], fov: 55 };
export default makeEpisode({
  title: 'لو مدينتك مالت درجة كل يوم؟',
  hook: 'ده شكل المدينة بعد ٤٥ يوم!',
  end: 45, hookShot: 'SIDE', sound: 'rumble', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { BALLS,
    SIDE: { p: [760, 60, 330], p2: [740, 62, 310], look: [0, 70, -80], fov: 46 },
    SIDE2: { p: [330, 50, 330], p2: [310, 48, 310], look: [0, 30, -20], fov: 52 } }),
  stages: [
    [4.3, 8.0, 'SIDE', 0, 0, 'النهارده: مدينة مستوية', ''],
    [8.0, 11.5, 'STREET', 0, 4, 'كل يوم بتميل درجة…', 'برج بيزا مايل حوالي ٤ درجات'],
    [11.5, 15.0, 'SIDE2', 4, 10, 'كل عمارة بقت برج بيزا!', ''],
    [15.0, 18.5, 'BALLS', 10, 20, 'أي كورة بتجري لوحدها لتحت.', 'أميل شارع في العالم حوالي ٢٠ درجة'],
    [18.5, 22.0, 'STREET', 21, 30, 'بقت أميل من أميل شارع في العالم!', ''],
    [22.0, 26.0, 'SIDE2', 30, 36, 'العربيات بتزحلق لتحت!', 'الكاوتش بيمسك في الأسفلت لحد حوالي ٣٥ درجة'],
    [26.0, 30.0, 'SIDE', 36, 45, 'العربيات اتكومت في الجنينة.', ''],
    [30.0, 38.0, 'SIDE', 45, 45, 'والعمارات واقفة على جنب.', ''],
  ],
  num: d => AR(Math.round(d)) + '°',
  lbl: 'ميل المدينة',
  stats: d => { const s = []; if (d >= 4) s.push('زي برج بيزا'); if (d >= 21) s.push('أميل من أميل شارع'); if (d >= 34) s.push('الرملة بتنزل لوحدها'); return s; },
  ask: 'كنت هتطلع الشارع إزاي؟',
  state: (d, t) => {
    const o = { people: d < 15 ? 1 : 0, walkSpeed: 0.6 };
    const s = [[8.0, 11.5, 'STREET'], [15.0, 18.5, 'BALLS'], [18.5, 22.0, 'STREET']].find(x => t >= x[0] && t < x[1]);
    if (s) o.shot = inWorld(s[2] === 'BALLS' ? BALLS : SHOTS[s[2]], d);
    return o;
  },
  init(C) {
    const { THREE } = C;
    for (const o of C.scene.children) if (o.geometry && o.geometry.parameters && o.geometry.parameters.width === 9000) o.visible = false;
    slab = new THREE.Mesh(new THREE.BoxGeometry(700, 40, 520), new THREE.MeshStandardMaterial({ color: 0x8a6a4a, roughness: 1 }));
    slab.position.set(0, -20.6, -40); slab.receiveShadow = true; C.world.add(slab);
    const top = new THREE.Mesh(new THREE.BoxGeometry(702, 1.2, 522), new THREE.MeshStandardMaterial({ color: 0x7cc576 }));
    top.position.set(0, -0.62, -40); C.world.add(top);
    // a far flat landscape below, so the tipping plate reads against something level
    const land = new THREE.Mesh(new THREE.PlaneGeometry(9000, 9000), new THREE.MeshStandardMaterial({ color: 0x9ccc7a }));
    land.rotation.x = -Math.PI / 2; land.position.y = -0.8; C.scene.add(land);
    for (const c of C.cars) cars0.push([c, c.position.z, c.position.x]);
    const R = C.rng(4), cols = [0xff5252, 0xffd740, 0x40c4ff, 0x69f0ae, 0xe040fb, 0xff9100];
    balls = new THREE.InstancedMesh(new THREE.SphereGeometry(0.35, 14, 10), new THREE.MeshStandardMaterial({ roughness: 0.4 }), NB);
    balls.castShadow = true; C.world.add(balls);
    for (let i = 0; i < NB; i++) { bP.push([-200 + R() * 400, -9 + R() * 18, R()]); balls.setColorAt(i, new THREE.Color(cols[i % cols.length])); }
    const sc = C.sun.shadow.camera; sc.left = -400; sc.right = 400; sc.top = 400; sc.bottom = -400; sc.far = 1600; sc.updateProjectionMatrix();
  },
  update(C, st) {
    const d = st.d, a = rad(d);
    C.world.rotation.x = a; C.world.position.set(0, PIV * Math.sin(a), PIV * (1 - Math.cos(a)));
    C.scene.fog.near = 600; C.scene.fog.far = 4000;
    // balls roll down toward the park edge (z grows) as soon as the ground slopes
    const m4 = new C.THREE.Matrix4(), roll = clamp(d / 6) * 90;
    for (let i = 0; i < NB; i++) { const [x, z, r] = bP[i]; m4.makeTranslation(x, 0.35, Math.min(80 - r * 6, z + roll * (0.6 + r))); balls.setMatrixAt(i, m4); }
    balls.instanceMatrix.needsUpdate = true;
    // cars hold until the slope beats tyre grip (~35 degrees), then slide down into the park
    const sl = clamp((d - 34.5) / 8);
    for (const [c, z0, x0] of cars0) { c.position.z = z0 + sl * (70 - z0 + (x0 % 7)); c.rotation.y = sl * 0.6 * Math.sin(x0); }
  },
});
