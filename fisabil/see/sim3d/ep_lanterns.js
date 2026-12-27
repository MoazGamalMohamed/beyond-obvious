// FS-V «لو الفوانيس الطايرة ما نزلتش تاني؟» — every night each home in the city sends up one sky lantern, and none
// ever comes down: they pile up in the sky night after night (20,000 homes -> +20,000 lanterns a night).
// Facts: a sky lantern is a paper balloon lifted by the hot air of a small flame (hot-air balloon principle);
// Thailand's Yi Peng festival (Chiang Mai) fills the sky with them; aviation authorities (e.g. UK CAA) warn they are a
// hazard to aircraft; they can drift for kilometres; many countries ban them for fire risk (e.g. Germany, Brazil).
import { makeEpisode, bigWords, AR, clamp } from './story.js';
import { SHOTS } from './shots.js';
import { stars, litWindows, glowTex, sky } from './aprkit.js';

const PER = 20000, M = 300001;
const N = d => d < 1 ? 1 : Math.min(M, Math.round(1 + PER * d));
let pts, starP, win, hero, HP;
export default makeEpisode({
  title: 'لو الفوانيس الطايرة ما نزلتش تاني؟',
  hook: 'دي سما مدينتك… بعد ١٥ ليلة!',
  end: 15, hookShot: 'LN_HI', sound: 'wind', reveal: 26.0,
  shots: Object.assign({}, SHOTS, {
    BAL: { p: [-10, 25, 19], p2: [-9.5, 30, 18.5], look: [-6, 29, 12], fov: 55, wob: 0.1 },
    LN_HI: { p: [520, 260, 640], p2: [500, 250, 610], look: [0, 220, -80], fov: 58 },
    LN_UP: { p: [-6, 1.8, 30], p2: [4, 1.8, 28], look: [0, 300, -40], fov: 75 },
    LN_FAR: { p: [1400, 420, 1500], p2: [1350, 410, 1450], look: [0, 200, 0], fov: 55 },
  }),
  stages: [
    [4.3, 8.0, 'BAL', 0, 0, 'الليلة دي: فانوس واحد طاير.', 'ورق خفيف… والهوا السخن بيرفعه'],
    [8.0, 11.5, 'AER_MID', 0, 1, 'كل ليلة كل بيت بيطير فانوس… وما بيقعش.', ''],
    [11.5, 15.0, 'LN_UP', 1, 3, 'السما بقت زي مهرجان!', 'زي مهرجان يي بنج في تايلاند'],
    [15.0, 18.5, 'AER_HI', 3, 6, 'الشوارع منورة من فوق.', ''],
    [18.5, 22.0, 'LN_HI', 6, 9, 'الطيارات لازم تغير طريقها.', 'الفوانيس الطايرة خطر على الطيارات'],
    [22.0, 26.0, 'LN_UP', 9, 12, 'سقف من النور فوق المدينة!', ''],
    [26.0, 30.0, 'LN_FAR', 12, 14, 'والريح بتاخدها لمدن تانية.', 'الفانوس ممكن يطير كيلومترات'],
    [30.0, 38.0, 'LN_HI', 14, 15, 'وكل واحد فيه نار!', 'ممنوعة في دول كتير عشان الحرايق'],
  ],
  num: d => bigWords(N(d)),
  lbl: 'فوانيس في السما',
  day: d => 'الليلة ' + AR(Math.floor(d + 1e-6)),
  stats: d => d >= 1 ? ['كل ليلة: ٢٠ ألف فانوس زيادة'] : [],
  ask: 'تطير فانوس… ولا خطر؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: 0.5, walkSpeed: 0.4 }),
  init(C) {
    const { THREE } = C, R = C.rng(19);
    // lantern i: released on night floor(i / PER) from a random rooftop, rises and drifts east with the wind
    HP = new Float32Array(M * 6);           // x0, z0, roof y, release night, ceiling, drift speed
    for (let i = 0; i < M; i++) {
      const b = C.buildings[Math.floor(R() * C.buildings.length)];
      HP.set([b.x + (R() - 0.5) * b.w, b.z + (R() - 0.5) * b.d, b.h, i === 0 ? 0 : 1 + (i - 1) / PER, 140 + R() * 520, 20 + R() * 60], i * 6);
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(M * 3), 3));
    const col = new Float32Array(M * 3), c = new THREE.Color();
    for (let i = 0; i < M; i++) { c.setHSL(0.04 + R() * 0.06, 1, 0.48 + R() * 0.08); col.set([c.r, c.g, c.b], i * 3); }
    g.setAttribute('color', new THREE.BufferAttribute(col, 3));
    pts = new THREE.Points(g, new THREE.PointsMaterial({ map: glowTex(C, 'rgba(255,200,110,1)', 'rgba(255,110,20,0)', 64), size: 4, sizeAttenuation: true,
      vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
    pts.frustumCulled = false; C.scene.add(pts);
    // the first lantern, drawn as a real paper lantern with its flame
    hero = new THREE.Group();
    const paper = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.3, 1.0, 10, 1, true), new THREE.MeshBasicMaterial({ color: 0xffb04a, side: THREE.DoubleSide, transparent: true, opacity: 0.92 }));
    const top = new THREE.Mesh(new THREE.CircleGeometry(0.45, 10), new THREE.MeshBasicMaterial({ color: 0xffc46a })); top.rotation.x = -Math.PI / 2; top.position.y = 0.5;
    const fl = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex(C, 'rgba(255,240,200,1)', 'rgba(255,120,20,0)', 64), blending: THREE.AdditiveBlending, depthWrite: false }));
    fl.scale.setScalar(1.6); fl.position.y = -0.35;
    hero.add(paper); hero.add(top); hero.add(fl); C.scene.add(hero);
    starP = stars(C, 1800, 21); win = litWindows(C, 22);
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t, n = N(d), P = pts.geometry.attributes.position.array;
    C.sun.intensity = 0.04; C.hemi.intensity = 0.4 + 0.5 * clamp(d / 12); C.hemi.color.set(0x7a8cd0).lerp(new THREE.Color(0xffb36b), clamp(d / 12) * 0.6);
    sky(C, new THREE.Color(0x0a0f24).lerp(new THREE.Color(0x3a2232), clamp(d / 14) * 0.8), 300, 3200); win.set(0.7);
    for (let i = 0; i < M; i++) {
      if (i >= n) { P[i * 3 + 1] = -1e5; continue; }
      const o = i * 6, age = Math.max(0, d - HP[o + 3]), rise = 1 - Math.exp(-age * 300);
      const y = HP[o + 2] + 2 + (HP[o + 4] - HP[o + 2]) * rise, drift = HP[o + 5] * age * 8;
      P[i * 3] = HP[o] + drift + 1.5 * Math.sin(t * 0.7 + i); P[i * 3 + 1] = y + 1.2 * Math.sin(t * 0.9 + i * 0.37); P[i * 3 + 2] = HP[o + 1] + 0.3 * drift;
    }
    pts.geometry.attributes.position.needsUpdate = true;
    pts.material.size = 4 + 6 * clamp(C.camera.position.y / 400); pts.material.opacity = 0.95 - 0.45 * clamp(n / 300000);
    // hero lantern: rises from a balcony in front of the camera on night 0
    const hy = 27.5 + 5 * Math.min(1, Math.max(0, t - 4.3) / 7);
    hero.position.set(-6 + 0.4 * Math.sin(t * 0.8), d < 1 ? hy : -1e4, 12); hero.rotation.y = t * 0.3;
    if (d < 1) P[1] = -1e5;
    starP.material.opacity = clamp(1 - d / 10);
  },
});
