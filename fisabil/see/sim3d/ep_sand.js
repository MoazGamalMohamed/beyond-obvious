// FS-V «لو الصحرا زحفت على مدينتك؟» — a sand sea creeps in from the west and piles up 50 cm higher every day.
// Facts: Kolmanskop (Namibia), a diamond-rush town abandoned in 1956, now has sand dunes inside its houses;
// big desert dunes can move tens of metres a year (Sahara barchans).
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';

let sand, base, geo;
const Hs = d => 0.5 * Math.max(0, d - 1.75);                            // sand depth inside the city (m)
const FRONT = d => -330 + 40 * d;                     // where the dune front has reached (x, m)
export default makeEpisode({
  title: 'لو الصحرا زحفت على مدينتك؟',
  hook: 'ده شكل المدينة بعد ٦٠ يوم!',
  end: 60, hookShot: 'AER_MID', shots: Object.assign({}, SHOTS, {
    WEST: { p: [-40, 28, 75], p2: [-50, 26, 70], look: [-280, 4, -30], fov: 55 },
    SST: { p: [-25, 8, 13], p2: [-32, 8.5, 12], look: [-110, 1, -3], fov: 55 },
  }), sound: 'wind', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WEST', 0, 0, 'النهارده: مدينة عادية… والصحرا جنبها', 'كولمانسكوب في ناميبيا: الرمل ملا البيوت'],
    [8.0, 11.5, 'WEST', 0, 5, 'الرمل بيزحف ناحية الشارع…', 'الكثبان ممكن تمشي عشرات الأمتار في السنة'],
    [11.5, 15.0, 'SST', 5, 7.5, 'الرمل وصل الشارع!', ''],
    [15.0, 18.5, 'ROAD', 7.5, 14, 'العربيات بتغرق في الرمل.', 'العربية طولها ١.٥ م'],
    [18.5, 22.0, 'FACADE', 14, 24, 'الدور الأرضي اختفى.', 'الدور الواحد ٣ م'],
    [22.0, 26.0, 'AER_LOW', 24, 40, 'الشوارع بقت كثبان.', ''],
    [26.0, 30.0, 'AER_MID', 40, 60, 'المدينة بقت جزء من الصحرا!', ''],
    [30.0, 38.0, 'AER_MID', 60, 60, 'وبس أطول العمارات باينة.', ''],
  ],
  num: d => Hs(d) < 0.995 ? AR(Math.round(Hs(d) * 100)) + ' سم' : AR(Math.floor(Hs(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع الرمل في المدينة',
  stats: d => {
    const s = [];
    s.push(FRONT(d) < -250 ? 'الرمل لسه برا المدينة' : FRONT(d) < 250 ? 'الرمل جوه الشوارع' : 'المدينة كلها تحت الرمل');
    if (d >= 9) s.push('المية مقطوعة');
    if (d >= 24) s.push('الناس سابت البيوت');
    return s;
  },
  ask: 'كنت هتمشي من المدينة يوم كام؟',
  state: d => ({ people: d < 4 ? 1 : 0, walkSpeed: d > 5 ? 2 : 1, fall: d > 4 ? 0.5 : 0.1, fallSpeed: 0.6, flutter: 9, flutterHz: 0.4, flakeSize: 0.18 }),
  init(C) {
    const { THREE } = C;
    geo = new THREE.PlaneGeometry(2400, 1600, 240, 160); geo.rotateX(-Math.PI / 2);
    base = geo.attributes.position.array.slice();
    const tex = canvasTex(C, 256, (g, n) => {
      g.fillStyle = '#e2b56f'; g.fillRect(0, 0, n, n); const R = C.rng(2);
      for (let y = 0; y < n; y += 6) { g.strokeStyle = R() < 0.5 ? 'rgba(160,110,50,0.35)' : 'rgba(255,235,190,0.45)'; g.lineWidth = 2;
        g.beginPath(); for (let x = 0; x <= n; x += 8) g.lineTo(x, y + 2 * Math.sin(x * 0.07 + y)); g.stroke(); }
      for (let i = 0; i < 900; i++) { g.fillStyle = R() < 0.5 ? 'rgba(120,80,30,0.25)' : 'rgba(255,250,230,0.3)'; g.fillRect(R() * n, R() * n, 1.5, 1.5); }
    });
    tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(160, 110); tex.colorSpace = THREE.SRGBColorSpace;
    tex.anisotropy = C.renderer.capabilities.getMaxAnisotropy();
    sand = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: tex, roughness: 1, flatShading: false }));
    sand.receiveShadow = true; sand.position.x = -300; C.scene.add(sand);
    C.flakes.pts.material.color && C.flakes.pts.material.color.set(0xffffff);
  },
  update(C, st) {
    const p = geo.attributes.position.array, H = Hs(st.d), F = FRONT(st.d);
    for (let i = 0; i < p.length; i += 3) {
      const x = base[i] - 300, z = base[i + 2];
      const dune = 0.5 + 0.5 * Math.sin(z * 0.018 + x * 0.006) * Math.sin(x * 0.011 - z * 0.004);
      // deep desert stays tall (25 m dunes) to the west; inside the city the sand is H deep with gentle dunes
      const desert = 4 + 22 * dune * Math.min(1, Math.max(0, (-330 - x) / 300));
      const town = (H + 0.25 * H * dune) * Math.min(1, Math.max(0, (F - x) / 60));
      const wall = x < -330 ? desert : Math.max(0, town);
      p[i + 1] = Math.max(wall, x < F && x >= -330 ? town : 0) - (x >= -330 && x > F ? 0.6 : 0);
    }
    geo.attributes.position.needsUpdate = true; geo.computeVertexNormals();
    C.sun.intensity = 2.7; C.scene.fog.color.lerp(new C.THREE.Color(0xf0d7a8), 0.35 * Math.min(1, st.d / 20)); C.scene.background = C.scene.fog.color;
  },
});
