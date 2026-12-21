// FS-V «لو شفت تحت الأرض أعمق كل يوم؟» — x-ray eyes: today you see 1 m under the street, and twice as deep every day.
// The city is cut open along the edge of the street (everything south of z = 11 is clipped away) and we look at the cut.
// Depth seen D = 2^d m. Facts:
//   street pipes and cables lie ~0.5-2 m deep; most metro tunnels run ~10-30 m deep;
//   Arsenalna (Kyiv metro) is the deepest metro station, ~105.5 m (Guinness / Kyiv Metro);
//   Burj Khalifa is 828 m tall (CTBUH);
//   Mponeng gold mine (South Africa), the deepest mine, reaches ~4 km below the surface;
//   Kola Superdeep Borehole (Russia, 1989) reached 12,262 m, the deepest hole ever dug (Guinness);
//   continental crust is ~35 km thick on average (USGS); below it the hot mantle starts (the Moho).
// Stage checks (D at stage start): d0 1 m pipes; d5 32 m > tunnel at 20 m; d7 128 m > 105.5 m; d10 1,024 m > 828 m;
//   d12 4,096 m > 4,000 m; d13.6 12,417 m > 12,262 m; d15.15 36.4 km > 35 km.
import { makeEpisode, AR, clamp } from './story.js';
import { SHOTS } from './shots.js';

const FZ = 10.9;                                        // the cut face (z) — the renderer clips everything at z > 11
const DEP = d => Math.pow(2, d);
let feat = [], train, clipP, mask, scan;
const MARKS = [[0.5, 'مواسير وكابلات'], [23, 'نفق المترو'], [105.5, 'أعمق محطة مترو'], [828, 'طول برج خليفة'],
  [4000, 'أعمق منجم'], [12262, 'أعمق حفرة'], [35000, 'آخر قشرة الأرض']];
const depTxt = D => D < 1000 ? AR(Math.round(D)) + ' متر' : AR((D / 1000).toFixed(D < 10000 ? 1 : 0)).replace('.', '٫') + ' كيلو';
function view(d, t) {                                   // frame the cut from the street level down to D
  const D = DEP(d), H = D * 1.2 + 6, dist = H / 0.93, cy = -D * 0.6 + 2;
  const p = [dist * 0.16 + Math.sin(t * 0.25) * dist * 0.03, cy + dist * 0.06, 11 + dist];
  return { p, p2: p, look: [0, cy, 0], fov: 50 };
}
export default makeEpisode({
  title: 'لو شفت تحت الأرض أعمق كل يوم؟',
  hook: 'ده اللي تحت رجليك… بعد ١٥ يوم!',
  end: 15.3, hookShot: 'AER_MID', sound: 'rumble', reveal: 26.0,
  shots: SHOTS,
  stages: [
    [4.3, 8.0, '', 0, 0, 'النهارده: شايف متر تحت الشارع.', 'مواسير مية وغاز وكابلات'],
    [8.0, 11.5, '', 0, 5, 'كل يوم بتشوف الضعف.', ''],
    [11.5, 15.0, '', 5, 6.6, 'ده نفق المترو!', 'أغلب أنفاق المترو على عمق ١٠ لـ٣٠ متر'],
    [15.0, 18.5, '', 7, 9, 'أعمق محطة مترو في الدنيا!', 'أرسينالنا في كييف: حوالي ١٠٥ متر'],
    [18.5, 22.0, '', 10, 11.5, 'أعمق من طول برج خليفة!', 'البرج ٨٢٨ متر… حطيناه مقلوب'],
    [22.0, 26.0, '', 12, 13, 'أعمق منجم دهب في الدنيا!', 'منجم مبونينج: حوالي ٤ كيلو'],
    [26.0, 30.0, '', 13.6, 14.4, 'أعمق حفرة عملها الإنسان!', 'بئر كولا في روسيا: ١٢ كيلو و٢٦٢ متر'],
    [30.0, 38.0, '', 15.15, 15.3, 'وصلنا لآخر قشرة الأرض!', 'تحتها الوشاح السخن'],
  ],
  num: d => depTxt(DEP(d)),
  lbl: 'شايف تحت الأرض لعمق',
  stats: d => { const D = DEP(d), m = MARKS.filter(x => D >= x[0]).pop(); return m ? ['أعمق من: ' + m[1]] : []; },
  ask: 'نفسك تشوف إيه تحت الأرض؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: (d, t) => ({ shot: view(d, t), k: 0, people: 1 }),
  init(C) {
    const { THREE } = C;
    clipP = new THREE.Plane(new THREE.Vector3(0, 0, -1), 11); C.renderer.clippingPlanes = [clipP];
    const box = (x0, x1, y0, y1, col, o = {}) => {
      const m = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshLambertMaterial({ color: col, emissive: col, emissiveIntensity: o.e ?? 0.35, fog: false, transparent: !!o.op, opacity: o.op ?? 1, depthWrite: !o.op }));
      const z0 = o.z0 ?? -600, z1 = o.z1 ?? FZ;
      m.scale.set(x1 - x0, y1 - y0, z1 - z0); m.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); if (o.ro) m.renderOrder = o.ro; C.scene.add(m); return m;
    };
    const W = 60000;
    // geology: topsoil, clay, wet sand (groundwater), layered sedimentary rock, granite crust, mantle
    box(-W, W, -2, -0.03, 0x6b4a2f); box(-W, W, -40, -2, 0xb08a5a); box(-W, W, -300, -40, 0x8fa7b8);
    const sed = [0xc9a26b, 0xa7835a, 0xd8b98a, 0x8e6e4f, 0xbf9a74];
    for (let i = 0, y = -300; y > -3000; i++) { const h = 180 + (i * 137) % 260; box(-W, W, Math.max(-3000, y - h), y, sed[i % 5]); y -= h; }
    box(-W, W, -10000, -3000, 0x9b8a92); box(-W, W, -20000, -10000, 0xa07f86); box(-W, W, -35000, -20000, 0xa8665a, { e: 0.5 }); box(-W, W, -60000, -35000, 0xff7a2a, { e: 0.9 });
    // features drawn just in front of the face (still inside the clip)
    const disk = (x, y, r, col) => { const m = new THREE.Mesh(new THREE.CircleGeometry(r, 32), new THREE.MeshBasicMaterial({ color: col, fog: false, depthTest: false })); m.position.set(x, y, FZ + 0.03); C.scene.add(m); return m; };
    disk(-3, -0.8, 0.25, 0x2f8cff); disk(-3, -0.8, 0.18, 0x0b2a55);            // water main
    disk(0.8, -0.6, 0.15, 0xffd23a); disk(0.8, -0.6, 0.1, 0x5a4400);           // gas
    for (const [x, c] of [[2.6, 0xff7a1a], [2.85, 0x34d16b], [3.1, 0xff7a1a], [2.72, 0x2fa8ff], [2.98, 0xff3a6a]]) disk(x, -0.5 - (x * 7 % 2) * 0.1, 0.07, c); // cables
    disk(-0.5, -1.6, 0.55, 0x7a5a3a); disk(-0.5, -1.6, 0.45, 0x2a1d12);         // sewer
    // metro tunnel along the street, with a train running through it
    const tun = [];
    tun.push(new THREE.Mesh(new THREE.PlaneGeometry(4000, 6.4), new THREE.MeshBasicMaterial({ color: 0x9aa3ad, fog: false, depthTest: false })));
    tun.push(new THREE.Mesh(new THREE.PlaneGeometry(4000, 5.6), new THREE.MeshBasicMaterial({ color: 0x23272e, fog: false, depthTest: false })));
    tun.forEach((m, i) => { m.position.set(0, -20, FZ + 0.02 + i * 0.01); C.scene.add(m); });
    train = new THREE.Group();
    for (let i = 0; i < 6; i++) {
      const car = new THREE.Mesh(new THREE.PlaneGeometry(18.5, 3.4), new THREE.MeshBasicMaterial({ color: i % 2 ? 0xffd23a : 0xff9f1a, fog: false, depthTest: false })); car.position.set(i * 19.5, 0, 0); train.add(car);
      for (let k = 0; k < 5; k++) { const w = new THREE.Mesh(new THREE.PlaneGeometry(1.8, 1.1), new THREE.MeshBasicMaterial({ color: 0xdff4ff, fog: false, depthTest: false })); w.position.set(i * 19.5 - 7 + k * 3.5, 0.5, 0.01); train.add(w); }
    }
    train.position.set(0, -20.6, FZ + 0.05); C.scene.add(train);
    // Arsenalna-style deepest station: a lit hall at ~105 m with a long escalator up to the street
    const hall = new THREE.Mesh(new THREE.PlaneGeometry(90, 10), new THREE.MeshBasicMaterial({ color: 0xfff1c4, fog: false, depthTest: false })); hall.position.set(50, -100.5, FZ + 0.03); C.scene.add(hall);
    const esc = new THREE.Mesh(new THREE.PlaneGeometry(1, 3), new THREE.MeshBasicMaterial({ color: 0xffe08a, fog: false, depthTest: false }));
    const a = new THREE.Vector2(-40, -1), b = new THREE.Vector2(6, -98), L = a.distanceTo(b);
    esc.scale.set(L, 1, 1); esc.position.set((a.x + b.x) / 2, (a.y + b.y) / 2, FZ + 0.03); esc.rotation.z = Math.atan2(b.y - a.y, b.x - a.x); C.scene.add(esc);
    // Burj Khalifa, 828 m, hung upside down as a ruler
    const bk = new THREE.Shape(); bk.moveTo(-30, 0); bk.lineTo(30, 0); bk.lineTo(14, -250); bk.lineTo(8, -500); bk.lineTo(3, -650); bk.lineTo(0.6, -828); bk.lineTo(-0.6, -828); bk.lineTo(-3, -650); bk.lineTo(-8, -500); bk.lineTo(-14, -250); bk.closePath();
    const bkm = new THREE.Mesh(new THREE.ShapeGeometry(bk), new THREE.MeshBasicMaterial({ color: 0xeaf6ff, fog: false, transparent: true, opacity: 0.85, depthWrite: false, depthTest: false }));
    bkm.position.set(-180, -2, FZ + 0.04); bkm.renderOrder = 5; C.scene.add(bkm);
    // widths of thin things grow with the view so they stay visible (min real width)
    const thin = (x, y0, y1, w, col) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: col, fog: false, depthTest: false })); m.position.set(x, (y0 + y1) / 2, FZ + 0.05); m.scale.set(w, y1 - y0, 1); feat.push([m, w]); C.scene.add(m); return m; };
    // Mponeng gold mine: shafts + levels to ~4 km, gold veins
    thin(600, -4000, 0, 8, 0xffe14a); thin(640, -2400, 0, 8, 0xffe14a);
    for (let y = -1500; y >= -4000; y -= 500) { const h = new THREE.Mesh(new THREE.PlaneGeometry(220, 1), new THREE.MeshBasicMaterial({ color: 0xffe14a, fog: false, depthTest: false })); h.position.set(700, y, FZ + 0.05); feat.push([h, 'h', 6]); C.scene.add(h); }
    // Kola borehole: 23 cm wide, 12,262 m deep
    thin(-1600, -12262, 0, 0.23, 0xff2d55);
    C.scene.traverse(o => { if (o.isMesh && o.material && o.material.depthTest === false && !o.renderOrder) o.renderOrder = 10; });
    tun.forEach((m, i) => m.renderOrder = 8 + i); train.children.forEach((m, i) => m.renderOrder = 11 + (i % 6 ? 1 : 0));
    // what you can't see yet: dark below the depth D, with a glowing scan line at D
    mask = new THREE.Mesh(new THREE.PlaneGeometry(200000, 1), new THREE.MeshBasicMaterial({ color: 0x0d1424, fog: false, transparent: true, opacity: 0.93, depthTest: false }));
    mask.renderOrder = 50; C.scene.add(mask);
    scan = new THREE.Mesh(new THREE.PlaneGeometry(200000, 1), new THREE.MeshBasicMaterial({ color: 0x46f0ff, fog: false, depthTest: false }));
    scan.renderOrder = 51; C.scene.add(scan);
    C.camera.near = 0.05;
  },
  update(C, st) {
    const { THREE } = C, D = DEP(st.d), dist = (D * 1.2 + 6) / 0.93, px = Math.max(0.0001, D / 1500);
    C.camera.near = Math.max(0.05, dist * 0.01); C.camera.far = dist * 4 + 3000; C.camera.updateProjectionMatrix();
    C.scene.fog.near = 1e6; C.scene.fog.far = 2e6;
    for (const [m, w, hw] of feat) { if (w === 'h') m.scale.y = Math.max(1, px * hw); else m.scale.x = Math.max(w, px * 4); }
    mask.scale.y = 80000; mask.position.set(0, -D - 40000, FZ + 0.06);
    scan.scale.y = Math.max(0.04, px * 3); scan.position.set(0, -D, FZ + 0.07);
    train.position.x = -140 + ((st.t * 30) % 280);
    C.renderer.clippingPlanes = [clipP];
  },
});
