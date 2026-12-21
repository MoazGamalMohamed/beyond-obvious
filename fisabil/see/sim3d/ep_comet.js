// FS-V «لو مذنب عدى جنب الأرض؟» — a bright comet comes a bit closer every night (what-if: its distance shrinks by
// 18% a night, 90 million km → about 2 million km in 20 nights). It does not hit; it passes.
// Facts: a comet's nucleus is a ball of ice and dust a few km across; near the Sun it boils off gas and dust that the
// sunlight and the solar wind push AWAY from the Sun, so the tail always points away from the Sun (NASA "Comets").
// Comet Hyakutake passed 15 million km (0.1 AU) from Earth on 25 Mar 1996 and its tail stretched up to about 100° of
// sky (Wikipedia "Comet Hyakutake"; space.com 20016). Lexell's Comet (1770) passed about 2.2 million km (0.015 AU,
// ~6 Moon distances) from Earth, the closest comet approach ever recorded (NASA CNEOS "historic comets"; Wikipedia).
// Tail length here ~40 million km in space; seen from Earth its angle grows as the comet nears.
import { makeEpisode, AR, clamp } from './story.js';
import { SHOTS } from './shots.js';
import { stars, litWindows, glowTex, sky } from './aprkit.js';

const D = d => 90 * Math.pow(0.82, d);                        // distance, million km
const dTxt = d => { const x = D(d); return x >= 10 ? AR(Math.round(x)) : AR(x.toFixed(1)).replace('.', '٫'); };
const TAIL = d => Math.min(150, (Math.atan(40 / D(d)) * 180) / Math.PI * 1.15);   // degrees of sky
const R = 2000, SEG = 90;
let tail, tail2, ion, head, head2, starP, win, base;
const H0 = { az: 1, alt: 12 };                                 // the head: low over the far end of the road (west)
const dirOf = (THREE, az, alt) => { az *= Math.PI / 180; alt *= Math.PI / 180; return new THREE.Vector3(Math.cos(alt) * Math.cos(az), Math.sin(alt), Math.cos(alt) * Math.sin(az)); };
export default makeEpisode({
  title: 'لو مذنب عدى جنب الأرض؟',
  hook: 'ده شكل السما بعد ٢٠ ليلة!',
  end: 20, hookShot: 'UP', sound: 'wind', reveal: 26.0,
  shots: Object.assign({}, SHOTS, {
    ROAD: { p: [-150, 1.7, -3], p2: [-140, 1.7, -3], look: [300, 150, 0], fov: 58, wob: 0.02 },
    ROADW: { p: [-150, 1.7, -3], p2: [-142, 1.8, -3], look: [300, 260, 0], fov: 82, wob: 0.02 },
    UP: { p: [-150, 1.7, -3], p2: [-144, 1.7, -3], look: [200, 420, 20], fov: 100, wob: 0.02 },
    ROOF: { p: [-90, 60, 70], p2: [-84, 61, 66], look: [500, 330, 20], fov: 75 },
  }),
  stages: [
    [4.3, 8.0, 'ROAD', 0, 0, 'النهارده: نجمة باهتة… وليها ديل!', 'المذنب كورة تلج وتراب بعرض كام كيلو'],
    [8.0, 11.5, 'ROAD', 0, 5, 'كل ليلة بيقرب… والديل بيطول.', 'الشمس بتسيح التلج فيطلع غاز وتراب'],
    [11.5, 15.0, 'ROADW', 5, 10, 'الديل دايما عكس الشمس!', 'ضوء الشمس وريحها بيزقوا الديل بعيد عنها'],
    [15.0, 18.5, 'ROOF', 10, 13, 'أقرب من مذنب هياكوتاكي ١٩٩٦!', 'هياكوتاكي عدى على بعد ١٥ مليون كيلو'],
    [18.5, 22.0, 'UP', 13, 16, 'الديل بقى ماسك نص السما!', ''],
    [22.0, 26.0, 'ROOF', 16, 19, 'الليل بقى منور… من غير قمر.', ''],
    [26.0, 30.0, 'UP', 19, 20, 'أقرب من مذنب ليكسل ١٧٧٠!', 'أقرب مذنب اتسجل: حوالي ٢ مليون كيلو'],
    [30.0, 38.0, 'UP', 20, 20, 'بيعدي جنبنا… ويكمل طريقه.', ''],
  ],
  num: d => dTxt(d) + ' مليون كم',
  lbl: 'بعد المذنب عن الأرض',
  stats: d => { const s = ['كل ليلة أقرب']; if (d >= 5) s.push('الديل عكس الشمس'); if (d >= 13) s.push('الديل ماسك نص السما'); if (d >= 19) s.push('أقرب مذنب في التاريخ'); return s; },
  ask: 'لو طلع فوق بيتك الليلة… هتصوره؟',
  state: d => ({ people: 0.8, walkSpeed: 0.2 }),
  init(C) {
    const { THREE } = C;
    starP = stars(C, 2200, 31); win = litWindows(C, 32);
    // tails = ribbons of 90 segments, re-shaped every frame; texture: bright along the axis, fading to the sides
    const tex = (r, g2, b2) => { const cv = document.createElement('canvas'); cv.width = 64; cv.height = 256; const x = cv.getContext('2d'), im = x.createImageData(64, 256);
      for (let j = 0; j < 256; j++) for (let i = 0; i < 64; i++) { const u = j / 255, w = (i - 31.5) / 32, k = Math.exp(-w * w * 4.5) * Math.pow(1 - u, 0.9) * (0.85 + 0.15 * Math.sin(i * 1.7 + j * 0.11)), o = (j * 64 + i) * 4;
        im.data[o] = r; im.data[o + 1] = g2; im.data[o + 2] = b2; im.data[o + 3] = 255 * k; }
      x.putImageData(im, 0, 0); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; return t; };
    const rib = (map) => { const g = new THREE.BufferGeometry(), n = SEG + 1, uv = new Float32Array(n * 2 * 2), idx = [];
      for (let i = 0; i < n; i++) { uv.set([0, i / SEG, 1, i / SEG], i * 4); if (i < SEG) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } }
      g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 2 * 3), 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setIndex(idx);
      const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ map, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, side: THREE.DoubleSide }));
      m.frustumCulled = false; C.scene.add(m); return m; };
    tail = rib(tex(255, 240, 200)); tail2 = rib(tex(255, 225, 170)); ion = rib(tex(120, 180, 255));
    head = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex(C, 'rgba(235,255,245,1)', 'rgba(120,220,200,0)'), fog: false, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
    head2 = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex(C, 'rgba(255,255,255,1)', 'rgba(255,255,255,0)'), fog: false, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
    C.scene.add(head); C.scene.add(head2);
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t;
    const near = clamp(d / 20);
    C.sun.intensity = 0.04 + 0.12 * near; C.hemi.intensity = 0.42 + 0.35 * near; C.hemi.color.set(0x7a8cd0).lerp(new THREE.Color(0xbfe8ff), near * 0.5);
    sky(C, new THREE.Color(0x090e22).lerp(new THREE.Color(0x1a2a4a), near * 0.6), 300, 2600); win.set(0.7);
    starP.material.opacity = 1 - 0.5 * near;
    for (const c of C.cars) if (c.position.x < -60 && c.position.x > -175) c.visible = false;
    const h = dirOf(THREE, H0.az, H0.alt), up = new THREE.Vector3(0, 1, 0);
    // tail plane: from the head, away from the Sun (the Sun is below the western horizon) = up and slightly south
    const ax = new THREE.Vector3().crossVectors(h, up.clone().add(new THREE.Vector3(0, 0, 0.25))).normalize();
    const L = TAIL(d) * Math.PI / 180, bright = clamp(0.25 + 0.75 * Math.pow(1 - D(d) / 90, 0.7));
    const hp = h.clone().multiplyScalar(R);
    const v = new THREE.Vector3(), q = new THREE.Quaternion();
    const shape = (m, len, w0, w1, bend, op) => { const P = m.geometry.attributes.position.array;
      for (let i = 0; i <= SEG; i++) { const f = i / SEG, ang = f * len; q.setFromAxisAngle(ax, ang); v.copy(h).applyQuaternion(q).addScaledVector(ax, bend * f * f * len);
        const w = (w0 + (w1 - w0) * f) * len; const c = v.clone().normalize();
        const a1 = c.clone().addScaledVector(ax, -w).normalize().multiplyScalar(R), a2 = c.clone().addScaledVector(ax, w).normalize().multiplyScalar(R);
        P.set([a1.x, a1.y, a1.z, a2.x, a2.y, a2.z], i * 6); }
      m.geometry.attributes.position.needsUpdate = true; m.material.opacity = op; };
    const fl = 0.93 + 0.07 * Math.sin(t * 2.3);
    shape(tail, L, 0.03, 0.34, 0.4, Math.min(1, 1.3 * bright) * fl); shape(tail2, L * 0.85, 0.015, 0.16, 0.2, bright); shape(ion, L * 1.08, 0.008, 0.035, -0.06, bright * fl);
    head.position.copy(hp); head2.position.copy(hp);
    const hs = R * (0.02 + 0.07 * Math.pow(near, 1.5)); head.scale.set(hs, hs, 1); head2.scale.set(hs * 0.35, hs * 0.35, 1);
    head.material.opacity = 0.6 + 0.4 * bright; head2.material.opacity = 0.9;
  },
});
