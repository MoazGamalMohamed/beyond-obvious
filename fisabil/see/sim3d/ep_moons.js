// FS-V «لو كوكب تاني مكان القمر؟» — every night a different planet sits where the Moon is (same distance).
// Facts: the Moon is ~384,400 km away and 3,475 km wide. Same distance, width compared with the Moon: Mars 6,779 km
// (~2x), Neptune 49,244 km (~14x), Jupiter 139,820 km (~40x), Saturn 116,460 km (~34x) and its main rings ~273,000 km
// across (~78x). Jupiter's Great Red Spot is a storm wider than Earth; Saturn's rings are ice and rock (NASA).
// Angular sizes on screen are true to scale (the Moon spans ~0.52°). Tides would be catastrophic (not shown).
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';

const W = d => Math.min(4, Math.floor(d + 1e-6));
const NAME = ['القمر', 'المريخ', 'نبتون', 'المشتري', 'زحل'];
const RATIO = [1, 1.95, 14.2, 40.2, 33.5];             // body width / Moon width
const SHOWN = ['١', '٢', '١٤', '٤٠', '٧٨'];              // Saturn: with its rings
const MOON_DEG = 0.52, DIST = 2400;
const DIR = [0.15, 0.8, -1];
let bodies = [], ring, lit = [], stars, dirV;
const H = Math.hypot(DIR[0], DIR[2]), HX = DIR[0] / H, HZ = DIR[2] / H;
const look = (p, el = 20) => [p[0] + HX * 100, p[1] + 100 * Math.tan(el * Math.PI / 180), p[2] + HZ * 100];
const CAMS = [[-20, 2, 64], [30, 2, 66]];
export default makeEpisode({
  title: 'لو كوكب تاني مكان القمر؟',
  hook: 'ده شكل السما لو زحل مكان القمر!',
  end: 4, hookShot: 'SKYA', sound: 'wind', reveal: 22.0,
  day: d => NAME[W(d)],
  shots: Object.assign({}, SHOTS, {
    SKYA: { p: [-20, 2, 64], p2: [-21, 2.3, 61], look: look([-20, 2, 64], 31), fov: 60 },
    SKYB: { p: [30, 2, 66], p2: [31, 2.3, 63], look: look([30, 2, 66], 30), fov: 60 },
    SKYC: { p: [40, 60, 130], p2: [34, 62, 124], look: look([40, 60, 130], 24), fov: 60 },
  }),
  stages: [
    [4.3, 8.0, 'SKYA', 0, 0, 'الليلة: القمر في مكانه', 'القمر بعيد عننا حوالي ٣٨٤ ألف كم'],
    [8.0, 11.5, 'SKYA', 1, 1, 'المريخ مكان القمر!', 'المريخ أعرض من القمر مرتين تقريبًا'],
    [11.5, 15.0, 'SKYB', 2, 2, 'نبتون مكان القمر!', 'كوكب أزرق… أعرض من القمر ١٤ مرة'],
    [15.0, 18.5, 'SKYA', 3, 3, 'المشتري مالي السما!', 'أكبر كوكب في المجموعة الشمسية'],
    [18.5, 22.0, 'SKYC', 3, 3, 'والبقعة الحمرا باينة!', 'البقعة الحمرا عاصفة أوسع من الأرض'],
    [22.0, 26.0, 'SKYB', 4, 4, 'زحل بحلقاته!', 'الحلقات من تلج وصخور'],
    [26.0, 30.0, 'SKYC', 4, 4, 'بالحلقات أعرض من القمر ٧٨ مرة!', ''],
    [30.0, 38.0, 'SKYA', 4, 4, 'بس المد والجزر كان هيبقى كارثة!', ''],
  ],
  num: d => SHOWN[W(d)] + ' مرة',
  lbl: 'عرضه قد القمر',
  stats: d => [W(d) === 0 ? 'ليلة هادية' : 'الناس طالعة تتفرج'],
  ask: 'تحب تشوف أنهي كوكب مكان القمر؟',
  state: d => ({ people: 0.5 }),
  init(C) {
    const { THREE } = C, R = C.rng(4);
    dirV = new THREE.Vector3(...DIR).normalize();
    for (const tr of C.trees) { const q = tr.g.position;                 // clear the view from the park cameras
      for (const [cx, , cz] of CAMS) { const u = (q.x - cx) * HX + (q.z - cz) * HZ, side = Math.abs(-(q.x - cx) * HZ + (q.z - cz) * HX);
        if (u > -4 && u < 60 && side < 6 + u * 0.4) q.y = -80; } }
    const n = 2000, sp = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { const th = R() * 6.283, ph = Math.acos(R() * 0.95), r = 3000;
      sp[i * 3] = r * Math.sin(ph) * Math.cos(th); sp[i * 3 + 1] = r * Math.cos(ph); sp[i * 3 + 2] = r * Math.sin(ph) * Math.sin(th); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(sp, 3));
    stars = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xffffff, size: 2, sizeAttenuation: false, fog: false })); C.scene.add(stars);
    const L = canvasTex(C, 512, (g2, s) => { g2.fillStyle = '#000'; g2.fillRect(0, 0, s, s);
      for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) if (R() < 0.4) { g2.fillStyle = R() < 0.7 ? '#ffd27a' : '#fff1c9'; g2.fillRect(i * 64 + 14, j * 64 + 14, 36, 34); } });
    L.wrapS = L.wrapT = THREE.RepeatWrapping; L.colorSpace = THREE.SRGBColorSpace;
    for (const b of C.buildings) for (const k of [0, 4]) {
      const m = b.m.material[k], t = L.clone(); t.needsUpdate = true;
      const src = k === 0 ? b.texD : b.tex; t.repeat.set(src.repeat.x / 8, src.repeat.y / 8); t.offset.set(R() * 0.5, R() * 0.5);
      m.emissiveMap = t; m.emissive.set(0xffffff); m.emissiveIntensity = 0.7; m.needsUpdate = true; lit.push(m);
    }
    const bands = (cols, spot) => canvasTex(C, 512, (c, s) => {
      const Rb = C.rng(cols.length * 7); let y = 0;
      while (y < s) { const h = 8 + Rb() * 34; c.fillStyle = cols[Math.floor(Rb() * cols.length)]; c.fillRect(0, y, s, h + 1); y += h; }
      c.globalAlpha = 0.25; for (let i = 0; i < 300; i++) { c.fillStyle = cols[i % cols.length]; c.fillRect(Rb() * s, Rb() * s, 30 + Rb() * 80, 2 + Rb() * 4); }
      c.globalAlpha = 1; if (spot) { c.fillStyle = '#c4553a'; c.beginPath(); c.ellipse(s * 0.62, s * 0.64, 34, 18, 0, 0, 6.3); c.fill();
        c.fillStyle = '#d9785a'; c.beginPath(); c.ellipse(s * 0.62, s * 0.64, 20, 10, 0, 0, 6.3); c.fill(); }
    });
    const blotch = (base, cols) => canvasTex(C, 512, (c, s) => { const Rb = C.rng(3); c.fillStyle = base; c.fillRect(0, 0, s, s);
      for (let i = 0; i < 60; i++) { c.fillStyle = cols[i % cols.length]; c.globalAlpha = 0.5; c.beginPath(); c.ellipse(Rb() * s, Rb() * s, 10 + Rb() * 50, 6 + Rb() * 30, Rb() * 3, 0, 6.3); c.fill(); } c.globalAlpha = 1; });
    const TEX = [
      blotch('#c9c9c4', ['#8f8f8a', '#a7a7a2', '#e2e2dc']),
      blotch('#c1502e', ['#8a3a22', '#d9774a', '#6e2c1c']),
      bands(['#3f6fd8', '#4a7fe6', '#3561c4', '#5b8ff0'], false),
      bands(['#e8d3b0', '#c79c6e', '#f2e6cf', '#a8754d', '#d9b88f'], true),
      bands(['#e9d6a6', '#d8bf84', '#f2e4bf', '#c9a96a'], false),
    ];
    TEX.forEach((t, i) => {
      t.colorSpace = THREE.SRGBColorSpace;
      const m = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 32), new THREE.MeshStandardMaterial({ map: t, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: 0.75, roughness: 1, fog: false }));
      C.scene.add(m); bodies.push(m);
    });
    const rt = canvasTex(C, 512, (c, s) => { for (let x = 0; x < s; x++) { const f = x / s, gap = f > 0.62 && f < 0.66;
      const a = gap ? 0.05 : 0.35 + 0.5 * Math.abs(Math.sin(f * 40)) * (f > 0.2 ? 1 : 0.2); c.fillStyle = `rgba(236,220,180,${a})`; c.fillRect(x, 0, 1, s); } });
    const rg = new THREE.RingGeometry(1.24, 2.35, 128, 1), uv = rg.attributes.uv, p = rg.attributes.position;
    for (let i = 0; i < uv.count; i++) { const r = Math.hypot(p.getX(i), p.getY(i)); uv.setXY(i, (r - 1.24) / (2.35 - 1.24), 0.5); }
    ring = new THREE.Mesh(rg, new THREE.MeshBasicMaterial({ map: rt, transparent: true, side: THREE.DoubleSide, fog: false, depthWrite: false }));
    C.scene.add(ring);
  },
  update(C, st) {
    const { THREE } = C, w = W(st.d);
    C.sun.intensity = 0.1; C.hemi.intensity = 0.45; C.hemi.color.set(0x7d8fd6);
    const sky = new THREE.Color(0x070b1c); C.scene.fog.color.copy(sky); C.scene.background = sky; C.scene.fog.near = 300; C.scene.fog.far = 2400;
    C.camera.far = 6000; C.camera.updateProjectionMatrix();
    const rad = DIST * Math.tan((MOON_DEG * RATIO[w]) * Math.PI / 360);
    bodies.forEach((b, i) => { b.visible = i === w; });
    const b = bodies[w];
    b.position.copy(C.camera.position).addScaledVector(dirV, DIST); b.scale.setScalar(rad);
    const up = new THREE.Vector3(0, 1, 0), pole = up.clone().addScaledVector(dirV, -up.dot(dirV)).normalize();   // pole across the view
    pole.applyAxisAngle(dirV, w === 4 ? 0.3 : 0.08);
    b.quaternion.setFromUnitVectors(up, pole).multiply(new THREE.Quaternion().setFromAxisAngle(up, st.t * 0.03 + 3.14));
    ring.visible = w === 4; ring.position.copy(b.position); ring.scale.setScalar(rad);
    const nrm = pole.clone().multiplyScalar(Math.cos(0.45)).addScaledVector(dirV, -Math.sin(0.45)).normalize();
    ring.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), nrm);
  },
});
