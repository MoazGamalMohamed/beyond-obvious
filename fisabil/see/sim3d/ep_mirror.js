// FS-V «لو كل يوم عمارة كمان بقت مراية؟» — every day one more building turns into a mirror-glass tower.
// Facts: in 2013 the concave glass face of 20 Fenchurch Street ("Walkie-Talkie", London) focused sunlight onto the
// street and melted parts of a parked Jaguar (BBC News, 3 Sep 2013); reflective glass glare can dazzle drivers;
// glass buildings are a major cause of bird deaths: up to ~1 billion birds a year in the USA alone hit buildings
// (Loss et al., The Condor 116, 8 (2014)).
import { makeEpisode, AR, clamp } from './story.js';
import { SHOTS } from './shots.js';
import { glowTex } from './aprkit.js';

let order = [], mirrorM, cubeRT, spots, glints = [];
const NB = d => Math.min(60, Math.floor(d + 1e-6) + 1);
export default makeEpisode({
  title: 'لو كل يوم عمارة كمان بقت مراية؟',
  hook: 'دي مدينتك… بعد ٥٩ يوم!',
  end: 59, hookShot: 'AER_MID', sound: 'city', reveal: 26.0,
  shots: Object.assign({}, SHOTS, {
    MIR: { p: [-40, 6, 22], p2: [-34, 7, 20], look: [-6, 22, -20], fov: 60 },
    HOT: { p: [-24, 13, 8], p2: [-20, 12, 7.5], look: [-2, 0, 1], fov: 55 },
  }),
  stages: [
    [4.3, 8.0, 'MIR', 0, 0, 'النهارده: عمارة واحدة بقت مراية.', 'الإزاز العاكس بيرجع ضوء الشمس'],
    [8.0, 11.5, 'FACADE', 0, 5, 'كل يوم عمارة كمان.', ''],
    [11.5, 15.0, 'HOT', 5, 10, 'بقع نور سخنة على الأسفلت.', ''],
    [15.0, 18.5, 'HOT', 10, 18, 'زي لندن ٢٠١٣: عمارة إزاز سيحت أجزاء من عربية!', 'واجهتها المقعرة جمعت الشمس في نقطة'],
    [18.5, 22.0, 'STREET', 18, 28, 'السواقين مش شايفين من اللمعة.', ''],
    [22.0, 26.0, 'AER_LOW', 28, 40, 'نص المدينة بقى مرايات.', ''],
    [26.0, 30.0, 'FACADE', 40, 52, 'الطيور مش شايفة الإزاز!', 'في أمريكا لوحدها حوالي مليار طير بيخبط في المباني كل سنة'],
    [30.0, 38.0, 'AER_MID', 52, 59, 'مدينة كلها بتلمع!', ''],
  ],
  num: d => AR(NB(d)),
  lbl: 'عماير بقت مراية',
  ask: 'تسكن في عمارة مراية؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: (d, t) => {
    const o = { people: 0.7 };
    if (t >= 4.3 && t < 8 && order[0]) { const b = order[0]; const p = [b.x - 30, 5, b.z + b.d / 2 + 34]; o.shot = { p, p2: [p[0] + 5, p[1] + 1, p[2] - 3], look: [b.x, b.h * 0.55, b.z], fov: 58 }; }
    return o;
  },
  init(C) {
    const { THREE } = C;
    // mirror order: the buildings nearest the street and the camera first
    order = C.buildings.map((b, i) => [i, Math.hypot(b.x + 6, (b.z + 20) * 1.6) - b.h * 0.6]).sort((a, b) => a[1] - b[1]).slice(0, 60).map(x => C.buildings[x[0]]);
    // a real reflection of the city: one cube map rendered from the middle of the street
    cubeRT = new THREE.WebGLCubeRenderTarget(512); const cc = new THREE.CubeCamera(1, 4000, cubeRT); cc.position.set(0, 30, -20); C.scene.add(cc);
    cc.update(C.renderer, C.scene);
    mirrorM = new THREE.MeshStandardMaterial({ color: 0xbfe3ff, metalness: 1, roughness: 0.06, envMap: cubeRT.texture, envMapIntensity: 1.15 });
    // hot spots of reflected sun on the road and park
    const R = C.rng(8), pts = [];
    for (let i = 0; i < 60; i++) pts.push(i < 10 ? [-30 + i * 5.5 + R() * 2, 0.06, (R() - 0.5) * 10] : [(R() - 0.5) * 360, 0.06, (R() < 0.6 ? (R() - 0.5) * 12 : 14 + R() * 50)]);
    spots = pts.map(p => { const m = new THREE.Mesh(new THREE.CircleGeometry(1, 24), new THREE.MeshBasicMaterial({ map: glowTex(C, 'rgba(255,250,220,1)', 'rgba(255,220,120,0)', 64), transparent: true, depthWrite: false }));
      m.rotation.x = -Math.PI / 2; m.position.set(...p); m.scale.set(4 + R() * 4, 2.5 + R() * 2, 1); m.renderOrder = 2; C.scene.add(m); return m; });
    // sun glints on the mirror faces
    for (let i = 0; i < 60; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex(C, 'rgba(255,255,240,1)', 'rgba(255,240,200,0)', 64), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
      const b = order[i]; s.position.set(b.x - b.w * 0.2, b.h * 0.7, b.z + b.d / 2 + 0.5); s.scale.setScalar(Math.min(14, b.h * 0.25)); s.visible = false; C.scene.add(s); glints.push(s); }
  },
  update(C, st) {
    const n = NB(st.d);
    order.forEach((b, i) => {
      if (!b.m0) b.m0 = b.m.material;
      b.m.material = i < n ? mirrorM : b.m0;
      glints[i].visible = i < n; glints[i].material.opacity = 0.55 + 0.45 * Math.sin(st.t * 2 + i);
    });
    spots.forEach((s, i) => { s.visible = i < n - 1 || (i === 0 && n >= 4); s.material.opacity = 0.75 + 0.25 * Math.sin(st.t * 3 + i); });
  },
});
