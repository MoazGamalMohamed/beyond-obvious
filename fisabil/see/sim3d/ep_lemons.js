// FS-V «لو السما مطرت لمون؟» — lemons rain on the city; the layer rises 25 cm a day.
// Facts: a lemon with a zinc and a copper electrode makes ~0.9 V (a "lemon battery"); lemons usually float in water;
// sailors used citrus to prevent scurvy (vitamin C), shown by James Lind's 1747 trial.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, loose, canvasTex, merged } from './mech.js';

let pile, drops, top;
const H = d => 0.25 * d;
export default makeEpisode({
  title: 'لو السما مطرت لمون؟',
  hook: 'ده شكل المدينة بعد ٨٠ يوم!',
  end: 80, hookShot: 'AER_LOW', shots: SHOTS, sound: 'rain', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: يوم عادي', 'اللمونة ممكن تعمل كهربا… حوالي ١ فولت!'],
    [8.0, 11.5, 'STREET', 0, 1.2, 'السما بتمطر لمون!', 'اللمون بيعوم على وش المية'],
    [11.5, 15.0, 'ROAD', 1.2, 6, 'العربيات بتغرق في اللمون.', 'البحارة زمان كانوا بياكلوا لمون عشان مايعيوش'],
    [15.0, 18.5, 'FACADE', 6, 20, 'اللمون وصل الدور التاني.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 20, 45, 'المدينة بقت كوباية لمون!', ''],
    [22.0, 26.0, 'AER_MID', 45, 70, 'بحر أصفر عمقه ٦ أدوار.', ''],
    [26.0, 30.0, 'AER_MID', 70, 80, 'وريحة اللمون في كل حتة.', ''],
    [30.0, 38.0, 'AER_LOW', 80, 80, 'محتاجين سكر كتير أوي!', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع اللمون في الشارع',
  stats: d => { const s = [d < 1 ? 'الناس بتلم لمون' : 'الناس طلعت فوق']; if (d >= 2) s.push('الطرق مقفولة'); if (d >= 20) s.push('سعر اللمون صفر'); return s; },
  ask: 'بتحب اللمون بالنعناع ولا من غير؟',
  state: d => ({ people: d < 1 ? 1 : 0, walkSpeed: d > 0.1 ? 1.6 : 1 }),
  init(C) {
    const { THREE } = C, Y = 0xffe135, G = 0x43a047;
    const geo = merged(C, [
      [new THREE.SphereGeometry(0.035, 12, 9), Y, { s: [1.3, 1, 1] }],
      [new THREE.ConeGeometry(0.01, 0.015, 6), Y, { p: [0.05, 0, 0], r: [0, 0, -Math.PI / 2] }],
      [new THREE.ConeGeometry(0.008, 0.012, 6), Y, { p: [-0.05, 0, 0], r: [0, 0, Math.PI / 2] }],
      [new THREE.BoxGeometry(0.03, 0.003, 0.014), G, { p: [-0.045, 0.02, 0], r: [0, 0.4, 0.5] }],
    ]);
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.45, emissive: 0x332600, emissiveIntensity: 0.4, flatShading: true });
    drops = rain(C, { N: 900, box: 40, height: 40, speed: 9, size: 2.6, geo, mat });
    top = loose(C, { N: 2400, geo, mat, size: 1.8, bob: 0.005, spin: 0 });
    pile = fill(C, { color: 0xffffff, rough: 0.45, amp: 0.1, wl: 0.25, speed: 0.3,
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#d9b800'; g.fillRect(0, 0, n, n); const R = C.rng(6);
        for (let i = 0; i < 230; i++) { const x = R() * n, y = R() * n, a = R() * 6.3;
          g.fillStyle = 'rgba(0,0,0,0.15)'; g.beginPath(); g.ellipse(x + 2, y + 2, 13, 10, a, 0, 6.3); g.fill();
          if (R() < 0.12) { g.fillStyle = '#fff59d'; g.beginPath(); g.arc(x, y, 10, 0, 6.3); g.fill(); g.strokeStyle = '#fbc02d'; g.lineWidth = 1.5; for (let k = 0; k < 8; k++) { g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(k * 0.785) * 9, y + Math.sin(k * 0.785) * 9); g.stroke(); } }
          else { g.fillStyle = '#ffe135'; g.beginPath(); g.ellipse(x, y, 13, 10, a, 0, 6.3); g.fill(); g.fillStyle = 'rgba(255,255,255,0.5)'; g.beginPath(); g.arc(x - 4, y - 3, 3, 0, 6.3); g.fill(); } } }), rep: 260 });
    pile.mesh.material.map.anisotropy = C.renderer.capabilities.getMaxAnisotropy();
  },
  update(C, st) {
    const h = H(st.d);
    pile.set(h > 0.03 ? h + 0.08 : 0, st.t);
    drops.set(st.d < 0.005 ? 0 : 0.7, st.t, h, 1);
    top.set(h + 0.03, st.t, h > 0.03);
  },
});
