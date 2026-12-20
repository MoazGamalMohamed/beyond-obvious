// FS-V «لو أنوار المدينة طفت شوية كل ليلة؟» — every night 10% more of the city's lights go off.
// Facts (Falchi et al., Science Advances 2016, "The new world atlas of artificial night sky brightness"): about 80% of
// people live under light-polluted skies and the Milky Way is hidden from more than one third of humanity.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';

let lit = [], stars, faint, mw;
const OFF = d => Math.min(100, 10 * d);
export default makeEpisode({
  title: 'لو أنوار المدينة طفت شوية كل ليلة؟',
  hook: 'ده شكل السما بعد ١٠ ليالي!',
  end: 10, hookShot: 'SKY', sound: 'wind', reveal: 22.0,
  day: d => 'الليلة ' + AR(Math.floor(d + 1e-6)),
  shots: Object.assign({}, SHOTS, {
    SKY: { p: [-40, 70, 150], p2: [-30, 72, 140], look: [0, 220, -700], fov: 70 },
    SKY2: { p: [90, 130, 210], p2: [78, 126, 198], look: [0, 280, -800], fov: 66 },
    UP: { p: [-20, 12, 56], p2: [-16, 12.5, 54], look: [-8, 170, -40], fov: 80 },
  }),
  stages: [
    [4.3, 8.0, 'SKY', 0, 0, 'الليلة: المدينة منورة', '٨٠٪ من الناس عايشين تحت سما فيها تلوث ضوئي'],
    [8.0, 11.5, 'SKY2', 0, 3, 'كل ليلة بنطفي أنوار أكتر…', ''],
    [11.5, 15.0, 'SKY', 3, 5, 'النجوم بدأت تبان!', ''],
    [15.0, 18.5, 'UP', 5, 7, 'نجوم أكتر من أي وقت شفته.', ''],
    [18.5, 22.0, 'SKY2', 7, 9, 'وده درب التبانة!', 'تلت البشر مش بيقدروا يشوفوه من بيوتهم'],
    [22.0, 26.0, 'SKY', 9, 10, 'المدينة كلها طفت.', ''],
    [26.0, 30.0, 'UP', 10, 10, 'ده نفس السما اللي شافها أجدادنا.', ''],
    [30.0, 38.0, 'SKY', 10, 10, 'النور الصناعي بيخبي عننا الكون.', ''],
  ],
  num: d => AR(Math.round(OFF(d))) + '٪',
  lbl: 'الأنوار المطفية',
  stats: d => [d < 5 ? 'السما رمادي' : 'السما سودا وصافية', d >= 7 ? 'الناس طالعة السطوح' : 'الشوارع منورة'],
  ask: 'شفت درب التبانة بعينك قبل كده؟',
  state: d => ({ people: Math.max(0, 0.6 - d * 0.05) }),
  init(C) {
    const { THREE } = C, R = C.rng(31);
    const pts = (n, r0, size) => { const sp = new Float32Array(n * 3);
      for (let i = 0; i < n; i++) { const th = R() * 6.283, ph = Math.acos(R() * 0.97), r = r0;
        sp[i * 3] = r * Math.sin(ph) * Math.cos(th); sp[i * 3 + 1] = r * Math.cos(ph); sp[i * 3 + 2] = r * Math.sin(ph) * Math.sin(th); }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(sp, 3));
      const p = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xffffff, size, sizeAttenuation: false, fog: false, transparent: true, opacity: 0 }));
      p.frustumCulled = false; C.scene.add(p); return p; };
    stars = pts(400, 3000, 2.6); faint = pts(6000, 3100, 1.6);
    // Milky Way: a glowing band on a big sphere, tilted across the sky
    const tex = canvasTex(C, 1024, (g, n) => { g.fillStyle = '#000'; g.fillRect(0, 0, n, n); const Rb = C.rng(5);
      g.translate(n / 2, n / 2); g.rotate(-0.6); g.translate(-n / 2, -n / 2);
      const gr = g.createLinearGradient(0, n * 0.36, 0, n * 0.64);
      gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(0.35, 'rgba(150,160,210,0.35)'); gr.addColorStop(0.5, 'rgba(235,215,190,0.7)');
      gr.addColorStop(0.65, 'rgba(150,160,210,0.35)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(-n * 0.5, n * 0.36, n * 2, n * 0.28);
      for (let i = 0; i < 420; i++) { const x = -n * 0.3 + Rb() * n * 1.6, y = n / 2 + (Rb() + Rb() - 1) * n * 0.07;     // glowing clumps
        const r = g.createRadialGradient(x, y, 0, x, y, 10 + Rb() * 26); r.addColorStop(0, 'rgba(255,240,220,0.35)'); r.addColorStop(1, 'rgba(255,240,220,0)');
        g.fillStyle = r; g.fillRect(x - 40, y - 40, 80, 80); }
      for (let i = 0; i < 26; i++) { const x = -n * 0.3 + Rb() * n * 1.6, y = n / 2 + (Rb() - 0.5) * n * 0.03; g.fillStyle = 'rgba(5,4,12,0.3)';   // dust lanes
        g.beginPath(); g.ellipse(x, y, 60 + Rb() * 120, 2 + Rb() * 4, (Rb() - 0.5) * 0.3, 0, 6.3); g.fill(); }
      for (let i = 0; i < 2500; i++) { const y = n / 2 + (Rb() + Rb() + Rb() - 1.5) * n * 0.1; g.fillStyle = `rgba(255,255,255,${0.3 + 0.5 * Rb()})`; g.fillRect(-n * 0.3 + Rb() * n * 1.6, y, 1.5, 1.5); } });
    tex.colorSpace = THREE.SRGBColorSpace;
    mw = new THREE.Mesh(new THREE.PlaneGeometry(5200, 5200), new THREE.MeshBasicMaterial({ map: tex, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, fog: false }));
    mw.position.set(0, 1500, -2300); mw.lookAt(0, 100, 150); mw.frustumCulled = false; C.scene.add(mw);
    // every building gets its own lit-window material and a night when it switches off
    const L = canvasTex(C, 512, (g2, s) => { g2.fillStyle = '#000'; g2.fillRect(0, 0, s, s);
      for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) if (R() < 0.55) { g2.fillStyle = R() < 0.7 ? '#ffd27a' : '#fff1c9'; g2.fillRect(i * 64 + 14, j * 64 + 14, 36, 34); } });
    L.wrapS = L.wrapT = THREE.RepeatWrapping; L.colorSpace = THREE.SRGBColorSpace;
    for (const b of C.buildings) { const off = R() * 10;
      for (const k of [0, 4]) {
        const m = b.m.material[k], t = L.clone(); t.needsUpdate = true;
        const src = k === 0 ? b.texD : b.tex; t.repeat.set(src.repeat.x / 8, src.repeat.y / 8); t.offset.set(R() * 0.5, R() * 0.5);
        m.emissiveMap = t; m.emissive.set(0xffffff); m.emissiveIntensity = 1.0; m.needsUpdate = true; lit.push([m, off]);
      } }
  },
  update(C, st) {
    const { THREE } = C, d = st.d, f = OFF(st.d) / 100;
    C.camera.far = 6000; C.camera.updateProjectionMatrix();
    for (const [m, off] of lit) m.emissiveIntensity = d < off ? 1.0 : Math.max(0, 1 - (d - off) * 3);
    C.sun.intensity = 0.05; C.hemi.intensity = 0.5 - 0.3 * f; C.hemi.color.set(0x6f86c9);
    const sky = new THREE.Color(0x3a3550).lerp(new THREE.Color(0x03050d), Math.min(1, f * 1.2));    // orange-grey glow -> black
    C.scene.fog.color.copy(sky); C.scene.background = sky; C.scene.fog.near = 300; C.scene.fog.far = 2600;
    stars.material.opacity = Math.min(1, 0.15 + f * 1.5);
    faint.material.opacity = Math.max(0, Math.min(1, (f - 0.3) * 1.6));
    mw.material.opacity = Math.max(0, Math.min(1, (f - 0.5) * 2.5));
  },
});
