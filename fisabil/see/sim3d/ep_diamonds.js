// FS-V «لو السما مطرت ألماظ؟» — diamonds rain on the city; the layer rises 20 cm a day.
// Facts: inside Neptune and Uranus, carbon may be squeezed into diamonds that "rain" down (Kraus et al., Nature
// Astronomy 2017, laser experiment at SLAC); diamond is pure carbon, like pencil graphite; the biggest rough diamond
// ever found, the Cullinan (South Africa, 1905), weighed 3,106 carats, about 621 g.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, loose, canvasTex } from './mech.js';

let pile, drops = [], tops = [], spk, sR = [];
const H = d => 0.2 * d;
export default makeEpisode({
  title: 'لو السما مطرت ألماظ؟',
  hook: 'ده شكل المدينة بعد ١٠٠ يوم!',
  end: 100, hookShot: 'AER_LOW', shots: SHOTS, sound: 'coins', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: يوم عادي', 'العلماء بيتوقعوا مطر ألماظ جوه كوكب نبتون'],
    [8.0, 11.5, 'STREET', 0, 1.5, 'السما بتمطر ألماظ!', 'الألماظ كربون… زي سن القلم الرصاص'],
    [11.5, 15.0, 'ROAD', 1.5, 7, 'العربيات بتغرق في الألماظ.', 'أكبر ألماظة اتلقت: حوالي ٦٢٠ جرام'],
    [15.0, 18.5, 'FACADE', 7, 20, 'الألماظ وصل الدور التاني.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 20, 45, 'المدينة كلها بتلمع!', ''],
    [22.0, 26.0, 'AER_MID', 45, 75, 'والألماظ بقى أرخص من الرملة.', ''],
    [26.0, 30.0, 'AER_MID', 75, 100, 'بس أطول العمارات باينة.', ''],
    [30.0, 38.0, 'AER_LOW', 100, 100, 'لما كل حاجة ألماظ… مفيش حاجة غالية!', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع الألماظ',
  stats: d => { const s = [d < 1 ? 'الناس بتلم ألماظ' : 'الناس طلعت فوق']; if (d >= 2) s.push('الطرق مقفولة'); if (d >= 20) s.push('محلات الدهب قفلت'); return s; },
  ask: 'كنت هتعمل إيه بأول ألماظة؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: d < 1 ? 1 : 0, walkSpeed: d > 0.1 ? 1.6 : 1 }),
  init(C) {
    const { THREE } = C;
    const gem = new THREE.OctahedronGeometry(0.05, 0); gem.scale(1, 0.8, 1);
    [[0xe8f7ff, 0], [0x9fe7ff, 1], [0xffc2f0, 2], [0xfff2a6, 3]].forEach(([c, i]) => {
      const mat = new THREE.MeshStandardMaterial({ color: c, roughness: 0.05, metalness: 0.2, flatShading: true, emissive: c, emissiveIntensity: 0.45, envMapIntensity: 2 });
      drops.push(rain(C, { N: 260, box: 40, height: 40, speed: 9, size: 2.4, geo: gem, mat, seed: 50 + i }));
      tops.push(loose(C, { N: 700, geo: gem, mat, seed: 70 + i, size: 2.2, bob: 0.0, spin: 0.4 }));
    });
    pile = fill(C, { color: 0xffffff, rough: 0.15, amp: 0.05, wl: 0.3, speed: 0.2, mat: { metalness: 0.5, emissive: 0x6688aa, emissiveIntensity: 0.35 },
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#cfe6f3'; g.fillRect(0, 0, n, n); const R = C.rng(14);
        for (let i = 0; i < 420; i++) { const x = R() * n, y = R() * n, r = 5 + R() * 6, a = R() * 6.3;
          const cs = R() < 0.12 ? ['#ffc2f0', '#ff8fd8'] : R() < 0.2 ? ['#9fe7ff', '#45b6e6'] : ['#ffffff', '#8fb3c9'];
          for (let k = 0; k < 4; k++) { g.fillStyle = k % 2 ? cs[1] : cs[0]; g.beginPath(); g.moveTo(x, y);
            g.lineTo(x + Math.cos(a + k * 1.57) * r, y + Math.sin(a + k * 1.57) * r); g.lineTo(x + Math.cos(a + (k + 1) * 1.57) * r, y + Math.sin(a + (k + 1) * 1.57) * r); g.fill(); } }
        for (let i = 0; i < 60; i++) { const x = R() * n, y = R() * n; g.fillStyle = '#ffffff'; g.fillRect(x - 4, y - 0.5, 8, 1); g.fillRect(x - 0.5, y - 4, 1, 8); } }), rep: 200 });
    pile.mesh.material.map.anisotropy = C.renderer.capabilities.getMaxAnisotropy();
    const star = canvasTex(C, 64, (g, n) => { const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.15, 'rgba(255,255,255,0.8)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
      g.fillStyle = gr; g.fillRect(28, 0, 8, 64); g.fillRect(0, 28, 64, 8); g.beginPath(); g.arc(32, 32, 8, 0, 6.3); g.fill(); });
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(600 * 3), 3));
    spk = new THREE.Points(geo, new THREE.PointsMaterial({ map: star, size: 0.5, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, color: 0xffffff }));
    spk.frustumCulled = false; C.scene.add(spk); const R = C.rng(77); for (let i = 0; i < 600; i++) sR.push([R(), R(), R()]);
  },
  update(C, st) {
    const h = H(st.d);
    pile.set(h > 0.03 ? h + 0.05 : 0, st.t);
    drops.forEach(r => r.set(st.d < 0.005 ? 0 : 0.7, st.t, h, 1));
    tops.forEach(r => r.set(h + 0.04, st.t, h > 0.03));
    const cp = C.camera.position, box = Math.max(8, Math.min(110, (cp.y - h) * 1.7)), P = spk.geometry.attributes.position.array;
    spk.visible = h > 0.03; spk.material.size = 0.022 * box * (0.8 + 0.4 * Math.sin(st.t * 9));
    for (let i = 0; i < 600; i++) { const r = sR[i], cyc = Math.floor(st.t * 2.5 + r[2] * 7), a = (Math.sin(cyc * 12.9898 + i * 78.233) * 43758.5) % 1, b = (Math.sin(cyc * 39.346 + i * 11.135) * 24634.6) % 1;
      P[i * 3] = cp.x + (Math.abs(a) - 0.5) * box; P[i * 3 + 1] = h + 0.12; P[i * 3 + 2] = cp.z - box * 0.45 + (Math.abs(b) - 0.5) * box; }
    spk.geometry.attributes.position.needsUpdate = true;
  },
});
