// FS-V «لو العناكب اتضاعفت كل يوم؟» — 100 spiders in the park today, twice as many every day.
// Facts: March 2012, Wagga Wagga (Australia): millions of spiders fleeing floodwater "ballooned" on silk threads and
// blanketed fields and trees in silk (National Geographic, 7 Mar 2012; Australian Geographic); spider silk is
// stronger than steel of the same weight (Britannica, "spider silk"); Darwin's bark spider (Madagascar) spins webs
// across rivers, with bridge lines up to 25 m (Agnarsson et al., PLoS ONE 2010).
import { makeEpisode, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex, merged } from './mech.js';

const NW = 1600, N = d => 100 * Math.pow(2, d);
let webs, wS = [], veils = [], wraps = [], groundSilk, hero, spiders;
const ramp = (d, a, b) => Math.max(0, Math.min(1, (d - a) / (b - a)));
export default makeEpisode({
  title: 'لو العناكب اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ٢٠ يوم!',
  end: 20, hookShot: 'AER_LOW', sound: 'wind', reveal: 22.0,
  shots: Object.assign({}, SHOTS, {
    WEB: { p: [-20.2, 1.55, 41.1], p2: [-20.1, 1.55, 40.85], look: [-20, 1.5, 40], fov: 50 },
    LAWN: { p: [12, 7, 76], p2: [6, 6.5, 72], look: [-12, 2, 32], fov: 55 },
    TREES: { p: [-40, 3, 62], p2: [-34, 3, 58], look: [-15, 3, 35], fov: 55 },
  }),
  stages: [
    [4.3, 8.0, 'WEB', 0, 0, 'النهارده: ١٠٠ عنكبوت في الجنينة', 'خيط العنكبوت أقوى من الصلب لو بنفس الوزن'],
    [8.0, 11.5, 'TREES', 0, 6, 'كل يوم العدد بيتضاعف…', 'فيه عنكبوت بيمد خيط شبكته على عرض نهر ٢٥ م'],
    [11.5, 15.0, 'LAWN', 6, 10, 'شبك بين كل شجرة والتانية!', ''],
    [15.0, 18.5, 'TREES', 10, 14, 'الشجر لبس طرحة بيضا!', ''],
    [18.5, 22.0, 'FACADE', 14, 18, 'الشبك وصل للعماير!', ''],
    [22.0, 26.0, 'AER_LOW', 18, 20, 'المدينة كلها متغلفة حرير!', ''],
    [26.0, 30.0, 'LAWN', 20, 20, 'ده حصل بجد في أستراليا سنة ٢٠١٢!', 'ملايين العناكب هربت من فيضان وغطت الحقول والشجر بالحرير'],
    [30.0, 38.0, 'AER_LOW', 20, 20, 'وكل ده بدأ بـ ١٠٠ عنكبوت.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد العناكب',
  stats: d => {
    const s = [];
    if (d >= 4) s.push('الناموس اختفى');
    if (d >= 10) s.push('الشجر أبيض');
    if (d >= 14) s.push('الشبابيك متغطية');
    return s;
  },
  ask: 'بتخاف من العنكبوت ولا لأ؟',
  state: d => ({ people: d < 12 ? 1 : 0.4 }),
  init(C) {
    const { THREE } = C, R = C.rng(31);
    const webTex = canvasTex(C, 512, (g, n) => {
      g.clearRect(0, 0, n, n); g.strokeStyle = 'rgba(255,255,255,0.95)'; g.lineWidth = 2.2;
      const c = n / 2, K = 16;
      for (let k = 0; k < K; k++) { const a = k / K * 6.283; g.beginPath(); g.moveTo(c, c); g.lineTo(c + Math.cos(a) * c * 0.98, c + Math.sin(a) * c * 0.98); g.stroke(); }
      g.lineWidth = 1.6; g.beginPath();
      for (let s = 0; s < 34 * K; s++) { const a = s / K * 6.283, r = c * (0.06 + 0.9 * s / (34 * K));
        const x = c + Math.cos(a) * r, y = c + Math.sin(a) * r; s ? g.lineTo(x, y) : g.moveTo(x, y); }
      g.stroke();
    });
    const silk = canvasTex(C, 512, (g, n) => {
      g.fillStyle = 'rgba(255,255,255,0.5)'; g.fillRect(0, 0, n, n);
      for (let i = 0; i < 1400; i++) { g.strokeStyle = `rgba(255,255,255,${0.4 + R() * 0.6})`; g.lineWidth = 1.5 + R() * 2.5;
        const x = R() * n, y = R() * n, a = R() * 3.14, l = 30 + R() * 140; g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); }
    });
    silk.wrapS = silk.wrapT = THREE.RepeatWrapping;
    const wm = new THREE.MeshBasicMaterial({ map: webTex, transparent: true, side: THREE.DoubleSide, depthWrite: false, opacity: 0.85 });
    webs = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), wm, NW); webs.frustumCulled = false; C.scene.add(webs);
    const PT = C.trees.filter(q => !q.born && q.g.position.z > 12).map(q => ({ x: q.g.position.x, z: q.g.position.z }));
    // where webs go: between park trees, lamp posts, fences, then building facades
    for (let i = 0; i < NW; i++) {
      const r = [R(), R(), R(), R(), R()];
      let x, y, z, s, yaw;
      if (i < 700) {                          // strung between two neighbouring park trees
        const a = PT[Math.floor(r[0] * PT.length)], b = PT.filter(q => q !== a).sort((p1, p2) => Math.hypot(p1.x - a.x, p1.z - a.z) - Math.hypot(p2.x - a.x, p2.z - a.z))[Math.floor(r[1] * 3)];
        const f = 0.5 + (r[2] - 0.5) * 0.3; x = a.x + (b.x - a.x) * f; z = a.z + (b.z - a.z) * f;
        s = Math.min(7, Math.hypot(b.x - a.x, b.z - a.z) * 0.8); y = Math.max(s / 2 + 0.2, 1.5 + r[3] * 2); yaw = -Math.atan2(b.z - a.z, b.x - a.x); }
      else if (i < 1000) { x = -230 + r[0] * 460; z = r[1] < 0.5 ? -9.8 : 9.8; y = 1.5 + r[2] * 6; s = 2 + r[3] * 5; yaw = 0; }
      else { const b = C.buildings[Math.floor(r[0] * C.buildings.length)]; const side = r[1] < 0.5;
        x = b.x + (side ? (r[2] - 0.5) * b.w : b.w / 2 + 0.3); z = b.z + (side ? b.d / 2 + 0.3 : (r[2] - 0.5) * b.d);
        y = 2 + r[3] * Math.max(2, b.h - 4); s = 3 + r[4] * 6; yaw = side ? 0 : Math.PI / 2; }
      wS.push({ x, y, z, s, yaw, k: i / NW });
    }
    // the hero web with a garden spider, close to the camera on day 0
    const sp = merged(C, [
      [new THREE.SphereGeometry(0.012, 10, 8), 0x3a2416, { p: [0, -0.008, 0], s: [1, 1.3, 0.8] }],
      [new THREE.SphereGeometry(0.006, 8, 6), 0x24150c, { p: [0, 0.01, 0] }],
      [new THREE.SphereGeometry(0.004, 6, 4), 0xf2d38a, { p: [0, -0.01, 0.009] }],
      ...[...Array(8)].map((_, k) => { const a = (k < 4 ? -1 : 1) * (0.5 + (k % 4) * 0.35); const sgn = k < 4 ? -1 : 1;
        return [new THREE.CylinderGeometry(0.0012, 0.0012, 0.03, 4), 0x24150c, { p: [sgn * 0.012, 0.012 - (k % 4) * 0.007, 0], r: [0, 0, sgn * (1.2 - (k % 4) * 0.25)] }]; }),
    ]);
    hero = new THREE.Group(); hero.position.set(-20, 1.5, 40);
    const hw = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 0.9), new THREE.MeshBasicMaterial({ map: webTex, transparent: true, side: THREE.DoubleSide, depthWrite: false, opacity: 0.95 }));
    hero.add(hw);
    const hs = new THREE.Mesh(sp, new THREE.MeshLambertMaterial({ vertexColors: true })); hs.scale.setScalar(2.2); hs.position.z = 0.01; hero.add(hs);
    C.scene.add(hero);
    spiders = new THREE.InstancedMesh(sp, new THREE.MeshLambertMaterial({ vertexColors: true }), NW); spiders.frustumCulled = false; C.scene.add(spiders);
    // silk veils over trees, sheets on the park, wraps on buildings
    const vm = () => new THREE.MeshStandardMaterial({ map: silk, color: 0xffffff, transparent: true, opacity: 0, depthWrite: false, roughness: 0.5, side: THREE.DoubleSide, emissive: 0x666666 });
    for (const t of C.trees) { if (t.born) continue;
      const prof = [[0.9, 0], [1.6, 2.5], [2.9, 4.2], [2.6, 5.8], [1.2, 7.0], [0.01, 7.3]].map(([r0, y0]) => new THREE.Vector2(r0 * t.s, y0 * t.s));
      const v = new THREE.Mesh(new THREE.LatheGeometry(prof, 12), vm());
      v.position.set(t.g.position.x, 0, t.g.position.z); C.scene.add(v); veils.push(v); }
    groundSilk = new THREE.Mesh(new THREE.PlaneGeometry(1400, 60), vm()); groundSilk.material.map = silk.clone(); groundSilk.material.map.needsUpdate = true;
    groundSilk.material.map.repeat.set(120, 6); groundSilk.rotation.x = -Math.PI / 2; groundSilk.position.set(0, 0.06, 42); C.scene.add(groundSilk);
    for (const b of C.buildings) { const w = new THREE.Mesh(new THREE.BoxGeometry(b.w + 0.8, b.h + 0.4, b.d + 0.8), vm());
      w.material.map = silk.clone(); w.material.map.needsUpdate = true; w.material.map.repeat.set(b.w / 8, b.h / 8);
      w.position.set(b.x, (b.h + 0.4) / 2, b.z); w.userData.r = R(); C.scene.add(w); wraps.push(w); }
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t, n = N(d);
    // number of webs shown grows with the log of the spider count: park first, then streets, then buildings
    const show = Math.min(NW, Math.round(NW * Math.pow(Math.min(1, Math.log2(n / 100 + 1) / 18), 1.2)));
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s = new THREE.Vector3();
    for (let i = 0; i < NW; i++) {
      const w = wS[i], on = i < show;
      if (!on) { m4.makeScale(0, 0, 0); webs.setMatrixAt(i, m4); spiders.setMatrixAt(i, m4); continue; }
      e.set(0, w.yaw, 0.05 * Math.sin(t * 1.3 + i)); q.setFromEuler(e);
      m4.compose(v.set(w.x, w.y, w.z), q, s.set(w.s, w.s, w.s)); webs.setMatrixAt(i, m4);
      m4.compose(v.set(w.x, w.y, w.z), q, s.set(4, 4, 4)); spiders.setMatrixAt(i, m4);
    }
    webs.instanceMatrix.needsUpdate = spiders.instanceMatrix.needsUpdate = true;
    hero.rotation.z = 0.04 * Math.sin(t * 1.1);
    const a = ramp(d, 7.5, 11.5) * 0.85, g = ramp(d, 7, 12) * 0.7, b = ramp(d, 14, 19.5);
    for (const vv of veils) { vv.material.opacity = a; vv.visible = a > 0; }
    groundSilk.material.opacity = g; groundSilk.visible = g > 0;
    for (const w of wraps) { const o = Math.max(0, Math.min(1, b * 1.6 - w.userData.r * 0.6)) * 0.8; w.material.opacity = o; w.visible = o > 0.01; }
    const haze = ramp(d, 12, 20);
    C.scene.fog.color.set(0xcfe6ff).lerp(new THREE.Color(0xeef0f2), haze);
  },
});
