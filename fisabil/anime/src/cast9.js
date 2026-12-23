// Case 9 cast: al-Zahrawi, surgeon of Cordoba about a thousand years ago: wine-brown robe over an ivory tunic, teal sash, sand turban with a teal cap, a silver beard, a fine brass hook in his sash.
import * as THREE from 'three'; import { makeScholar } from './cast3.js'; import { T as toon, outline } from './cast.js';
export async function makeZahrawi() {
  const b = await makeScholar({ name: 'S', tops: [[0, '#3a0f14'], [.3, '#6a1f24'], [.7, '#8a2e2c'], [1, '#a03c34']], topShade: '#b07a72', sleeve: '#8a2e2c', robe: '#7c2826', mantle: '#5a1a1e', inner: '#2c0c10', tunic: '#f6e8cc', sash: '#1f8a88', knot: '#146a6c', gold: '#e8b04a', brow: ['#5a5258', '#9a9094', '#d8d0ce'], head: 1.16,
    turban: { cols: ['#f2dcb0', '#e6c48c', '#fbeed0'], band: '#1f8a88' }, beard: { len: .064, dark: ['#6a6064', '#a89ea0', '#dcd4d0'], grey: ['#9a9092', '#d8d0ce', '#fffaf4'] } });
  const hook = new THREE.Group(), m = toon('#e8b04a'), st = outline(new THREE.Mesh(new THREE.CylinderGeometry(.004, .004, .15, 10), m), .0016), ring = outline(new THREE.Mesh(new THREE.TorusGeometry(.012, .0036, 8, 20), m), .0014), tip = outline(new THREE.Mesh(new THREE.TorusGeometry(.011, .0034, 8, 16, Math.PI), m), .0014); ring.position.y = -.087; tip.position.set(.011, .075, 0); hook.add(st, ring, tip); hook.position.set(-.07, .12, -.165); hook.rotation.z = .16; b.skirt.add(hook);
  return b;
}
