// FS-V «لو الزرع بقى ينور أكتر كل ليلة؟» — the city's trees and bushes glow, twice as bright every night.
// Night 0 starts at starlight level on the street (~0.001 lux) and doubles each night: 2^d x.
// Facts: the Firefly Petunia (Light Bio, USDA cleared 2023, on sale since 2024) glows with genes from a glowing
//   mushroom (Neonothopanus nambi), Mitiouchkina et al., Nature Biotechnology 38, 944 (2020).
// Light levels (standard illuminance tables, e.g. Schlyter "Radiometry and photometry in astronomy"; IES):
//   starlight ~0.001 lux, full moon ~0.1-0.3 lux, street lighting ~10-20 lux, offices ~300-500 lux,
//   overcast day ~100-1000 lux. A city sky above a few lux hides most stars (light pollution, Falchi et al. 2016).
// Stage d checks (lux = 0.001 * 2^d): d8 = 0.26 (full moon), d11 = 2, d14 = 16 (street lamps), d17 = 131, d19 = 524.
import { makeEpisode, bigWords, AR, clamp } from './story.js';
import { SHOTS } from './shots.js';
import { stars, litWindows, glowTex, sky } from './aprkit.js';

let bush, halo, crowns = [], starP, win;
const NB = 2600;
const LUX = d => 0.001 * Math.pow(2, d);
const G = d => clamp(d / 20);                       // 0..1 along the story (log brightness)
const luxTxt = d => { const l = LUX(d); return l < 0.01 ? 'زي نور النجوم' : l < 0.2 ? 'أقل من نور القمر' : l < 1 ? 'زي نور القمر الكامل'
  : l < 10 ? 'أنور من القمر' : l < 100 ? 'زي عواميد النور' : l < 400 ? 'أنور من الشارع' : 'زي نهار مغيم'; };
export default makeEpisode({
  title: 'لو الزرع بقى ينور أكتر كل ليلة؟',
  hook: 'ده نص الليل… بعد ٢٠ ليلة!',
  end: 20, hookShot: 'AER_MID', sound: 'wind', reveal: 26.0,
  shots: Object.assign({}, SHOTS, { BUSH: { p: [-26, 2.2, 20], p2: [-20, 2.4, 19], look: [-8, 2, 34], fov: 55 },
    PLOW: { p: [34, 7, 14], p2: [24, 7, 15], look: [-10, 1, 48], fov: 58 } }),
  stages: [
    [4.3, 8.0, 'BUSH', 0, 0, 'الليلة دي: الزرع بينور… بالعافية.', 'زرع منور بيتباع من ٢٠٢٤ بجينات من فطر'],
    [8.0, 11.5, 'PARK', 0, 4, 'كل ليلة نوره بيزيد الضعف.', 'من غير كهربا خالص'],
    [11.5, 15.0, 'PLOW', 4, 8, 'الجنينة بقت باينة في الضلمة.', ''],
    [15.0, 18.5, 'WIDE', 8, 11, 'نوره بقى قد نور القمر الكامل!', 'القمر الكامل حوالي ٠٫٢ لوكس'],
    [18.5, 22.0, 'STREET', 11, 14, 'تمشي في الشارع من غير عمود نور.', ''],
    [22.0, 26.0, 'AER_LOW', 14, 17, 'بقى قد نور عواميد الشارع!', 'نور الشارع حوالي ١٠ لـ٢٠ لوكس'],
    [26.0, 30.0, 'AER_HI', 17, 19, 'النجوم اختفت من السما.', 'نور المدينة بيغطي على النجوم'],
    [30.0, 38.0, 'AER_MID', 19, 20, 'نص الليل… والدنيا زي نهار مغيم!', 'النهار المغيم من ١٠٠ لـ١٠٠٠ لوكس'],
  ],
  num: d => bigWords(Math.round(Math.pow(2, d))),
  lbl: 'النور زاد كام مرة',
  day: d => 'الليلة ' + AR(Math.floor(d + 1e-6)),
  stats: d => [luxTxt(d)],
  ask: 'تحب يبقى عندك زرع بينور؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: 0.5, walkSpeed: 0.4 }),
  init(C) {
    const { THREE } = C, R = C.rng(77);
    for (const tr of C.trees) tr.g.traverse(o => { if (o.isMesh && o.geometry.type === 'IcosahedronGeometry' && o.visible) { o.material = o.material.clone(); crowns.push(o); } });
    // glowing bushes: sidewalk opposite the lamps + park beds
    const geo = new THREE.IcosahedronGeometry(0.9, 1);
    bush = new THREE.InstancedMesh(geo, new THREE.MeshBasicMaterial({ color: 0xffffff }), NB);
    const m = new THREE.Matrix4(), q = new THREE.Quaternion(), s = new THREE.Vector3(), p = new THREE.Vector3(), c = new THREE.Color();
    const pal = [0x5dffb0, 0x7affe0, 0x9dff6a, 0x6ad8ff, 0xc28dff];
    const pos = new Float32Array(NB * 3);
    for (let i = 0; i < NB; i++) {
      let x, z;
      if (i < 500) { x = -245 + (i / 500) * 490 + (R() - 0.5) * 0.6; z = 11.8 + R() * 0.6; }
      else { x = -240 + R() * 480; z = 14 + R() * 56; }
      const sc = 0.5 + R() * 0.8; p.set(x, 0.5 * sc, z); s.set(sc, sc * 0.8, sc); m.compose(p, q, s); bush.setMatrixAt(i, m);
      bush.setColorAt(i, c.set(pal[Math.floor(R() * pal.length)])); pos.set([x, 0.9 * sc, z], i * 3);
    }
    C.scene.add(bush);
    const hg = new THREE.BufferGeometry(); hg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    halo = new THREE.Points(hg, new THREE.PointsMaterial({ map: glowTex(C, 'rgba(140,255,200,1)', 'rgba(140,255,200,0)', 64), size: 5, sizeAttenuation: true,
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, color: 0x8affc8 }));
    C.scene.add(halo);
    starP = stars(C, 1800, 12); win = litWindows(C, 13);
  },
  update(C, st) {
    const { THREE } = C, g = G(st.d), e = 0.03 + 1.1 * Math.pow(g, 2);
    for (const o of crowns) { o.material.emissive.set(0x47ffb4); o.material.emissiveIntensity = e; }
    bush.material.color.setScalar(0.07 + 1.0 * Math.pow(g, 1.8));
    halo.material.opacity = 0.1 + 0.45 * Math.pow(g, 1.5); halo.material.size = 2 + 3 * g;
    starP.material.opacity = clamp(1 - (st.d - 12) / 5);
    win.set(0.6 * (1 - 0.6 * g));
    C.sun.intensity = 0.03 + 0.25 * Math.pow(g, 2); C.sun.color.set(0x9fffd0);
    C.hemi.intensity = 0.32 + 1.6 * Math.pow(g, 1.8); C.hemi.color.set(0x7a8cd0).lerp(new THREE.Color(0x9fffcf), g);
    const skyc = new THREE.Color(0x070b1c).lerp(new THREE.Color(0x2f5a58), Math.pow(g, 2));
    sky(C, skyc, 300, 2400);
  },
});
