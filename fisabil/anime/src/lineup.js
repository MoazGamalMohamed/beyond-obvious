import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { VRMLoaderPlugin, VRMUtils } from '@pixiv/three-vrm';
window.lineup = async (files, opt={})=>{
  const W=1600,H=760;
  const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true}); r.setSize(W,H); r.outputColorSpace=THREE.SRGBColorSpace; document.body.appendChild(r.domElement);
  const s=new THREE.Scene(); s.background=new THREE.Color('#6fc7d8');
  const c=new THREE.PerspectiveCamera(22,W/H,.1,50);
  const L=new THREE.DirectionalLight(0xffffff,3); L.position.set(1,2,3); s.add(L); s.add(new THREE.AmbientLight(0xffffff,1.2));
  const l=new GLTFLoader(); l.register(p=>new VRMLoaderPlugin(p));
  let i=0; const n=files.length;
  for(const f of files){ const g=await l.loadAsync('/vrm/'+f); const v=g.userData.vrm; VRMUtils.rotateVRM0(v); v.scene.position.x=(i-(n-1)/2)*(opt.dx||.72); s.add(v.scene);
    const hb=v.humanoid; hb.getNormalizedBoneNode('leftUpperArm').rotation.z=-1.2*(v.meta.metaVersion==='0'?1:-1)*1; hb.getNormalizedBoneNode('rightUpperArm').rotation.z=1.2; v.update(.016); i++; }
  c.position.set(0,opt.y||.95,opt.z||7.2); c.lookAt(0,opt.ty||.85,0);
  const t=performance.now(); r.render(s,c); r.getContext().finish(); const dt=performance.now()-t; const t2=performance.now(); r.render(s,c); r.getContext().finish(); r.domElement.toDataURL('image/jpeg');
  return [dt,performance.now()-t2];
};
