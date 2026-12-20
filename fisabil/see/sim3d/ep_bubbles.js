// FS-V «لو الشوارع اتملت فقاقيع صابون؟» — soap foam rises 50 cm a day and bubbles drift over the city.
// Facts: a soap bubble's wall is roughly a micrometre thick or less, about 100 times thinner than a hair (~70 µm);
// its colours come from light reflecting off both faces of that thin film and interfering (thin-film interference).
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, canvasTex, skyEnv } from './mech.js';

let foam, bub, bS = [];
const NB = 500, H = d => 0.5 * d;
export default makeEpisode({
  title: 'لو الشوارع اتملت فقاقيع صابون؟',
  hook: 'ده شكل المدينة بعد ٦٠ يوم!',
  end: 60, hookShot: 'AER_LOW', shots: SHOTS, sound: 'water', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: شوارع عادية', 'غشا الفقاعة أرفع من الشعرة ١٠٠ مرة'],
    [8.0, 11.5, 'STREET', 0, 1.2, 'الرغوة طالعة من كل حتة!', 'ألوانها جاية من النور اللي بينعكس من وشين الغشا'],
    [11.5, 15.0, 'ROAD', 1.2, 4, 'العربيات بتختفي في الرغوة.', 'العربية طولها ١.٥ م'],
    [15.0, 18.5, 'FACADE', 4, 12, 'الدور التاني غرق في الصابون.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 12, 25, 'المدينة بقت بانيو رغوة!', ''],
    [22.0, 26.0, 'AER_MID', 25, 45, 'وفقاقيع قد العربيات طايرة.', ''],
    [26.0, 30.0, 'AER_MID', 45, 60, 'ريحة نضافة في كل حتة.', ''],
    [30.0, 38.0, 'AER_LOW', 60, 60, 'أنضف مدينة في العالم!', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع الرغوة',
  stats: d => { const s = [d < 1 ? 'الأطفال فرحانين' : 'الكل بيتزحلق']; if (d >= 2) s.push('الطرق مقفولة'); if (d >= 24) s.push('مفيش حاجة باينة غير الأبراج'); return s; },
  ask: 'كنت هتعمل فقاعة قد إيه؟',
  state: d => ({ people: d < 1.5 ? 1 : 0, walkSpeed: d > 0.1 ? 0.6 : 1 }),
  init(C) {
    const { THREE } = C, env = skyEnv(C, 0xd6efff, 0x9ad0ff);
    foam = fill(C, { color: 0xffffff, rough: 0.6, amp: 0.3, wl: 0.18, speed: 0.25,
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#eef6ff'; g.fillRect(0, 0, n, n); const R = C.rng(4);
        for (let i = 0; i < 500; i++) { const x = R() * n, y = R() * n, r = 2 + R() * 9; g.strokeStyle = 'rgba(160,190,230,0.55)'; g.lineWidth = 1.2;
          g.beginPath(); g.arc(x, y, r, 0, 6.3); g.stroke(); g.fillStyle = 'rgba(255,255,255,0.8)'; g.beginPath(); g.arc(x - r * 0.35, y - r * 0.35, r * 0.25, 0, 6.3); g.fill(); } }), rep: 260 });
    // bubbles are camera-facing discs painted like a real bubble: clear middle, rainbow rim, a bright window highlight
    const bt = canvasTex(C, 256, (g, n) => { const c = n / 2;
      const rim = g.createRadialGradient(c, c, n * 0.3, c, c, n * 0.5);
      rim.addColorStop(0, 'rgba(255,255,255,0)'); rim.addColorStop(0.55, 'rgba(120,200,255,0.10)'); rim.addColorStop(0.78, 'rgba(255,110,220,0.7)'); rim.addColorStop(0.9, 'rgba(255,225,90,0.95)'); rim.addColorStop(1, 'rgba(255,255,255,0)');
      g.fillStyle = rim; g.fillRect(0, 0, n, n);
      const sw = g.createLinearGradient(0, 0, n, n); sw.addColorStop(0, 'rgba(120,255,200,0.25)'); sw.addColorStop(0.5, 'rgba(255,255,255,0)'); sw.addColorStop(1, 'rgba(140,120,255,0.25)');
      g.globalCompositeOperation = 'source-atop'; g.fillStyle = sw; g.fillRect(0, 0, n, n); g.globalCompositeOperation = 'source-over';
      g.fillStyle = 'rgba(255,255,255,0.85)'; g.beginPath(); g.ellipse(c - n * 0.2, c - n * 0.22, n * 0.08, n * 0.045, -0.7, 0, 6.3); g.fill(); });
    bt.colorSpace = THREE.SRGBColorSpace;
    const mat = new THREE.MeshBasicMaterial({ map: bt, transparent: true, depthWrite: false });
    bub = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), mat, NB); bub.frustumCulled = false; C.scene.add(bub);
    const R = C.rng(8); for (let i = 0; i < NB; i++) bS.push([R(), R(), R(), R()]);
  },
  update(C, st) {
    const { THREE } = C, h = H(st.d);
    foam.set(h > 0.03 ? h + 0.1 : 0, st.t);
    const cp = C.camera.position, box = Math.max(25, Math.min(200, (cp.y - h) * 2.2)), n = st.d < 0.05 ? 0 : NB;
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3();
    for (let i = 0; i < NB; i++) { const r = bS[i];
      if (i >= n) { m4.makeScale(0, 0, 0); bub.setMatrixAt(i, m4); continue; }
      const size = (0.25 + r[3] * r[3] * 1.4) * Math.max(1, box / 40);
      const y = h + ((r[2] * box * 0.6 + st.t * (0.5 + r[3])) % (box * 0.6));
      m4.compose(v.set(cp.x + (r[0] - 0.5) * box + 1.5 * Math.sin(st.t * 0.6 + r[3] * 9), y, cp.z - box * 0.5 + (r[1] - 0.5) * box), C.camera.quaternion, s.setScalar(size)); bub.setMatrixAt(i, m4); }
    bub.instanceMatrix.needsUpdate = true;
  },
});
