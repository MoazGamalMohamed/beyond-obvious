// FS-V «لو الأرض بقى ليها حلقة زي زحل؟» — an asteroid passes too close, breaks up, and its pieces spread into a ring.
// Facts: inside the Roche limit a planet's tides tear a passing rubble-pile asteroid apart (Roche limit, standard
// celestial mechanics); Tomkins, Martin & Cawood, Earth and Planetary Science Letters 646, 118991 (2024): 21 impact
// craters from ~466 million years ago all lie within ~30 degrees of the equator of the time, consistent with debris
// falling from a ring that Earth may have had (Monash University release, Sept 2024). A ring lies over the equator,
// so from latitude ~30 deg N it would stand as an arch across the southern sky.
// The 12-day spreading time is illustrative (real debris would take much longer).
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';

const RE = 3000, RIN = 1.55 * RE, ROUT = 2.25 * RE, LAT = 40 * Math.PI / 180;
const ARC = d => d < 1 ? 0.04 * Math.max(0, d) : Math.min(1, 0.04 + 0.96 * Math.pow((d - 1) / 11, 1.3));   // fraction of the full circle
let hidden = [], globe, sky, ring, ringTex, frag, fragS = [], rock, meteors, mS = [], lastL = -1, U, V, E;
const pt = (th, r, out) => out.set(E.x + r * (Math.cos(th) * U.x + Math.sin(th) * V.x), E.y + r * (Math.cos(th) * U.y + Math.sin(th) * V.y), E.z + r * (Math.cos(th) * U.z + Math.sin(th) * V.z));
const SHOT_SPACE = { p: [-3000, 6500, 19000], look: [0, -3000, 0], fov: 42 };
const SHOT_PARK = { p: [40, 36, -24], look: [-400, 1300, 4000], fov: 72 };
export default makeEpisode({
  title: 'لو الأرض بقى ليها حلقة زي زحل؟',
  hook: 'ده شكل الأرض بعد ٢٠ يوم!',
  end: 20, hookShot: 'SPACE', sound: 'wind', reveal: 22.0,
  shots: Object.assign({}, SHOTS, {
    RG_UP: { p: [-10, 34, 14], p2: [-8, 34, 18], look: [0, 1500, 4000], fov: 72 },
    RG_ST: { p: [-60, 28, 0], p2: [-50, 27.5, 2], look: [40, 1350, 4000], fov: 68 },
    RG_PARK: { p: [40, 36, -24], p2: [34, 35, -20], look: [-400, 1300, 4000], fov: 72 },
    SPACE: { p: [-4000, 7000, 21000], p2: [-3000, 6500, 19000], look: [0, -3000, 0], fov: 42 },
    RG_HI: { p: [0, 120, -230], p2: [0, 110, -200], look: [0, 1450, 4000], fov: 68 },
  }),
  stages: [
    [4.3, 8.0, 'RG_PARK', 0, 0, 'النهارده: كويكب قرب أوي من الأرض', 'الكويكب لو قرب أوي… جاذبية الأرض بتفتفته'],
    [8.0, 11.5, 'RG_UP', 0, 3, 'جاذبية الأرض فتفتته حتت!', ''],
    [11.5, 15.0, 'RG_ST', 3, 7, 'الحتت بتلف حوالين الأرض…', ''],
    [15.0, 18.5, 'RG_PARK', 7, 12, 'بقى في السما قوس!', 'الحلقة بتبقى فوق خط الاستوا'],
    [18.5, 22.0, 'SPACE', 12, 15, 'الحلقة كملت!', 'شكل الأرض من الفضا'],
    [22.0, 26.0, 'RG_UP', 15, 20, 'وحتت منها بتقع نيازك!', ''],
    [26.0, 30.0, 'RG_ST', 20, 20, 'وده ممكن يكون حصل بجد!', 'من ٤٦٦ مليون سنة… ٢١ فوهة نيازك كلها قريبة من خط الاستوا'],
    [30.0, 38.0, 'RG_HI', 20, 20, 'وكل ده بدأ بكويكب واحد.', ''],
  ],
  num: d => AR(Math.round(100 * ARC(d))) + '٪',
  lbl: 'الحلقة كملت',
  stats: d => {
    const s = [];
    if (d >= 1) s.push('الكويكب اتفتفت');
    if (d >= 12) s.push('شايفينها من نص الكرة الأرضية');
    if (d >= 15) s.push('نيازك كل يوم');
    return s;
  },
  ask: 'تحب الأرض يبقى ليها حلقة؟',
  // rewind: hold the space view, then cut to the ground under the rewind flash (no fly-through)
  state: (d, t) => t >= 3.0 && t < 4.3 ? { people: 0.7, shot: t < 3.65 ? SHOT_SPACE : SHOT_PARK } : { people: 0.7 },
  init(C) {
    const { THREE } = C;
    E = new THREE.Vector3(0, -RE, 0);
    const n = new THREE.Vector3(0, Math.sin(LAT), -Math.cos(LAT)).normalize();
    U = new THREE.Vector3(1, 0, 0); V = new THREE.Vector3().crossVectors(n, U).normalize();
    const gt = canvasTex(C, 1024, (g, s) => { const R2 = C.rng(77); g.fillStyle = '#1e5fa8'; g.fillRect(0, 0, s, s);
      for (let i = 0; i < 60; i++) { g.fillStyle = ['#3f8f3a', '#7a9a45', '#b59a62'][i % 3]; g.beginPath();
        const x = R2() * s, y = s * (0.2 + 0.6 * R2()); g.ellipse(x, y, 30 + R2() * 90, 20 + R2() * 60, R2() * 3, 0, 6.3); g.fill(); }
      g.fillStyle = 'rgba(255,255,255,0.75)'; for (let i = 0; i < 140; i++) { g.beginPath(); g.ellipse(R2() * s, R2() * s, 20 + R2() * 70, 6 + R2() * 14, 0, 0, 6.3); g.fill(); }
      g.fillStyle = '#f4f8ff'; g.fillRect(0, 0, s, s * 0.06); g.fillRect(0, s * 0.94, s, s * 0.06); });
    gt.colorSpace = THREE.SRGBColorSpace;
    globe = new THREE.Mesh(new THREE.SphereGeometry(RE, 96, 64), new THREE.MeshStandardMaterial({ map: gt, roughness: 0.8, fog: false }));
    globe.position.copy(E); globe.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), n); globe.visible = false; C.scene.add(globe);
    const R3 = C.rng(78), sp = new Float32Array(3000 * 3);
    for (let i = 0; i < 3000; i++) { const th = R3() * 6.283, ph = Math.acos(2 * R3() - 1), r = 60000;
      sp[i * 3] = r * Math.sin(ph) * Math.cos(th); sp[i * 3 + 1] = r * Math.cos(ph); sp[i * 3 + 2] = r * Math.sin(ph) * Math.sin(th); }
    const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.BufferAttribute(sp, 3));
    sky = new THREE.Points(sg, new THREE.PointsMaterial({ color: 0xffffff, size: 1.6, sizeAttenuation: false, fog: false })); sky.visible = false; C.scene.add(sky);
    // radial bands like Saturn's: bright and dim lanes with a couple of gaps
    ringTex = canvasTex(C, 512, (g, s) => {
      for (let x = 0; x < s; x++) { const u = x / s;
        let a = 0.82 + 0.15 * Math.sin(u * 40) * Math.sin(u * 7 + 1) + 0.06 * Math.sin(u * 133);
        if (Math.abs(u - 0.62) < 0.025 || Math.abs(u - 0.3) < 0.01) a = 0.05;
        a *= Math.min(1, u / 0.06, (1 - u) / 0.06);
        const c = Math.round(215 + 30 * Math.sin(u * 23));
        g.fillStyle = `rgba(${c},${c - 30},${c - 80},${Math.max(0, Math.min(1, a))})`; g.fillRect(x, 0, 1, s); }
    });
    ringTex.colorSpace = THREE.SRGBColorSpace;
    ring = new THREE.Mesh(new THREE.BufferGeometry(), new THREE.MeshBasicMaterial({ map: ringTex, transparent: true, side: THREE.DoubleSide, fog: false, depthWrite: false }));
    ring.frustumCulled = false; ring.renderOrder = -1; C.scene.add(ring);
    const dot = canvasTex(C, 64, g => { const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32);
      gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.3, 'rgba(255,240,210,0.7)'); gr.addColorStop(1, 'rgba(255,220,180,0)');
      g.fillStyle = gr; g.fillRect(0, 0, 64, 64); });
    const NF = 1500, fg = new THREE.BufferGeometry(); fg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(NF * 3), 3));
    frag = new THREE.Points(fg, new THREE.PointsMaterial({ map: dot, size: 6, sizeAttenuation: false, transparent: true, depthWrite: false, fog: false, color: 0x7a6650 }));
    frag.frustumCulled = false; C.scene.add(frag);
    const R = C.rng(51); for (let i = 0; i < NF; i++) fragS.push([R(), R(), R()]);
    rock = new THREE.Sprite(new THREE.SpriteMaterial({ map: dot, color: 0x8a7660, fog: false, depthWrite: false })); C.scene.add(rock);
    // meteors: short bright streaks
    const NM = 40, mg = new THREE.BufferGeometry(); mg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(NM * 6), 3));
    mg.setAttribute('color', new THREE.BufferAttribute(new Float32Array(NM * 6), 3));
    meteors = new THREE.LineSegments(mg, new THREE.LineBasicMaterial({ vertexColors: true, transparent: true, fog: false, depthWrite: false, blending: THREE.AdditiveBlending }));
    meteors.frustumCulled = false; C.scene.add(meteors);
    for (let i = 0; i < NM; i++) mS.push([R(), R(), R(), R()]);
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t, L = ARC(d);
    const space = C.camera.position.length() > 9000;
    C.camera.far = space ? 120000 : 40000; C.camera.near = space ? 50 : 0.1; C.camera.updateProjectionMatrix();
    globe.visible = sky.visible = space;
    if (space) { const keep = new Set([globe, sky, ring, frag, rock]);
      for (const o of C.scene.children) if (!keep.has(o) && !o.isLight && o.visible) { o.visible = false; hidden.push(o); } }
    else if (hidden.length) { for (const o of hidden) o.visible = true; hidden = []; }
    if (space) { C.scene.background = new THREE.Color(0x02030a); C.scene.fog.far = 1e6; C.scene.fog.near = 1e6; C.sun.position.set(-8000, 6000, 9000); }
    const v = new THREE.Vector3();
    // the ring arc, centred on the top of the arch (theta = -90 deg), opening both ways as debris spreads
    const Lq = Math.round(L * 400) / 400;
    if (Lq !== lastL) {
      lastL = Lq;
      if (Lq >= 0.1) {
        const seg = Math.max(8, Math.round(360 * Lq)), th0 = -Math.PI / 2 - Lq * Math.PI, rs = 12;
        const pos = [], uv = [], idx = [];
        for (let i = 0; i <= seg; i++) { const th = th0 + (Lq * 2 * Math.PI) * i / seg;
          const taper = Lq < 1 ? Math.min(1, Math.min(i, seg - i) / (seg * 0.12 + 1)) : 1;
          for (let j = 0; j <= rs; j++) { const u = j / rs, r = RIN + (ROUT - RIN) * (0.5 + (u - 0.5) * (0.15 + 0.85 * taper));
            pt(th, r, v); pos.push(v.x, v.y, v.z); uv.push(u, 0.5); } }
        for (let i = 0; i < seg; i++) for (let j = 0; j < rs; j++) { const a = i * (rs + 1) + j, b = a + rs + 1; idx.push(a, b, a + 1, b, b + 1, a + 1); }
        const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx);
        ring.geometry.dispose(); ring.geometry = g;
      }
    }
    ring.visible = L >= 0.1; ring.material.opacity = Math.min(1, Math.max(0, (L - 0.1) / 0.25));
    // the asteroid before the breakup; fragments spread along the arc
    const top = -Math.PI / 2, rMid = (RIN + ROUT) / 2;
    rock.visible = d < 0.45; pt(top + 0.12 - d * 0.1, rMid, v); rock.position.copy(v); rock.scale.setScalar(260);
    const P = frag.geometry.attributes.position.array, show = d < 0.25 ? 0 : d < 1 ? Math.round(1500 * (d - 0.25) / 0.75) : 1500;
    for (let i = 0; i < 1500; i++) { const r = fragS[i];
      if (i >= show) { P[i * 3 + 1] = -1e6; continue; }
      const spreadA = d < 1 ? 0.05 + 0.2 * (d - 0.25) : L * Math.PI;
      const th = top + (r[0] - 0.5) * 2 * spreadA + 0.02 * Math.sin(t * 0.2 + r[2] * 9), rr = RIN + (ROUT - RIN) * (0.5 + (r[1] - 0.5) * (d < 1 ? 0.2 : 0.95));
      pt(th, rr, v); P[i * 3] = v.x; P[i * 3 + 1] = v.y; P[i * 3 + 2] = v.z; }
    frag.geometry.attributes.position.needsUpdate = true;
    frag.material.opacity = d < 12 ? 1 : Math.max(0.3, 1 - (d - 12) / 6);
    // meteors after day 15: short streaks across the southern sky
    const M = meteors.geometry.attributes.position.array, MC = meteors.geometry.attributes.color.array, on = d >= 15;
    for (let i = 0; i < 40; i++) { const r = mS[i], T = 1.4 + r[0], ph = ((t + r[1] * T) % T) / T;
      const live = on && ph < 0.45 && i < 8 + 32 * Math.min(1, (d - 15) / 5), k = ph / 0.45;
      const sx = -900 + r[2] * 1800, sy = 700 + r[3] * 500, sz = 1200 + r[1] * 600, len = 260;
      const x1 = sx - 500 * k, y1 = sy - 700 * k;
      M[i * 6] = x1; M[i * 6 + 1] = y1; M[i * 6 + 2] = sz; M[i * 6 + 3] = x1 + len * 0.58; M[i * 6 + 4] = y1 + len * 0.81; M[i * 6 + 5] = sz;
      const b = live ? Math.sin(k * Math.PI) : 0;
      MC[i * 6] = b; MC[i * 6 + 1] = 0.9 * b; MC[i * 6 + 2] = 0.7 * b; MC[i * 6 + 3] = 0; MC[i * 6 + 4] = 0; MC[i * 6 + 5] = 0; }
    meteors.geometry.attributes.position.needsUpdate = meteors.geometry.attributes.color.needsUpdate = true;
  },
});
