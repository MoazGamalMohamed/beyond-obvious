// FS-V «لو مكعب دهب في شارعك كبر متر كل يوم؟» — a solid gold cube on the road grows 1 m a side every day.
// Facts: gold density 19.3 t per cubic metre; a standard (London Good Delivery) bar is ~400 troy oz ≈ 12.4 kg;
// all the gold ever mined is about 220,000 t (World Gold Council, above-ground stocks, end 2025), a cube of
// about 22 m a side; US official gold reserves ≈ 8,133 t (World Gold Council, World Official Gold Holdings).
// Comparisons: a car ~1.5 t (46 cars in the street ≈ 70 t); a floor ~3 m; double-decker bus ~4.4 m.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex, skyEnv } from './mech.js';

const CX = -12, CZ = 4;
const S = d => Math.max(0, d);                       // side (m)
const TONS = d => 19.3 * Math.pow(S(d), 3);
let cube, bar, glints;
export default makeEpisode({
  title: 'لو مكعب دهب في شارعك كبر متر كل يوم؟',
  hook: 'ده شكل الشارع بعد ٢٢ يوم!',
  end: 22, hookShot: 'G_HOOK', sound: 'coins', reveal: 22.0,
  shots: Object.assign({}, SHOTS, {
    G_HOOK: { p: [40, 14, 52], p2: [32, 13, 44], look: [CX, 9, CZ], fov: 55 },
    G_BAR: { p: [CX + 1.4, 0.55, CZ + 1.6], p2: [CX + 1.1, 0.5, CZ + 1.3], look: [CX, 0.05, CZ], fov: 45 },
    G_ST: { p: [-60, 1.7, 7.5], p2: [-50, 1.7, 7.2], look: [CX, 4, CZ], fov: 55 },
    G_LOW: { p: [CX + 7, 2.2, CZ + 8], p2: [CX + 6, 2, CZ + 7], look: [CX, 0.6, CZ], fov: 50 },
    G_LOW2: { p: [CX - 14, 2.5, CZ + 12], p2: [CX - 12, 2.5, CZ + 10.5], look: [CX, 1.5, CZ], fov: 55 },
    G_AER: { p: [CX + 45, 40, CZ + 60], p2: [CX + 38, 36, CZ + 52], look: [CX, 5, CZ], fov: 50 },
    G_FAR: { p: [CX + 70, 22, CZ + 90], p2: [CX + 60, 20, CZ + 80], look: [CX, 14, CZ - 10], fov: 50 },
    G_UP: { p: [CX + 18, 1.5, CZ + 22], p2: [CX + 15, 1.5, CZ + 19], look: [CX, 14, CZ], fov: 65 },
  }),
  stages: [
    [4.3, 8.0, 'G_BAR', 0, 0, 'النهارده: سبيكة دهب واحدة', 'السبيكة الكبيرة وزنها حوالي ١٢ كيلو'],
    [8.0, 11.5, 'G_LOW', 0, 2, 'المكعب بيكبر متر كل يوم…', 'متر مكعب دهب = حوالي ١٩ طن… أتقل من ٣ أفيال'],
    [11.5, 15.0, 'G_LOW2', 2, 5, 'أتقل من كل العربيات اللي في الشارع!', ''],
    [15.0, 18.5, 'G_UP', 5, 10, 'أعلى من أوتوبيس دورين!', ''],
    [18.5, 22.0, 'G_AER', 10, 14, 'أكتر من كل دهب أمريكا!', 'احتياطي أمريكا الرسمي حوالي ٨ آلاف طن'],
    [22.0, 26.0, 'G_HOOK', 14, 22, 'أعلى من عمارة ٤ أدوار!', ''],
    [26.0, 30.0, 'G_UP', 22, 22, 'ده تقريبًا كل الدهب اللي البشر طلعوه في التاريخ!', 'حوالي ٢٢٠ ألف طن… مكعب ضلعه حوالي ٢٢ م'],
    [30.0, 38.0, 'G_FAR', 22, 22, 'كل دهب الدنيا… أصغر من عمارة ٨ أدوار!', ''],
  ],
  num: d => S(d) < 0.05 ? '١٢ كجم' : TONS(d) < 1000 ? AR(Math.round(TONS(d))) + ' طن' : AR(Math.round(TONS(d) / 1000)) + ' ألف طن',
  lbl: 'وزن الدهب',
  stats: d => {
    const s = ['ضلع المكعب: ' + AR(Math.floor(S(d))) + ' م'];
    if (d >= 1) s.push('الشارع اتقفل');
    if (d >= 6) s.push('الحراسة حواليه ٢٤ ساعة');
    return s;
  },
  ask: 'لو معاك الدهب ده… هتعمل بيه إيه؟',
  state: d => ({ people: d < 1 ? 1 : 0.6 }),
  init(C) {
    const { THREE } = C;
    const env = skyEnv(C, 0xfff3c8, 0x8a6a2a);
    const tex = canvasTex(C, 512, (g, n) => {          // a wall of stacked bars
      g.fillStyle = '#e6b422'; g.fillRect(0, 0, n, n);
      const bw = n / 4, bh = n / 8;
      for (let r = 0; r < 8; r++) for (let c = -1; c < 5; c++) {
        const x = c * bw + (r % 2) * bw / 2, y = r * bh;
        const gr = g.createLinearGradient(0, y, 0, y + bh);
        gr.addColorStop(0, '#ffe58a'); gr.addColorStop(0.45, '#f2c232'); gr.addColorStop(1, '#b8860b');
        g.fillStyle = gr; g.fillRect(x + 3, y + 3, bw - 6, bh - 6);
        g.strokeStyle = 'rgba(120,80,0,0.6)'; g.lineWidth = 3; g.strokeRect(x + 3, y + 3, bw - 6, bh - 6);
      }
    });
    tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.colorSpace = THREE.SRGBColorSpace;
    const mat = new THREE.MeshStandardMaterial({ map: tex, metalness: 0.55, roughness: 0.35, envMap: env, envMapIntensity: 0.85, color: 0xfff0c8 });
    cube = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), mat); cube.castShadow = cube.receiveShadow = true; C.scene.add(cube);
    // one Good Delivery bar (~25 x 7 x 4 cm, trapezoid look approximated by a box)
    bar = new THREE.Mesh(new THREE.BoxGeometry(0.25, 0.045, 0.075), new THREE.MeshStandardMaterial({ color: 0xf2c232, metalness: 0.85, roughness: 0.25, envMap: env }));
    bar.position.set(CX, 0.17, CZ); bar.castShadow = true; C.scene.add(bar);
    const ped = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.15, 0.4), new THREE.MeshStandardMaterial({ color: 0x3a2a4a, roughness: 0.6 }));
    ped.position.set(CX, 0.075, CZ); ped.name = 'ped'; C.scene.add(ped); bar.userData.ped = ped;
    const sp = canvasTex(C, 64, g => { const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32);
      gr.addColorStop(0, 'rgba(255,255,240,1)'); gr.addColorStop(0.3, 'rgba(255,240,180,0.5)'); gr.addColorStop(1, 'rgba(255,220,120,0)');
      g.fillStyle = gr; g.fillRect(0, 0, 64, 64); });
    const N = 40, pos = new Float32Array(N * 3); const gg = new THREE.BufferGeometry(); gg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    glints = new THREE.Points(gg, new THREE.PointsMaterial({ map: sp, size: 1, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
    glints.frustumCulled = false; C.scene.add(glints);
  },
  update(C, st) {
    const s = S(st.d), t = st.t, on = s > 0.02;
    cube.visible = on; bar.visible = !on; bar.userData.ped.visible = !on;
    if (on) { cube.scale.set(s, s, s); cube.position.set(CX, s / 2, CZ);
      cube.material.map.repeat.set(Math.max(1, s / 1.0), Math.max(1, s / 0.5)); }
    const half = s / 2 + 1.5;
    C.cars.forEach(g => { g.visible = !(Math.abs(g.position.x - CX) < half + 2 && Math.abs(g.position.z - CZ) < half); });
    C.people.forEach(q => { if (Math.abs(q.g.position.x - CX) < half && Math.abs(q.g.position.z - CZ) < half) q.g.visible = false; });
    C.trees.forEach(q => { if (Math.abs(q.g.position.x - CX) < half && Math.abs(q.g.position.z - CZ) < half) q.g.visible = false; });
    // glints twinkle on the faces facing the camera side (+x, +z)
    const P = glints.geometry.attributes.position.array, sz = Math.max(0.12, s * 0.07), o = 0.05 + s * 0.06;
    glints.material.size = on ? sz * 2.5 : 0.06;
    for (let i = 0; i < 40; i++) {
      const ph = Math.floor(t * 1.5 + i * 0.37), h = Math.sin(ph * 12.9898 + i * 78.233) * 43758.5453, u = h - Math.floor(h);
      const h2 = Math.sin(ph * 39.3 + i * 11.1) * 24634.6, v = h2 - Math.floor(h2), face = i % 3;
      if (!on) { P[i * 3] = CX + (u - 0.5) * 0.2; P[i * 3 + 1] = 0.2; P[i * 3 + 2] = CZ + 0.04; continue; }
      if (face === 0) { P[i * 3] = CX + s / 2 + o; P[i * 3 + 1] = v * s; P[i * 3 + 2] = CZ + (u - 0.5) * s; }
      else if (face === 1) { P[i * 3] = CX + (u - 0.5) * s; P[i * 3 + 1] = v * s; P[i * 3 + 2] = CZ + s / 2 + o; }
      else { P[i * 3] = CX + (u - 0.5) * s; P[i * 3 + 1] = s + o; P[i * 3 + 2] = CZ + (v - 0.5) * s; }
    }
    glints.geometry.attributes.position.needsUpdate = true;
    glints.material.opacity = 0.5 + 0.5 * Math.abs(Math.sin(t * 3));
  },
});
