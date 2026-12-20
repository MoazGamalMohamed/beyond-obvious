// FS-V «لو المدينة نزلت في الأرض متر كل يوم؟» — the whole city sinks 1 m a day into a pit.
// Facts: parts of Mexico City sink up to ~50 cm a year (Chaussard et al., 2021); Great Pyramid of Giza
// stands about 139 m today. One floor ~ 3 m. Tallest tower here 168 m -> gone by day ~168.
import { makeEpisode, AR, ARN } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';

let mats = null;
const PX = 330, PZ0 = -280, PZ1 = 160, DEEP = 420;    // pit footprint (x ±PX, z PZ0..PZ1)
const down = (name, d) => {                            // a shot that rides down with the city
  const s = SHOTS[name], f = v => [v[0], v[1] - d, v[2]];
  return Object.assign({}, s, { p: f(s.p), p2: s.p2 && f(s.p2), look: f(s.look), look2: s.look2 && f(s.look2) });
};
function rimShot(d, t) {
  const sw = 6 * Math.sin(t * 0.25);
  return { p: [-30 + sw, 28 + 0.22 * d, 175 + 0.45 * d], look: [0, -0.7 * d, -70], fov: 62 };
}
export default makeEpisode({
  title: 'لو المدينة نزلت في الأرض متر كل يوم؟',
  hook: 'ده شكل المدينة بعد ١٦٠ يوم!',
  end: 160, hookShot: 'PITHI', sound: 'wind', reveal: 26.0,
  shots: Object.assign({}, SHOTS, {
    PITHI: { p: [-90, 250, 330], p2: [-70, 240, 310], look: [10, -150, -90], fov: 55 },
    RIM: { p: [-50, 7, 178], look: [0, -22, -30], fov: 62 },
    PITMID: { p: [-110, 170, 300], p2: [-90, 160, 280], look: [10, -90, -80], fov: 55 },
  }),
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: مدينة عادية', 'الدور الواحد = ٣ م'],
    [8.0, 11.5, 'STREET', 0, 3, 'الأرض بتنزل متر كل يوم…', 'مكسيكو سيتي بتنزل لحد ٥٠ سم في السنة'],
    [11.5, 15.0, 'ROAD', 3, 12, 'الشارع بقى في قاع حفرة.', ''],
    [15.0, 18.5, 'RIM', 12, 30, 'البيوت الصغيرة اختفت تحت الأرض.', ''],
    [18.5, 22.0, 'PITMID', 30, 80, 'العمارات العالية بتغرق في الطين.', ''],
    [22.0, 26.0, 'PITMID', 80, 139, 'الحفرة بقت أعمق من الهرم الأكبر!', 'الهرم الأكبر حوالي ١٣٩ م'],
    [26.0, 30.0, 'PITHI', 139, 155, 'باقي بس أطول ٣ أبراج…', ''],
    [30.0, 38.0, 'PITHI', 155, 160, 'وبكرة يختفوا هما كمان!', ''],
  ],
  num: d => ARN(Math.floor(d + 1e-6)) + ' م',
  lbl: 'المدينة نزلت تحت الأرض',
  stats: d => {
    const s = [];
    if (d >= 3) s.push('يعني ' + ARN(Math.floor(d / 3 + 1e-6)) + ' دور تحت الأرض');
    if (d >= 6) s.push('الشمس بتوصل للشارع ساعة بس');
    if (d >= 40) s.push('السلم للخروج أطول من عمارة');
    return s;
  },
  ask: 'كنت هتطلع إزاي من الحفرة؟',
  state: (d, t) => {
    const o = { people: d < 20 ? 1 : 0.3 };
    if (t >= 8.0 && t < 15.0) { o.shot = down(t < 11.5 ? 'STREET' : 'ROAD', d); }
    if (t >= 15.0 || t < 3.0) { o.shot = rimShot(d, t); o.k = 0; }   // standing on the edge, looking down
    return o;
  },
  init(C) {
    const { THREE } = C;
    // hide the endless grass plane and rebuild it as a ring with a hole where the city is
    for (const o of C.scene.children) if (o.geometry && o.geometry.parameters && o.geometry.parameters.width === 9000) o.visible = false;
    const gm = new THREE.MeshStandardMaterial({ color: 0x86c06c });
    const strip = (w, h, x, z) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), gm); m.rotation.x = -Math.PI / 2; m.position.set(x, -0.06, z); C.scene.add(m); };
    strip(9000, 4500 + PZ0, 0, (PZ0 - 4500) / 2);
    strip(9000, 4500 - PZ1, 0, (PZ1 + 4500) / 2);
    strip(4500 - PX, PZ1 - PZ0, -(PX + 4500) / 2, (PZ0 + PZ1) / 2);
    strip(4500 - PX, PZ1 - PZ0, (PX + 4500) / 2, (PZ0 + PZ1) / 2);
    // soil walls of the pit: layered earth (topsoil, clay, sand, rock)
    const soil = canvasTex(C, 256, (g, n) => {
      const bands = ['#5b3d24', '#7a5233', '#a5713f', '#c79a5b', '#8c6a4c', '#b08455', '#6e5844', '#9a8a78'];
      let y = 0, R = C.rng(9);
      while (y < n) { const h = 6 + R() * 26; g.fillStyle = bands[Math.floor(R() * bands.length)]; g.fillRect(0, y, n, h); y += h; }
      for (let i = 0; i < 500; i++) { g.fillStyle = R() < 0.5 ? 'rgba(0,0,0,0.18)' : 'rgba(255,255,255,0.12)'; g.fillRect(R() * n, R() * n, 2 + R() * 5, 1 + R() * 3); }
    });
    const wall = (w, x, z, ry) => {
      const t = soil.clone(); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.needsUpdate = true; t.repeat.set(w / 60, DEEP / 60);
      const m = new THREE.Mesh(new THREE.PlaneGeometry(w, DEEP), new THREE.MeshStandardMaterial({ map: t, roughness: 1 }));
      m.position.set(x, -DEEP / 2 - 0.05, z); m.rotation.y = ry; m.castShadow = m.receiveShadow = true; C.scene.add(m);
    };
    wall(2 * PX, 0, PZ0, 0); wall(2 * PX, 0, PZ1, Math.PI);
    wall(PZ1 - PZ0, -PX, (PZ0 + PZ1) / 2, Math.PI / 2); wall(PZ1 - PZ0, PX, (PZ0 + PZ1) / 2, -Math.PI / 2);
    // a cut rim (dark lip) + untouched houses and trees on the surface around the pit, for scale
    const lip = new THREE.MeshStandardMaterial({ color: 0x4a3423, roughness: 1 });
    for (const [w, d, x, z] of [[2 * PX + 12, 6, 0, PZ0 - 3], [2 * PX + 12, 6, 0, PZ1 + 3], [6, PZ1 - PZ0, -PX - 3, (PZ0 + PZ1) / 2], [6, PZ1 - PZ0, PX + 3, (PZ0 + PZ1) / 2]]) {
      const m = new THREE.Mesh(new THREE.BoxGeometry(w, 1.2, d), lip); m.position.set(x, 0.3, z); m.receiveShadow = true; C.scene.add(m);
    }
    const R = C.rng(77), cols = [0xf4e1c1, 0xffcc80, 0xef9a9a, 0x90caf9, 0xfff59d, 0xc5e1a5];
    const roofM = new THREE.MeshStandardMaterial({ color: 0xb5523b, flatShading: true });
    const house = (x, z) => {
      const w = 8 + R() * 6, d = 8 + R() * 5, h = 6 + R() * 5;
      const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), new THREE.MeshStandardMaterial({ color: cols[Math.floor(R() * cols.length)], flatShading: true }));
      b.position.set(x, h / 2, z); b.castShadow = b.receiveShadow = true; C.scene.add(b);
      const r = new THREE.Mesh(new THREE.ConeGeometry(Math.max(w, d) * 0.75, 4, 4), roofM); r.position.set(x, h + 2, z); r.rotation.y = Math.PI / 4; r.castShadow = true; C.scene.add(r);
    };
    const tree = (x, z) => {
      const t = new THREE.Mesh(new THREE.CylinderGeometry(0.4, 0.6, 4, 6), new THREE.MeshStandardMaterial({ color: 0x6d4c41 })); t.position.set(x, 2, z); C.scene.add(t);
      const c = new THREE.Mesh(new THREE.IcosahedronGeometry(3 + R() * 1.5, 0), new THREE.MeshStandardMaterial({ color: [0x43a047, 0x66bb6a, 0xff9800][Math.floor(R() * 3)], flatShading: true }));
      c.position.set(x, 6, z); c.castShadow = true; C.scene.add(c);
    };
    for (let x = -PX - 60; x < PX + 60; x += 26 + R() * 10) { house(x, PZ1 + 30 + R() * 10); tree(x + 12, PZ1 + 14 + R() * 4); house(x, PZ0 - 30 - R() * 10); }
    for (let z = PZ0; z < PZ1; z += 28 + R() * 10) { house(-PX - 30 - R() * 10, z); house(PX + 30 + R() * 10, z); tree(-PX - 14, z + 10); tree(PX + 14, z + 10); }
    // longer sun shadows so the walls shade the city below
    const sc = C.sun.shadow.camera; sc.left = -450; sc.right = 450; sc.top = 450; sc.bottom = -450; sc.far = 1600; sc.updateProjectionMatrix();
    C.sun.shadow.mapSize.set(4096, 4096);
    // a dark floor far below so the pit never shows sky
    const fl = new THREE.Mesh(new THREE.PlaneGeometry(2 * PX, PZ1 - PZ0), new THREE.MeshStandardMaterial({ color: 0x3e2b1c }));
    fl.rotation.x = -Math.PI / 2; fl.position.set(0, -DEEP, (PZ0 + PZ1) / 2); C.scene.add(fl);
  },
  update(C, st) {
    C.world.position.y = -st.d;
    if (!mats) {                                       // every material of the sinking city, with its own colour
      mats = new Map();
      C.world.traverse(o => { const ms = o.material ? [].concat(o.material) : []; for (const m of ms) if (m.color && !mats.has(m)) mats.set(m, m.color.clone()); });
    }
    const f = 1 - 0.5 * C.clamp(st.d / 140);           // deeper = darker (less sky reaches the bottom of the pit)
    for (const [m, c] of mats) m.color.copy(c).multiplyScalar(f);
    C.scene.fog.near = 700; C.scene.fog.far = 4500;     // keep the pit walls crisp
  },
});
