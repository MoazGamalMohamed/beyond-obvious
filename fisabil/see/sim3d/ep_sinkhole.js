// FS-V «لو حفرة في الشارع وسعت الضعف كل يوم؟» — a 50 cm hole in the road doubles its width every day.
// Facts: Guatemala City sinkhole, 2010: about 20 m wide and 30 m deep (BBC / National Geographic); the deepest known
// sinkhole, Xiaozhai Tiankeng in China, is about 662 m deep; sinkholes open when water dissolves or washes away the
// ground underneath. A football pitch is about 105 m long.
import { makeEpisode, AR, ARN, clamp } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';

let lampP = [], ground, gTex, wall, floor, B0 = [], cars0 = [], trees0 = [];
const D = d => 0.5 * Math.pow(2, d), DEPTH = d => Math.min(640, 1.4 * D(d) + 1);
const GX = 4000, GZ = 4000;
function groundGeo(C, r) {                              // the whole flat ground with a round hole of radius r at (0, 0)
  const { THREE } = C, s = new THREE.Shape();
  s.moveTo(-GX, -GZ); s.lineTo(GX, -GZ); s.lineTo(GX, GZ); s.lineTo(-GX, GZ); s.closePath();
  if (r > 0.05) { const h = new THREE.Path(); h.absarc(0, 0, r, 0, Math.PI * 2, true); s.holes.push(h); }
  const g = new THREE.ShapeGeometry(s, 48); g.rotateX(Math.PI / 2);          // shape y -> world z (flipped below)
  const p = g.attributes.position, uv = g.attributes.uv;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i); uv.setXY(i, (x + 700) / 1400, (z + 400) / 600); }
  g.computeVertexNormals(); return g;
}
export default makeEpisode({
  title: 'لو حفرة في الشارع وسعت الضعف كل يوم؟',
  hook: 'ده شكل المدينة بعد ١٠ أيام!',
  end: 10, hookShot: 'PIT', sound: 'rumble', reveal: 22.0,
  shots: Object.assign({}, SHOTS, {
    HOLE0: { p: [-3.2, 1.7, 3.6], p2: [-2.8, 1.6, 3.1], look: [0, 0, 0], fov: 50, wob: 0.05 },
    PIT: { p: [-260, 300, 560], p2: [-240, 290, 530], look: [0, -80, -20], fov: 55 },
    ROADH: { p: [-60, 22, 40], p2: [-52, 26, 34], look: [0, -4, 0], fov: 52 } }),
  stages: [
    [4.3, 8.0, 'HOLE0', 0, 0, 'النهارده: حفرة صغيرة في الشارع', 'عرضها نص متر بس'],
    [8.0, 11.5, 'ROADH', 0, 4, 'كل يوم عرضها بيتضاعف…', ''],
    [11.5, 15.0, 'ROADH', 4, 6.5, 'العربيات بتقع جواها!', 'حفرة جواتيمالا ٢٠١٠: حوالي ٢٠ متر عرض و٣٠ عمق'],
    [15.0, 18.5, 'AER_LOW', 6.5, 7.7, 'أول عمارة وقعت.', ''],
    [18.5, 22.0, 'AER_MID', 7.8, 8.5, 'الحفرة أعرض من ملعب كورة!', ''],
    [22.0, 26.0, 'AER_HI', 8.5, 9.5, 'أعمق من أطول برج في المدينة!', 'أعمق حفرة طبيعية معروفة: حوالي ٦٦٠ متر في الصين'],
    [26.0, 30.0, 'PIT', 9.5, 10, 'باقي أطراف المدينة بس.', ''],
    [30.0, 38.0, 'PIT', 10, 10, 'وكل ده بدأ بحفرة نص متر.', ''],
  ],
  num: d => D(d) < 1 ? AR(Math.round(D(d) * 100)) + ' سم' : ARN(Math.floor(D(d) + 1e-6)) + ' م',
  lbl: 'عرض الحفرة',
  stats: d => { const s = ['العمق: ' + (DEPTH(d) < 1.5 ? 'متر' : ARN(Math.floor(DEPTH(d))) + ' م')]; if (d >= 4) s.push('الشارع مقفول'); if (d >= 6.5) s.push('العمارات بتقع'); return s; },
  ask: 'كنت هتعمل إيه لو الحفرة دي قدام بيتك؟',
  state: d => ({ people: d < 4 ? 1 : 0 }),
  init(C) {
    const { THREE } = C;
    // hide every flat ground piece of the city and repaint them on one big texture
    const flat = []; C.scene.traverse(o => { if (o.isMesh && o.geometry && o.geometry.type === 'PlaneGeometry') flat.push(o); });
    for (const o of flat) o.visible = false;
    for (const o of C.world.children) if (o.isMesh && o.geometry.type === 'BoxGeometry' && o.geometry.parameters.width === 1400) o.visible = false;   // sidewalks
    gTex = canvasTex(C, 2048, (g, n) => {
      const X = x => (x + 700) / 1400 * n, Zp = z => (z + 400) / 600 * n;
      g.fillStyle = '#86c06c'; g.fillRect(0, 0, n, n);
      g.fillStyle = '#8b8f80'; g.fillRect(X(-320), Zp(-270), X(320) - X(-320), Zp(150) - Zp(-270));
      g.fillStyle = '#7cc576'; g.fillRect(0, Zp(12), n, Zp(72) - Zp(12));
      g.fillStyle = '#c9c2b2'; g.fillRect(0, Zp(-11), n, Zp(-7) - Zp(-11)); g.fillRect(0, Zp(7), n, Zp(11) - Zp(7));
      g.fillStyle = '#40444c'; g.fillRect(0, Zp(-7), n, Zp(7) - Zp(-7));
      g.fillStyle = '#f5f5f5'; for (let x = -700; x < 700; x += 8) g.fillRect(X(x), Zp(-0.15), X(x + 4) - X(x), Math.max(1, Zp(0.15) - Zp(-0.15)));
    });
    gTex.colorSpace = THREE.SRGBColorSpace; gTex.anisotropy = 8;
    ground = new THREE.Mesh(groundGeo(C, 0.25), new THREE.MeshStandardMaterial({ map: gTex, roughness: 0.95, side: THREE.DoubleSide }));
    ground.scale.z = -1; ground.receiveShadow = true; C.scene.add(ground);
    const soil = canvasTex(C, 256, (g, n) => { const R = C.rng(9), bands = ['#5b3d24', '#7a5233', '#a5713f', '#8c6a4c', '#6e5844', '#9a8a78'];
      let y = 0; while (y < n) { const h = 6 + R() * 26; g.fillStyle = bands[Math.floor(R() * bands.length)]; g.fillRect(0, y, n, h); y += h; }
      for (let i = 0; i < 500; i++) { g.fillStyle = R() < 0.5 ? 'rgba(0,0,0,0.2)' : 'rgba(255,255,255,0.1)'; g.fillRect(R() * n, R() * n, 2 + R() * 5, 1 + R() * 3); } });
    soil.wrapS = soil.wrapT = THREE.RepeatWrapping; soil.colorSpace = THREE.SRGBColorSpace;
    wall = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, 1, 96, 1, true), new THREE.MeshStandardMaterial({ map: soil, side: THREE.BackSide, roughness: 1 }));
    C.scene.add(wall);
    floor = new THREE.Mesh(new THREE.CircleGeometry(1, 64), new THREE.MeshStandardMaterial({ color: 0x241a12 })); floor.rotation.x = -Math.PI / 2; C.scene.add(floor);
    for (const c of C.caps) c.m.visible = false;
    const bm = new Set(C.buildings.map(b => b.m));
    for (const o of C.world.children) if (o.isMesh && !bm.has(o) && ['CylinderGeometry', 'SphereGeometry', 'BoxGeometry'].includes(o.geometry.type) && o.position.y > 2) lampP.push(o);
    for (const b of C.buildings) B0.push([b, b.m.position.y]);
    for (const c of C.cars) cars0.push([c, c.position.y]);
    const sc = C.sun.shadow.camera; sc.left = -450; sc.right = 450; sc.top = 450; sc.bottom = -450; sc.far = 1600; sc.updateProjectionMatrix();
  },
  update(C, st) {
    const d = st.d, r = D(d) / 2, dep = DEPTH(d);
    ground.geometry.dispose(); ground.geometry = groundGeo(C, r);
    wall.scale.set(r, dep, r); wall.position.set(0, -dep / 2, 0); wall.material.map.repeat.set(Math.max(1, r / 6), Math.max(1, dep / 12));
    floor.scale.set(r, r, 1); floor.position.y = -dep;
    // anything whose footprint centre is over the hole drops in (fast at first, then out of sight)
    const fall = (x, z, size) => { const k = Math.hypot(x, z) - r + size * 0.3; return k < 0 ? Math.min(1, -k / Math.max(2, r * 0.06)) : 0; };
    for (const [b, y0] of B0) { const f = fall(b.x, b.z, Math.min(b.w, b.d)); b.m.position.y = y0 - f * (dep + b.h); b.m.rotation.z = f * 0.25 * Math.sign(b.x || 1); b.m.visible = f < 0.999; }
    for (const [c, y0] of cars0) { const f = fall(c.position.x, c.position.z, 2); c.position.y = y0 - f * (dep + 5); c.rotation.x = f * 0.9; c.visible = f < 0.999; }
    for (const tr of C.trees) if (Math.hypot(tr.g.position.x, tr.g.position.z) < r + 1) tr.g.visible = false;
    for (const p of C.people) if (Math.hypot(p.g.position.x, p.g.position.z) < r + 1) p.g.visible = false;
    for (const o of lampP) o.visible = Math.hypot(o.position.x, o.position.z) > r + 1;
    C.scene.fog.near = 500; C.scene.fog.far = 3500;
  },
});
