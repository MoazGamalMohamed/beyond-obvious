// FS-V «لو الطيارات الورق اتضاعفت كل يوم؟» — 10 kites over the park today, twice as many every day.
// Facts: kites were invented in China more than 2,000 years ago (Mozi and Lu Ban, 5th-4th century BC; Encyclopaedia
// Britannica, "kite"); the largest kite ever flown had a lifting area of 1,019 m² ("Flag of Kuwait", Kuwait 2005,
// Guinness World Records); a kite flies because the wind pushes on its tilted face and the string holds it at an angle.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { merged } from './mech.js';

const NK = 40960, N = d => 10 * Math.pow(2, d), H0 = [-20, 40];
const PAL = [[0xff3b3b, 0xffd60a], [0x2ec4f1, 0xffffff], [0x37d67a, 0xff7ad9], [0xff9f1c, 0x9b5de5], [0xffd60a, 0x2ec4f1], [0xff7ad9, 0x37d67a], [0x9b5de5, 0xff9f1c]];
let kites, tails, lines, K = [], kid;
const WX = 0.8, WZ = -0.6;                              // wind blows toward +x / -z: kites fly downwind of their flyer
function kitePos(i, t, out) {
  const k = K[i], L = k[3], el = k[4] + 0.06 * Math.sin(t * 0.7 + k[5] * 9);
  const sw = 0.15 * Math.sin(t * 0.9 + k[5] * 20);
  const h = L * Math.cos(el), dx = WX * Math.cos(sw) - WZ * Math.sin(sw), dz = WZ * Math.cos(sw) + WX * Math.sin(sw);
  out[0] = k[0] + dx * h; out[1] = 1.2 + L * Math.sin(el); out[2] = k[1] + dz * h; return out;
}
export default makeEpisode({
  title: 'لو الطيارات الورق اتضاعفت كل يوم؟',
  hook: 'ده شكل السما بعد ١٢ يوم!',
  end: 12, hookShot: 'K_UP', sound: 'wind', reveal: 26.0,
  shots: Object.assign({}, SHOTS, {
    K0: { p: [-22.2, 1.5, 41.9], p2: [-22.0, 1.55, 41.7], look: [-14.4, 4.4, 35.2], fov: 75, wob: 0.04 },
    K_PARK: { p: [-60, 4, 78], p2: [-54, 4.5, 74], look: [0, 25, 20], fov: 60 },
    K_UP: { p: [-30, 2, 60], p2: [-26, 2.2, 57], look: [10, 55, -10], fov: 72 },
    K_ST: { p: [-70, 2, 7.5], p2: [-60, 2.2, 7.2], look: [30, 30, -6], fov: 62 },
  }),
  stages: [
    [4.3, 8.0, 'K0', 0, 0, 'النهارده: ١٠ طيارات ورق فوق الجنينة', 'اتخترعت في الصين من أكتر من ٢٠٠٠ سنة'],
    [8.0, 11.5, 'K_PARK', 0, 5, 'كل يوم العدد بيتضاعف…', 'الهوا بيزق وشها المايل… والخيط ماسكها'],
    [11.5, 15.0, 'K_PARK', 5, 8, 'سما الجنينة بقت ألوان!', ''],
    [15.0, 18.5, 'K_ST', 8, 10, 'الطيارات وصلت فوق الشارع!', ''],
    [18.5, 22.0, 'AER_LOW', 10, 11, 'خيوط في كل حتة!', ''],
    [22.0, 26.0, 'K_UP', 11, 12, 'السما بقت زحمة ألوان!', ''],
    [26.0, 30.0, 'K_UP', 12, 12, '٤٠ ألف طيارة ورق!', 'أكبر طيارة ورق طارت: مساحتها أكتر من ١٠٠٠ متر مربع'],
    [30.0, 38.0, 'AER_LOW', 12, 12, 'وكل ده بدأ بـ ١٠.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الطيارات الورق',
  stats: d => {
    const km = N(d) * 50 / 1000;
    return ['طول الخيوط: ' + (km < 1 ? AR(Math.round(km * 1000)) + ' متر' : bigWords(Math.round(km)) + ' كيلو')];
  },
  ask: 'آخر مرة طيرت طيارة ورق إمتى؟',
  state: d => ({ people: d < 9 ? 1 : 0.6 }),
  init(C) {
    const { THREE } = C, R = C.rng(44), c = new THREE.Color();
    // flyers: the first 10 stand around the hero spot, then a sunflower spiral spreads out over park, street and roofs
    for (let i = 0; i < NK; i++) {
      let x, z;
      if (i < 10) { const a = i * 2.4, r = i === 0 ? 0 : 3 + i * 1.3; x = H0[0] + Math.cos(a) * r; z = H0[1] + Math.sin(a) * r * 0.6; }
      else { const a = i * 2.39996, r = 2.1 * Math.sqrt(i); x = H0[0] + Math.cos(a) * r * 1.3; z = H0[1] + Math.sin(a) * r * 0.55 - Math.max(0, r - 40) * 0.6; }
      K.push([x, z, 0, 22 + R() * 45 + Math.min(40, Math.sqrt(i) * 0.25), 0.55 + R() * 0.35, R()]);
    }
    for (let i = 0; i < 10; i++) { K[i][3] = 13 + i * 1.6; K[i][4] = 0.5 + 0.03 * i; }
    const geo = (a, b) => merged(C, [
      [new THREE.BufferGeometry().setAttribute('position', new THREE.Float32BufferAttribute([0, 0.9, 0, -0.55, 0, 0, 0, 0, 0.02, 0, -1.2, 0, 0.55, 0, 0, 0, 0, 0.02], 3)).setIndex([0, 1, 2, 2, 1, 3, 0, 2, 4, 2, 3, 4]).toNonIndexed(), 0xffffff, {}],
    ]);
    const g = new THREE.BufferGeometry();
    const P = [0, 0.9, 0, -0.55, 0, 0, 0, 0, 0.03, -0.55, 0, 0, 0, -1.2, 0, 0, 0, 0.03, 0, -1.2, 0, 0.55, 0, 0, 0, 0, 0.03, 0.55, 0, 0, 0, 0.9, 0, 0, 0, 0.03];
    g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
    const col = []; for (let q = 0; q < 4; q++) for (let v = 0; v < 3; v++) { const w = q % 2 ? 1 : 0.0; col.push(w, w, w); }   // two-tone quarters
    g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.computeVertexNormals();
    // colour per instance = main colour; the alternate quarters are tinted by a second mesh layer → simpler: two meshes
    const mk = (sel) => { const gg = new THREE.BufferGeometry(); const p2 = []; for (let q = 0; q < 4; q++) if (q % 2 === sel) p2.push(...P.slice(q * 9, q * 9 + 9)); gg.setAttribute('position', new THREE.Float32BufferAttribute(p2, 3)); gg.computeVertexNormals(); return gg; };
    kites = [0, 1].map(sel => { const im = new THREE.InstancedMesh(mk(sel), new THREE.MeshLambertMaterial({ side: THREE.DoubleSide }), NK); im.frustumCulled = false; C.scene.add(im);
      for (let i = 0; i < NK; i++) im.setColorAt(i, c.setHex(PAL[i % PAL.length][sel])); return im; });
    tails = new THREE.InstancedMesh(new THREE.BoxGeometry(0.06, 1, 0.02).translate(0, -0.5, 0), new THREE.MeshLambertMaterial(), NK * 3); tails.frustumCulled = false; C.scene.add(tails);
    for (let i = 0; i < NK * 3; i++) tails.setColorAt(i, c.setHex(PAL[(Math.floor(i / 3) + 2) % PAL.length][i % 2]));
    lines = new THREE.LineSegments(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(new Float32Array(NK * 6), 3)),
      new THREE.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.55 }));
    lines.frustumCulled = false; C.scene.add(lines);
    kid = new THREE.Group();
    const b = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.2, 0.8, 8), new THREE.MeshStandardMaterial({ color: 0xff5a5f })); b.position.y = 0.6; kid.add(b);
    const h = new THREE.Mesh(new THREE.SphereGeometry(0.16, 10, 8), new THREE.MeshStandardMaterial({ color: 0xc68642 })); h.position.y = 1.15; kid.add(h);
    const a = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.04, 0.5, 5), new THREE.MeshStandardMaterial({ color: 0xff5a5f })); a.position.set(0.15, 0.95, -0.1); a.rotation.set(-0.6, 0, -0.8); kid.add(a);
    kid.position.set(H0[0], 0, H0[1]); C.scene.add(kid);
  },
  update(C, st) {
    const { THREE } = C, t = st.t, n = Math.min(NK, Math.round(N(st.d))), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s = new THREE.Vector3(1, 1, 1), Z = new THREE.Matrix4().makeScale(0, 0, 0);
    const p = [0, 0, 0], LP = lines.geometry.attributes.position.array, yaw = Math.atan2(-WZ, WX) + Math.PI / 2;
    for (let i = 0; i < NK; i++) {
      if (i >= n) { kites[0].setMatrixAt(i, Z); kites[1].setMatrixAt(i, Z); for (let j = 0; j < 3; j++) tails.setMatrixAt(i * 3 + j, Z); LP.fill(0, i * 6, i * 6 + 6); continue; }
      kitePos(i, t, p); const k = K[i], sc = i === 0 ? 1.0 : 1.3;
      q.setFromEuler(e.set(-0.5 + 0.1 * Math.sin(t * 1.3 + k[5] * 7), yaw + 0.25 * Math.sin(t * 0.9 + k[5] * 20), 0.15 * Math.sin(t * 1.7 + k[5] * 11), 'YXZ'));
      m4.compose(v.set(p[0], p[1], p[2]), q, s.setScalar(sc)); kites[0].setMatrixAt(i, m4); kites[1].setMatrixAt(i, m4);
      for (let j = 0; j < 3; j++) {
        m4.compose(v.set(p[0], p[1] - sc * (1.2 + j * 0.9), p[2]), q.setFromEuler(e.set(0, yaw, 0.35 * Math.sin(t * 3 + j + k[5] * 9))), s.set(sc, sc * 0.85, sc)); tails.setMatrixAt(i * 3 + j, m4);
      }
      LP[i * 6] = k[0]; LP[i * 6 + 1] = i === 0 ? 1.05 : 0.9; LP[i * 6 + 2] = k[1]; LP[i * 6 + 3] = p[0]; LP[i * 6 + 4] = p[1] - 0.2 * sc; LP[i * 6 + 5] = p[2];
    }
    kites[0].instanceMatrix.needsUpdate = kites[1].instanceMatrix.needsUpdate = tails.instanceMatrix.needsUpdate = true;
    lines.geometry.attributes.position.needsUpdate = true;
  },
});
