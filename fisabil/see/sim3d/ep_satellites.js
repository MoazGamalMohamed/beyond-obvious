// FS-V «لو الأقمار الصناعية اتضاعفت كل ليلة؟» — the satellites working above us double every night.
// Facts: ~16,000 working satellites in 2026, about two thirds of them Starlink, which passed 11,000 in Aug 2026
// (SpaceDaily Aug 2026; Washington Times 17 Mar 2026); fresh Starlink launches show up as a "train" of dots;
// satellite trails spoil telescope images (e.g. Vera Rubin Observatory studies); the 2009 Iridium-33 / Kosmos-2251
// collision made over 2,000 trackable pieces of debris (NASA ODQN), and a chain of such crashes is the Kessler syndrome.
// We draw 1 in 20 of the satellites above the horizon (dots on a 2 km dome) so the sky stays readable.
import { makeEpisode, bigWords, clamp } from './story.js';
import { SHOTS } from './shots.js';
import { stars, litWindows, glowTex, sky } from './aprkit.js';

const N = d => Math.round(16000 * Math.pow(2, d)), TR = 480, M = 820000 + TR, RD = 2000;
let pts, heads, starP, win, orb, deb, flash;
export default makeEpisode({
  title: 'لو الأقمار الصناعية اتضاعفت كل ليلة؟',
  hook: 'دي سما مدينتك… بعد ١٠ ليالي!',
  end: 10, hookShot: 'SKYUP', sound: 'wind', reveal: 26.0,
  shots: Object.assign({}, SHOTS, {
    SKYUP: { p: [-20, 3, 40], p2: [-16, 3.2, 38], look: [10, 140, -60], fov: 70 },
    SKY2: { p: [120, 8, 120], p2: [112, 9, 112], look: [-40, 200, -200], fov: 72 },
    ROOF: { p: [-60, 60, 70], p2: [-54, 62, 64], look: [20, 160, -120], fov: 66 },
  }),
  stages: [
    [4.3, 8.0, 'SKYUP', 0, 0, 'الليلة دي: حوالي ١٦ ألف قمر شغال فوقنا.', 'تلتينهم تبع ستارلينك'],
    [8.0, 11.5, 'ROOF', 0, 3, 'كل ليلة العدد بيتضاعف.', ''],
    [11.5, 15.0, 'SKYUP', 3, 5, 'قطارات نور بتعدي في السما.', 'كده بتبان الأقمار أول ما تطلع'],
    [15.0, 18.5, 'ROOF', 5, 7, 'التلسكوبات مش عارفة تصور النجوم.', 'كل قمر بيسيب خط في الصورة'],
    [18.5, 22.0, 'SKY2', 7, 9, 'السما بقت شبكة نقط ماشية.', ''],
    [22.0, 26.0, 'SKYUP', 9, 9.5, 'خبطة واحدة… وحطام في كل حتة!', 'خبطة ٢٠٠٩ عملت أكتر من ألفين قطعة'],
    [26.0, 30.0, 'ROOF', 9.5, 9.8, 'وكل قطعة ممكن تخبط في قمر تاني.', 'اسمها متلازمة كيسلر'],
    [30.0, 38.0, 'SKYUP', 9.8, 10, 'سما مليانة… ومفيش نجوم!', ''],
  ],
  num: d => bigWords(N(d)),
  lbl: 'قمر صناعي حوالين الأرض',
  day: d => 'الليلة ' + bigWords(Math.floor(d + 1e-6)),
  ask: 'شفت قطر ستارلينك قبل كده؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: 0.4, walkSpeed: 0.5 }),
  init(C) {
    const { THREE } = C, R = C.rng(41);
    orb = new Float32Array(M * 8);                 // u (3), v (3), phase, speed
    for (let i = 0; i < M; i++) {
      let nx, ny, nz; const tr = i < TR ? Math.floor(i / 60) : -1;
      const rr = tr >= 0 ? C.rng(500 + tr) : R;
      do { nx = rr() * 2 - 1; ny = rr() * 2 - 1; nz = rr() * 2 - 1; } while (nx * nx + ny * ny + nz * nz > 1 || nx * nx + ny * ny + nz * nz < 0.05);
      let u, v;
      if (tr >= 0) { u = new THREE.Vector3(0.12 + (rr() - 0.5) * 0.7, 0.83, -0.53 + (rr() - 0.5) * 0.5).normalize(); const n = u.clone().cross(new THREE.Vector3(nx, ny, nz)).normalize(); v = n.clone().cross(u); }
      else { const n = new THREE.Vector3(nx, ny, nz).normalize(); u = new THREE.Vector3(0, 1, 0).cross(n).normalize(); v = n.clone().cross(u); }
      const ph = tr >= 0 ? -0.35 + (i % 60) * 0.009 : R() * 6.28;
      orb.set([u.x, u.y, u.z, v.x, v.y, v.z, ph, tr >= 0 ? 0.035 : (0.03 + R() * 0.05) * (R() < 0.5 ? -1 : 1)], i * 8);
    }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(M * 6), 3));
    const cl = new Float32Array(M * 6); for (let i = 0; i < M; i++) cl.set(i < TR ? [1, 0.93, 0.75, 0, 0, 0] : [0.85, 0.95, 1, 0, 0, 0], i * 6);
    g.setAttribute('color', new THREE.BufferAttribute(cl, 3));
    pts = new THREE.LineSegments(g, new THREE.LineBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
    pts.frustumCulled = false; C.scene.add(pts);
    heads = new THREE.Points(g, new THREE.PointsMaterial({ map: glowTex(C, 'rgba(255,255,255,1)', 'rgba(200,220,255,0)', 32), vertexColors: true, size: 4, sizeAttenuation: false, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
    heads.frustumCulled = false; C.scene.add(heads);
    const dg = new THREE.BufferGeometry(); dg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(2400 * 3), 3));
    deb = new THREE.Points(dg, new THREE.PointsMaterial({ color: 0xffb070, size: 2.4, sizeAttenuation: false, transparent: true, fog: false, depthWrite: false })); deb.frustumCulled = false; C.scene.add(deb);
    flash = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex(C, 'rgba(255,240,200,1)', 'rgba(255,140,40,0)', 64), blending: THREE.AdditiveBlending, depthWrite: false, fog: false }));
    C.scene.add(flash);
    starP = stars(C, 2200, 43); win = litWindows(C, 44);
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t, n = Math.min(M - TR, Math.round(N(d) / 20)), P = pts.geometry.attributes.position.array;
    C.sun.intensity = 0.04; C.hemi.intensity = 0.45; C.hemi.color.set(0x7a8cd0);
    sky(C, new THREE.Color(0x070b1e).lerp(new THREE.Color(0x1a2240), clamp((d - 6) / 4)), 300, 3000); win.set(0.7);
    const trains = t >= 11.5 && t < 15;
    for (let i = 0, I = Math.min(M, n + TR); i < I; i++) {
      if ((i >= TR && i - TR >= n) || (i < TR && !trains)) { P[i * 6 + 1] = P[i * 6 + 4] = -1e5; continue; }
      const o = i * 8;
      for (let e = 0; e < 2; e++) { const a = orb[o + 6] + orb[o + 7] * (t - e * 0.35), c = Math.cos(a), s = Math.sin(a);
        const y = (orb[o + 1] * c + orb[o + 4] * s) * RD, q = i * 6 + e * 3;
        P[q] = (orb[o] * c + orb[o + 3] * s) * RD; P[q + 1] = y > 0 ? y + 80 : -1e5; P[q + 2] = (orb[o + 2] * c + orb[o + 5] * s) * RD - 60; }
    }
    pts.geometry.attributes.position.needsUpdate = true;
    pts.geometry.setDrawRange(0, (n + TR) * 2); heads.material.size = 4 - 2.5 * clamp((d - 3) / 5); heads.material.opacity = 1 - 0.5 * clamp((d - 5) / 5); pts.material.opacity = 1 - 0.6 * clamp((d - 5) / 5);
    starP.material.opacity = 0.55 * clamp(1 - (d - 4) / 4); starP.material.size = 1.4;
    // the crash at t = 23 s: a flash, then debris spreading along the orbit
    const T0 = 23, u = t - T0, CP = new THREE.Vector3(260, 1250, -900), DP = deb.geometry.attributes.position.array, R = C.rng(7);
    flash.visible = u > 0 && u < 1.2 && t < 30; flash.position.copy(CP); flash.scale.setScalar(260 * Math.sin(Math.min(1, u / 1.2) * Math.PI));
    for (let k = 0; k < 2400; k++) { const vx = (R() - 0.5) * 2, vy = (R() - 0.5) * 2, vz = (R() - 0.5) * 2, sp = 30 + R() * 120;
      if (u < 0) { DP[k * 3 + 1] = -1e5; continue; } DP[k * 3] = CP.x + (vx * sp + 60) * u; DP[k * 3 + 1] = CP.y + vy * sp * u; DP[k * 3 + 2] = CP.z + vz * sp * u; }
    deb.geometry.attributes.position.needsUpdate = true;
  },
});
