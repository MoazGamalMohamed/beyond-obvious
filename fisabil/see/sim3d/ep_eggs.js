// FS-V «لو السما مطرت بيض؟» — eggs rain on the city (many crack); the layer rises 25 cm a day.
// Facts: an egg shell has thousands of tiny pores (~7,000-17,000) so the chick can breathe; one ostrich egg holds
// about as much as 24 hen eggs; an egg is strongest at its ends, which is why squeezing it end to end rarely breaks it.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, loose, canvasTex, merged } from './mech.js';

let pile, drops, top;
const H = d => 0.25 * d;
export default makeEpisode({
  title: 'لو السما مطرت بيض؟',
  hook: 'ده شكل المدينة بعد ٨٠ يوم!',
  end: 80, hookShot: 'AER_LOW', shots: SHOTS, sound: 'rain', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: يوم عادي', 'قشرة البيضة فيها آلاف الخروم الصغيرة عشان الكتكوت يتنفس'],
    [8.0, 11.5, 'STREET', 0, 1.2, 'السما بتمطر بيض!', 'البيضة أقوى من طرفها… عشان كده صعب تكسرها بالضغط'],
    [11.5, 15.0, 'ROAD', 1.2, 6, 'الشارع بقى أومليت.', 'بيضة النعامة قد حوالي ٢٤ بيضة فرخة'],
    [15.0, 18.5, 'FACADE', 6, 20, 'البيض وصل الدور التاني.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 20, 45, 'المدينة بقت كرتونة بيض عملاقة!', ''],
    [22.0, 26.0, 'AER_MID', 45, 70, 'بحر أبيض وأصفر.', ''],
    [26.0, 30.0, 'AER_MID', 70, 80, 'والشمس بتسوي البيض اللي فوق.', ''],
    [30.0, 38.0, 'AER_LOW', 80, 80, 'محتاجين طاسة قد المدينة!', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع البيض في الشارع',
  stats: d => { const s = [d < 1 ? 'الناس بتلم بيض' : 'الناس طلعت فوق']; if (d >= 2) s.push('الطرق بتزحلق'); if (d >= 20) s.push('سعر البيض صفر'); return s; },
  ask: 'بتحب البيض مسلوق ولا مقلي ولا أومليت؟',
  state: d => ({ people: d < 1 ? 1 : 0, walkSpeed: d > 0.1 ? 1.6 : 1 }),
  init(C) {
    const { THREE } = C;
    const egg = c => merged(C, [[new THREE.SphereGeometry(0.03, 12, 9), c, { s: [1, 1.3, 1] }]]);
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.55, emissive: 0x221a10, emissiveIntensity: 0.3 });
    drops = []; top = [];
    [0xfffaf0, 0xe8b98a, 0xfffaf0, 0xd9a273].forEach((c, i) => { const geo = egg(c);
      drops.push(rain(C, { N: 230, box: 40, height: 40, speed: 10, size: 2.6, geo, mat, seed: 20 + i }));
      top.push(loose(C, { N: 550, geo, mat, seed: 110 + i, size: 1.9, bob: 0.0, spin: 0 })); });
    pile = fill(C, { color: 0xffffff, rough: 0.5, amp: 0.08, wl: 0.25, speed: 0.2,
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#f3e6d0'; g.fillRect(0, 0, n, n); const R = C.rng(6);
        for (let i = 0; i < 230; i++) { const x = R() * n, y = R() * n, a = R() * 6.3;
          if (R() < 0.18) { g.fillStyle = 'rgba(255,255,255,0.9)'; g.beginPath(); g.ellipse(x, y, 16, 12, a, 0, 6.3); g.fill();
            g.fillStyle = '#ffb300'; g.beginPath(); g.arc(x + 2, y, 6.5, 0, 6.3); g.fill(); g.fillStyle = '#ffe082'; g.beginPath(); g.arc(x, y - 2, 2.2, 0, 6.3); g.fill(); }
          else { g.fillStyle = 'rgba(0,0,0,0.12)'; g.beginPath(); g.ellipse(x + 2, y + 2, 9, 12, a, 0, 6.3); g.fill();
            g.fillStyle = R() < 0.5 ? '#fffaf0' : '#e8b98a'; g.beginPath(); g.ellipse(x, y, 9, 12, a, 0, 6.3); g.fill();
            g.fillStyle = 'rgba(255,255,255,0.6)'; g.beginPath(); g.arc(x - 3, y - 4, 2.5, 0, 6.3); g.fill(); } } }), rep: 260 });
    pile.mesh.material.map.anisotropy = C.renderer.capabilities.getMaxAnisotropy();
  },
  update(C, st) {
    const h = H(st.d);
    pile.set(h > 0.03 ? h + 0.08 : 0, st.t);
    drops.forEach(r => r.set(st.d < 0.005 ? 0 : 0.7, st.t, h, 1));
    top.forEach(r => r.set(h + 0.05, st.t, h > 0.03));
  },
});
