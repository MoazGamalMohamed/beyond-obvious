// app.js : three things that exist once per film: the instrument of Geiger & Marsden 1913, built after Fig. 1 of the paper. Lengths in cm; beam along -x; foil at the origin.
import { THREE, mat, mesh, cyl, group, lathe, room, glowSprite, TAU, clamp, ease } from './core.js';
export function instrument() {
  const S = new THREE.Scene(); S.environment = room(); S.environmentIntensity = .38;
  const brass = mat('#c99a4a', .28, 1), dark = mat('#3a3f47', .42, .9), lead = mat('#77808c', .62, .75), steel = mat('#c3ccd6', .2, 1), black = mat('#15181d', .5, .4), glass = mat('#dff2ff', .05, 0, { transparent: true, opacity: .22, depthWrite: false, side: THREE.DoubleSide }), gold = mat('#ffcf4f', .18, 1, { side: THREE.DoubleSide, emissive: '#5a3a00', emissiveIntensity: .35 }), silver = mat('#eef3f8', .12, 1, { side: THREE.DoubleSide, emissive: '#39424c', emissiveIntensity: .35 }), zns = new THREE.MeshPhysicalMaterial({ color: '#dff5d8', roughness: .8, emissive: '#3cff8a', emissiveIntensity: .1, side: THREE.DoubleSide });
  const P = {};
  // table
  const top = mesh(new THREE.BoxGeometry(70, 1.2, 44), mat('#3d2415', .55, 0, { clearcoat: .35, clearcoatRoughness: .4 }), [0, -11.2, 0]); S.add(top);
  // rotating part: box B, screen S, microscope M, platform A, cone C (turns about the vertical axis through the foil)
  const rot = new THREE.Group(); S.add(rot); P.rot = rot; const RB = 4.3, hB = 3.1;
  const wall = new THREE.CylinderGeometry(RB, RB, 2 * hB, 96, 1, true, Math.PI * .5, Math.PI), wallI = new THREE.CylinderGeometry(RB - .28, RB - .28, 2 * hB, 96, 1, true, Math.PI * .5, Math.PI);      // the far half (z < 0): the near half is cut away
  const bm = mat('#b58a43', .33, 1, { side: THREE.DoubleSide }), bi = mat('#6d5631', .6, .7, { side: THREE.DoubleSide }); P.box = group(mesh(wall, bm), mesh(wallI, bi));
  for (const s of [-1, 1]) P.box.add(mesh(new THREE.BoxGeometry(.28, 2 * hB, .03), brass, [s * (RB - .14), 0, 0]));
  const ringS = new THREE.RingGeometry(1.15, RB, 96, 1); P.box.add(mesh(ringS, bi, [0, -hB, 0], [-Math.PI / 2, 0, 0])); rot.add(P.box);
  P.boxN = group(mesh(new THREE.CylinderGeometry(RB, RB, 2 * hB, 96, 1, true, -Math.PI * .5, Math.PI), bm)); rot.add(P.boxN); P.boxN.visible = false;
  P.lid = group(cyl(RB + .55, .34, glass, [0, hB + .2, 0], [0, 0, 0], 96), mesh(new THREE.TorusGeometry(RB + .25, .16, 16, 96), brass, [0, hB + .02, 0], [Math.PI / 2, 0, 0])); rot.add(P.lid);
  P.scope = new THREE.Group(); const sc = P.scope; for (const [r, x0, x1, m] of [[.42, 1.95, 3.3, steel], [.62, 3.3, 7.6, brass], [.74, 7.6, 9.9, brass], [.5, 9.9, 10.9, black], [.66, 10.9, 11.25, black]]) sc.add(cyl(r, x1 - x0, m, [-(x0 + x1) / 2, 0, 0], [0, 0, Math.PI / 2]));
  sc.add(cyl(.95, .9, dark, [-RB, 0, 0], [0, 0, Math.PI / 2]), mesh(new THREE.TorusGeometry(.76, .07, 12, 48), steel, [-7.6, 0, 0], [0, Math.PI / 2, 0]), mesh(new THREE.TorusGeometry(.76, .07, 12, 48), steel, [-9.7, 0, 0], [0, Math.PI / 2, 0])); rot.add(sc);
  P.screen = group(mesh(new THREE.CircleGeometry(.5, 48), zns, [-1.6, 0, 0], [0, Math.PI / 2, 0], false), cyl(.52, .3, black, [-1.78, 0, 0], [0, 0, Math.PI / 2])); rot.add(P.screen); P.zns = zns;
  P.flash = glowSprite('#7dffb0', 1.6, 0); P.flash.position.set(-1.55, 0, 0); rot.add(P.flash);
  const plat = P.plat = new THREE.Group(); plat.add(cyl(7.1, .55, brass, [0, -hB - .35, 0], [0, 0, 0], 128)); const tk = []; for (let d = 0; d < 360; d += 5) { const a = d * Math.PI / 180, l = d % 30 ? (d % 15 ? .28 : .45) : .75, m = mesh(new THREE.BoxGeometry(l, .03, .05), black, [Math.cos(a) * (6.95 - l / 2), -hB - .06, Math.sin(a) * (6.95 - l / 2)], [0, -a, 0], false); tk.push(m); } plat.add(...tk); rot.add(plat);
  P.cone = lathe([[1.1, -3.45], [1.95, -3.45], [1.35, -7.2], [1.1, -7.2]], steel); rot.add(P.cone);
  // fixed part: tube T with foil F, lead block with diaphragm D and source R, base L
  const fix = P.fix = new THREE.Group(); S.add(fix); P.base = group(lathe([[2.05, -3.9], [2.45, -3.9], [1.95, -8.6], [5.2, -8.6], [5.2, -9.5], [0, -9.5], [0, -8.8], [1.55, -8.8]], dark)); for (const a of [.5, 2.6, 4.7]) P.base.add(cyl(.5, 1.1, steel, [Math.cos(a) * 3.9, -10.1, Math.sin(a) * 3.9], [0, 0, 0], 32, .5)); P.base.children.slice(1).forEach(c => c.geometry = new THREE.CylinderGeometry(.55, .12, 1.1, 32)); fix.add(P.base);
  P.tube = group(cyl(.3, 7.4, steel, [0, -4.9, 0])); fix.add(P.tube); const pipe = new THREE.CatmullRomCurve3([[0, -8.4, 0], [0, -9.1, 0], [.9, -9.3, 1.2], [5.5, -9.2, 5], [14, -9.4, 9]].map(p => new THREE.Vector3(...p))); P.tube.add(mesh(new THREE.TubeGeometry(pipe, 60, .26, 16), steel));
  const frame = new THREE.Group(); frame.add(mesh(new THREE.TorusGeometry(.62, .06, 12, 48), steel, [0, 0, 0], [0, Math.PI / 2, 0]), cyl(.06, .7, steel, [0, -.95, 0])); P.frame = frame; fix.add(frame);
  P.foil = mesh(new THREE.CircleGeometry(.6, 48), gold, [0, 0, 0], [0, Math.PI / 2, 0]); P.foilAg = mesh(new THREE.CircleGeometry(.6, 48), silver, [0, 0, 0], [0, Math.PI / 2, 0]); fix.add(P.foil, P.foilAg); P.foilAg.visible = false;
  // lead block: body with a hole; near side cut so that the source can be seen
  const B = P.lead = new THREE.Group(), box = (a, b, c, d, e, f) => B.add(mesh(new THREE.BoxGeometry(b - a, d - c, f - e), lead, [(a + b) / 2, (c + d) / 2, (e + f) / 2]));
  box(1.95, 3.35, .16, 1.15, -.75, .0); box(1.95, 3.35, -1.15, -.16, -.75, .0); box(1.95, 3.35, -.16, .16, -.75, -.16); box(2.75, 3.35, -.16, .16, -.16, 0);
  P.leadN = group(mesh(new THREE.BoxGeometry(1.4, .99, .75), lead, [2.65, .655, .375]), mesh(new THREE.BoxGeometry(1.4, .99, .75), lead, [2.65, -.655, .375]), mesh(new THREE.BoxGeometry(1.4, .32, .59), lead, [2.65, 0, .455])); B.add(P.leadN); P.leadN.visible = false; B.add(cyl(.12, 2.1, steel, [2.6, -2.15, -.3])); fix.add(B);
  P.src = group(cyl(.07, .95, mat('#e8fff6', .05, 0, { transparent: true, opacity: .55, emissive: '#62ffb5', emissiveIntensity: .7 }), [2.5, 0, 0])); P.srcG = glowSprite('#5dffb4', 1.5, .8); P.srcG.position.set(2.5, 0, .1); P.src.add(P.srcG); fix.add(P.src);
  // lamps
  const key = P.key = new THREE.SpotLight('#ffdcae', 1500, 90, .62, .7, 1.7); key.position.set(-9, 20, 19); key.castShadow = true; key.shadow.mapSize.set(1024, 1024); key.shadow.bias = -.0006; key.shadow.normalBias = .03; S.add(key, key.target);
  const rim = P.rim = new THREE.SpotLight('#8fb4e8', 420, 90, .8, .8, 1.7); rim.position.set(18, 12, -18); S.add(rim, rim.target); P.S = S;
  P.turn = d => { rot.rotation.y = d * Math.PI / 180; };                                    // d = angle of deflexion seen by the microscope, 0 = straight on, 150 = nearly back at the source
  P.dark = k => { key.intensity = 1500 * (1 - k * .9); rim.intensity = 420 * (1 - k * .5); S.environmentIntensity = .38 * (1 - k * .75); };
  return P;
}
