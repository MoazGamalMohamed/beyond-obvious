// A real magnifier for the 3D rooms: square frame, glass, wooden handle; and a grip that puts the handle through the closed fist (from the little finger towards the index finger), so nothing floats beside a hand.
import * as THREE from 'three';
import { box } from './horn.js';
import { T as toon } from './cast.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z);
// origin = the place in the middle of the handle where the fist closes; the frame is above it
export function lens3(o = {}) {
  const { w = .1, brass = '#e8b03c', wood = '#9a5a30' } = o, g = new THREE.Group(), B = toon(brass), W = toon(wood), y0 = .1 + w, b = .022;
  g.add(box(.03, .17, .03, W, 0, -.005, 0, .005)); g.add(box(.02, .03, .02, B, 0, .09, 0, .004));
  for (const s of [-1, 1]) { g.add(box(b, 2 * w + b, .026, B, s * w, y0, 0, .005)); g.add(box(2 * w + b, b, .026, B, 0, y0 + s * w, 0, .005)); }
  const gl = new THREE.Mesh(new THREE.PlaneGeometry(2 * w, 2 * w), new THREE.MeshBasicMaterial({ color: '#d8f4f0', transparent: true, opacity: .16, side: THREE.DoubleSide, depthWrite: false })); gl.position.set(0, y0, 0); g.add(gl);
  const sh = new THREE.Mesh(new THREE.PlaneGeometry(.022, w * 1.1), new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: .5, side: THREE.DoubleSide, depthWrite: false })); sh.position.set(-w * .45, y0 + w * .2, .004); sh.rotation.z = -.6; g.add(sh);
  return g;
}
// puts a thing into the closed hand of a 3D person: its long axis (y) follows the fist, its front turns to `face`. o.up 1/-1 which way it sticks out, o.at shifts it along the handle
export function grip3(k, o, ch, side, o1 = {}) {
  const { face = [0, 0, 1], at = 0, up = 1, sc = 1, tilt = 0 } = o1, P = n => { const b = ch.raw(side + n); b.updateWorldMatrix(true, false); return b.getWorldPosition(V(0, 0, 0)); };
  k.E?.LIFE?.held.add(ch.name + side);
  // the wrist turns until the thumb side is up (as far as a wrist can), so the thing stands upright
  { const { turn = 1.5, aim = [0, 1, 0] } = o1, h = ch.raw(side + 'Hand'), F = P('MiddleProximal').sub(P('Hand')).normalize(), a = P('IndexProximal').sub(P('LittleProximal')), u = V(...aim); a.addScaledVector(F, -a.dot(F)).normalize(); u.addScaledVector(F, -u.dot(F)); if (u.length() > .15) { u.normalize(); let q = Math.atan2(V(0, 0, 0).crossVectors(a, u).dot(F), a.dot(u)); q = Math.max(-turn, Math.min(turn, q)); const w = new THREE.Quaternion().setFromAxisAngle(F, q), p = h.parent.getWorldQuaternion(new THREE.Quaternion()); h.quaternion.premultiply(p.clone().invert().multiply(w).multiply(p)); h.updateMatrixWorld(true); } }
  const a = P('IndexProximal'), z = P('LittleProximal'), c = V(0, 0, 0); for (const f of ['Index', 'Little']) for (const j of ['Proximal', 'Intermediate', 'Distal']) c.add(P(f + j)); c.multiplyScalar(1 / 6);
  const Y = a.sub(z).normalize().multiplyScalar(up); if (tilt) Y.lerp(V(0, 1, 0), tilt).normalize(); const Z = V(...face); Z.addScaledVector(Y, -Z.dot(Y)).normalize(); const X = V(0, 0, 0).crossVectors(Y, Z);
  const S = k.S(); if (o.parent !== S) S.add(o); o.visible = true; o.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(X, Y, Z)); o.position.copy(c).addScaledVector(Y, at); o.scale.setScalar(sc);
}
