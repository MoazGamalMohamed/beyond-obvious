import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
export { THREE, RoundedBoxGeometry };
export const W = 1920, H = 1080, PI = Math.PI, TAU = PI * 2;
export const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, u) => a + (b - a) * u;
export const ss = (a, b, x) => { const u = cl((x - a) / (b - a || 1e-6)); return u * u * (3 - 2 * u); };
export const lin = (a, b, x) => cl((x - a) / (b - a || 1e-6));
export const io = u => { u = cl(u); return u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; }, out = (u, p = 3) => 1 - Math.pow(1 - cl(u), p);
export const back = (u, s = 1.9) => { u = cl(u); return 1 + (s + 1) * Math.pow(u - 1, 3) + s * Math.pow(u - 1, 2); };
export const elas = (u, f = 3) => { u = cl(u); return u === 0 ? 0 : u === 1 ? 1 : 1 - Math.pow(2, -9 * u) * Math.cos(u * TAU * f * .75); };
export const bump = (a, b, x) => { const u = lin(a, b, x); return Math.sin(u * PI); };
export const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), C = c => new THREE.Color(c);
export const rng = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
// smooth 1-D noise (pure function of x) for breathing, hand-held camera, looks
const h1 = n => { const s = Math.sin(n * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s); };
export const n1 = (x, k = 0) => { x += k * 57.3; const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return lerp(h1(i), h1(i + 1), u) * 2 - 1; };
const h3 = (x, y, z) => { const s = Math.sin(x * 127.1 + y * 311.7 + z * 74.7) * 43758.5453; return s - Math.floor(s); };
export const n3 = (x, y, z) => {
  const i = Math.floor(x), j = Math.floor(y), k = Math.floor(z), q = f => f * f * (3 - 2 * f), a = q(x - i), b = q(y - j), c = q(z - k);
  const L = (d, e) => lerp(h3(i, j + d, k + e), h3(i + 1, j + d, k + e), a); return lerp(lerp(L(0, 0), L(1, 0), b), lerp(L(0, 1), L(1, 1), b), c) * 2 - 1;
};
export const mesh = (g, m, p, o = {}) => { const x = new THREE.Mesh(g, m); if (p) x.position.set(...p); x.castShadow = o.cast !== false; x.receiveShadow = o.rec !== false; if (o.s) x.scale.set(...o.s); if (o.r) x.rotation.set(...o.r); if (o.to) o.to.add(x); return x; };
export const phys = (c, o = {}) => new THREE.MeshPhysicalMaterial({ color: c, roughness: .38, metalness: 0, clearcoat: .6, clearcoatRoughness: .25, ...o });
export const glow = (c, k = 1, o = {}) => { const m = new THREE.MeshBasicMaterial({ transparent: true, ...o }); m.color.copy(C(c)).multiplyScalar(k); return m; };
export const ADD = { blending: THREE.AdditiveBlending, depthWrite: false, transparent: true };

// ---------- renderer + film post ----------
const FSV = 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
const quadS = new THREE.Scene(), quadC = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); quad.frustumCulled = false; quadS.add(quad);
const sm = (f, u) => new THREE.ShaderMaterial({ vertexShader: FSV, fragmentShader: 'varying vec2 u;' + f, uniforms: u, depthTest: false, depthWrite: false });
export class Film {
  constructor(sc = 1) {
    const r = this.r = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
    this.w = W * sc | 0; this.h = H * sc | 0; r.setPixelRatio(1); r.setSize(this.w, this.h, false); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; r.toneMapping = THREE.NoToneMapping; r.outputColorSpace = THREE.LinearSRGBColorSpace; r.info.autoReset = true;
    const T = { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter };
    this.main = new THREE.WebGLRenderTarget(this.w, this.h, { ...T, samples: 4 }); this.d = []; this.up = [];
    for (let i = 1; i <= 6; i++) { const a = [Math.max(2, this.w >> i), Math.max(2, this.h >> i)]; this.d.push(new THREE.WebGLRenderTarget(...a, { ...T, depthBuffer: false })); this.up.push(new THREE.WebGLRenderTarget(...a, { ...T, depthBuffer: false })); }
    this.mD = sm(`uniform sampler2D t;uniform vec2 p;uniform float first,th;vec3 s(vec2 o){vec3 c=min(texture2D(t,u+o*p).rgb,vec3(24.));if(first>.5){float l=max(c.r,max(c.g,c.b));c*=smoothstep(th,th+.9,l);}return c;}
      void main(){vec3 c=s(vec2(0.))*.25+(s(vec2(1.,1.))+s(vec2(-1.,1.))+s(vec2(1.,-1.))+s(vec2(-1.,-1.)))*.125+(s(vec2(2.,0.))+s(vec2(-2.,0.))+s(vec2(0.,2.))+s(vec2(0.,-2.)))*.0625;gl_FragColor=vec4(c,1.);}`, { t: { value: null }, p: { value: new THREE.Vector2() }, first: { value: 0 }, th: { value: .9 } });
    this.mU = sm(`uniform sampler2D a,b;uniform vec2 p;uniform float k;void main(){vec3 c=vec3(0.);for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){float w=(2.-abs(float(i)))*(2.-abs(float(j)))/16.;c+=w*texture2D(b,u+vec2(i,j)*p).rgb;}gl_FragColor=vec4(texture2D(a,u).rgb+c*k,1.);}`, { a: { value: null }, b: { value: null }, p: { value: new THREE.Vector2() }, k: { value: 1 } });
    this.mF = sm(`uniform sampler2D t,b;uniform float bl,ex,vg,gr,sd,ca,fl,sat;uniform vec3 fc,tl,th;
      vec3 aces(vec3 x){mat3 a=mat3(.59719,.076,.0284,.35458,.90834,.13383,.04823,.01566,.83777),b=mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602);x=a*x;x=(x*(x+.0245786)-.000090537)/(x*(.983729*x+.432951)+.238081);return clamp(b*x,0.,1.);}
      float h(vec2 q){return fract(sin(dot(q,vec2(12.9898,78.233))+sd)*43758.5453);}
      void main(){vec2 d=u-.5;vec3 c;if(ca>0.){c=vec3(texture2D(t,u+d*ca).r,texture2D(t,u).g,texture2D(t,u-d*ca).b);}else c=texture2D(t,u).rgb;
      c+=texture2D(b,u).rgb*bl;c*=ex;float r=dot(d*vec2(1.25,1.),d*vec2(1.25,1.));c*=1.-vg*smoothstep(.12,.75,r);c+=fc*fl;c=aces(c*.92);
      float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,sat);c*=mix(tl,th,smoothstep(0.,.8,l));c=pow(max(c,0.),vec3(1./2.2));c+=(h(gl_FragCoord.xy)-.5)*gr;gl_FragColor=vec4(c,1.);}`,
      { t: { value: null }, b: { value: null }, bl: { value: .5 }, ex: { value: 1 }, vg: { value: .5 }, gr: { value: .018 }, sd: { value: 0 }, ca: { value: 0 }, fl: { value: 0 }, sat: { value: 1.08 }, fc: { value: new THREE.Color(1, .97, .9) }, tl: { value: new THREE.Color(.94, 1, 1.05) }, th: { value: new THREE.Color(1.03, 1, .96) } });
  }
  pass(m, rt) { quad.material = m; this.r.setRenderTarget(rt); this.r.render(quadS, quadC); }
  render(scene, cam, o = {}) {
    const r = this.r; cam.aspect = W / H; cam.updateProjectionMatrix(); r.setRenderTarget(this.main); r.setClearColor(o.bg ?? 0x05070c, 1); r.clear(); r.render(scene, cam);
    let src = this.main; const D = this.mD.uniforms, U = this.mU.uniforms, F = this.mF.uniforms; D.th.value = o.th ?? 1;
    this.d.forEach((t, i) => { D.t.value = src.texture; D.p.value.set(1 / src.width, 1 / src.height); D.first.value = i ? 0 : 1; this.pass(this.mD, t); src = t; });
    let prev = this.d[5]; for (let i = 4; i >= 0; i--) { U.a.value = this.d[i].texture; U.b.value = prev.texture; U.p.value.set(1 / prev.width, 1 / prev.height); U.k.value = o.spread ?? .82; this.pass(this.mU, this.up[i]); prev = this.up[i]; }
    F.t.value = this.main.texture; F.b.value = prev.texture; F.bl.value = o.bloom ?? .22; F.ex.value = o.ex ?? 1; F.vg.value = o.vg ?? .55; F.gr.value = o.gr ?? .02; F.sd.value = (o.seed ?? 0) % 97 * 1.37; F.ca.value = o.ca ?? .0012; F.fl.value = o.flash ?? 0; F.sat.value = o.sat ?? 1.1;
    this.pass(this.mF, null); return r.domElement;
  }
  env(k = 1, tint = [0x9fd8ff, 0xffd9a0], base = 0x0b1620) {          // studio light boxes for reflections
    const s = new THREE.Scene(); s.background = C(base); const b = (c, i, p, w, h) => { const m = new THREE.MeshBasicMaterial({ side: THREE.DoubleSide }); m.color.copy(C(c)).multiplyScalar(i); const x = new THREE.Mesh(new THREE.PlaneGeometry(w, h), m); x.position.set(...p); x.lookAt(0, 0, 0); s.add(x); };
    b(0xffffff, 9 * k, [0, 9, 2], 9, 5); b(tint[0], 6 * k, [-9, 2.5, 3], 3.2, 8); b(tint[1], 6 * k, [9, 2, 2], 3, 7); b(0xffffff, 3 * k, [2, 3, 10], 6, 1.6); b(tint[0], 1.6 * k, [0, -7, 0], 14, 14); b(tint[1], 3 * k, [0, 2, -10], 12, 1.2);
    const g = new THREE.PMREMGenerator(this.r), t = g.fromScene(s, .03).texture; g.dispose(); return t;
  }
}
export const cam = (f = 35) => new THREE.PerspectiveCamera(f, W / H, .05, 400);
export const aim = (c, p, t, roll = 0, sh = 0, T = 0) => { c.position.set(...p); const q = [...t]; if (sh) { c.position.x += n1(T * .7, 1) * sh; c.position.y += n1(T * .6, 2) * sh; q[0] += n1(T * .9, 3) * sh * .5; q[1] += n1(T * .8, 4) * sh * .5; } c.up.set(Math.sin(roll), Math.cos(roll), 0); c.lookAt(...q); return c; };
export const sun = (s, c, i, p, o = {}) => { const l = new THREE.DirectionalLight(c, i); l.position.set(...p); l.target.position.set(...(o.t || [0, 0, 0])); s.add(l, l.target); if (o.sh) { l.castShadow = true; l.shadow.mapSize.set(o.ms || 2048, o.ms || 2048); const k = o.sh, q = l.shadow.camera; q.left = -k; q.right = k; q.top = k; q.bottom = -k; q.near = .1; q.far = 80; l.shadow.bias = -.0004; l.shadow.normalBias = .03; l.shadow.radius = 5; } return l; };
export const point = (s, c, i, p, d = 0, dc = 2) => { const l = new THREE.PointLight(c, i, d, dc); l.position.set(...p); s.add(l); return l; };

// ---------- soft round sprite and big point clouds ----------
export const dotTex = (() => { let t; return () => { if (t) return t; const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'), q = g.createRadialGradient(64, 64, 0, 64, 64, 64); for (let i = 0; i <= 16; i++) { const u = i / 16; q.addColorStop(u, `rgba(255,255,255,${Math.max(0, (Math.exp(-u * u * 5.5) - Math.exp(-5.5)) / (1 - Math.exp(-5.5)))})`); } g.fillStyle = q; g.fillRect(0, 0, 128, 128); return t = new THREE.CanvasTexture(c); }; })();
export function cloud(n, size, o = {}) {            // own point material: size in world units, per point colour and size
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); g.setAttribute('col', new THREE.BufferAttribute(new Float32Array(n * 3).fill(1), 3)); g.setAttribute('sz', new THREE.BufferAttribute(new Float32Array(n).fill(1), 1));
  const m = new THREE.ShaderMaterial({ uniforms: { s: { value: size }, k: { value: o.k ?? 1 }, map: { value: dotTex() }, ph: { value: (o.h || H) } }, vertexShader: 'attribute vec3 col;attribute float sz;uniform float s,ph;varying vec3 c;varying float f;void main(){vec4 p=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*p;float q=s*sz*ph*projectionMatrix[1][1]*.5/max(.05,-p.z);f=min(1.,q*q/2.6);gl_PointSize=max(q,1.6);c=col;}', fragmentShader: 'uniform float k;uniform sampler2D map;varying vec3 c;varying float f;void main(){gl_FragColor=vec4(c*k*f*texture2D(map,gl_PointCoord).a,1.);}', ...ADD, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendEquation: THREE.AddEquation });
  const p = new THREE.Points(g, m); p.frustumCulled = false; return p;
}
// a light ribbon (tube facing the camera) through points: for trails and waves
export class Ribbon {
  constructor(n, c, o = {}) {
    this.n = n; const g = this.g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 6), 3)); g.setAttribute('a', new THREE.BufferAttribute(new Float32Array(n * 4), 2)); const ix = []; for (let i = 0; i < n - 1; i++) ix.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); g.setIndex(ix);
    this.m = new THREE.ShaderMaterial({ uniforms: { c: { value: C(c) }, k: { value: o.k ?? 1 }, core: { value: o.core ?? .5 } }, vertexShader: 'attribute vec2 a;varying vec2 q;void main(){q=a;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'uniform vec3 c;uniform float k,core;varying vec2 q;void main(){float d=abs(q.x),e=exp(-d*d*5.)*smoothstep(1.,.6,d);vec3 o=c*e+vec3(1.)*core*exp(-d*d*40.);gl_FragColor=vec4(o*k*q.y,1.);}', side: THREE.DoubleSide, ...ADD, blending: o.solid ? THREE.NormalBlending : THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor });
    this.o = new THREE.Mesh(g, this.m); this.o.frustumCulled = false;
  }
  set(f, w, cp) {                                     // f(i)->[x,y,z,alpha,widthFactor?], cp = camera position
    const P = this.g.attributes.position.array, A = this.g.attributes.a.array, n = this.n, q = []; for (let i = 0; i < n; i++) q.push(f(i / (n - 1), i)); const t = V(), v = V(), s = V();
    for (let i = 0; i < n; i++) { const a = q[Math.max(0, i - 1)], b = q[Math.min(n - 1, i + 1)], p = q[i]; t.set(b[0] - a[0], b[1] - a[1], b[2] - a[2]); v.set(cp.x - p[0], cp.y - p[1], cp.z - p[2]); s.crossVectors(t, v); const l = s.length() || 1, k = w * (p[4] ?? 1) / l; s.multiplyScalar(k); P.set([p[0] + s.x, p[1] + s.y, p[2] + s.z, p[0] - s.x, p[1] - s.y, p[2] - s.z], i * 6); A.set([1, p[3] ?? 1, -1, p[3] ?? 1], i * 4); }
    this.g.attributes.position.needsUpdate = this.g.attributes.a.needsUpdate = true;
  }
}
// extruded outlines from letters.json
export const shapeOf = q => { const s = new THREE.Shape(q.o.map(p => new THREE.Vector2(...p))); s.holes = q.h.map(h => new THREE.Path(h.map(p => new THREE.Vector2(...p)))); return s; };
export const slab = (qs, d, b = .05) => new THREE.ExtrudeGeometry(qs.map(shapeOf), { depth: d, bevelEnabled: b > 0, bevelSize: b * .8, bevelOffset: -b * .8, bevelThickness: b, bevelSegments: 2, curveSegments: 4 });
// stone: value noise on world/rest position for colour, roughness and small bumps
export function stone(c, o = {}) {
  const m = new THREE.MeshStandardMaterial({ color: c, roughness: .86, metalness: 0, ...o }); m.onBeforeCompile = s => {
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec3 rest;varying vec3 vR;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvR=rest;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
varying vec3 vR;float hh(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hh(i),hh(i+vec3(1,0,0)),f.x),mix(hh(i+vec3(0,1,0)),hh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hh(i+vec3(0,0,1)),hh(i+vec3(1,0,1)),f.x),mix(hh(i+vec3(0,1,1)),hh(i+vec3(1,1,1)),f.x),f.y),f.z);}float fb(vec3 p){return ns(p)*.5+ns(p*2.1)*.27+ns(p*4.3)*.15+ns(p*9.1)*.08;}`)
      .replace('#include <color_fragment>', '#include <color_fragment>\nfloat fq=fb(vR*1.6);diffuseColor.rgb*=.55+.8*fq;diffuseColor.rgb*=1.-.35*smoothstep(.55,.75,fb(vR*.5+7.));')
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\nfloat hB=fb(vR*3.)*.10+ns(vR*22.)*.012;vec3 dX=dFdx(-vViewPosition),dY=dFdy(-vViewPosition);vec3 r1=cross(dY,normal),r2=cross(normal,dX);float dt=dot(dX,r1);vec3 gB=sign(dt)*(dFdx(hB)*r1+dFdy(hB)*r2);float fwp=max(length(dFdx(vR)),length(dFdy(vR)));gB*=1./(1.+pow(fwp/.022,2.));normal=normalize(abs(dt)*normal-gB);');
  }; return m;
}
export const setRest = (g, dx = 0, dy = 0, dz = 0) => { const p = g.attributes.position.array.slice(); for (let i = 0; i < p.length; i += 3) { p[i] += dx; p[i + 1] += dy; p[i + 2] += dz; } g.setAttribute('rest', new THREE.BufferAttribute(p, 3)); return g; };
// sky: big inside-out sphere with a vertical gradient + soft glow spot
export function sky(top, mid, bot, o = {}) {
  const m = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, uniforms: { a: { value: C(top) }, b: { value: C(mid) }, c: { value: C(bot) }, g: { value: C(o.g ?? 0) }, gd: { value: V(...(o.gd || [0, 0, -1])).normalize() }, gp: { value: o.gp ?? 6 }, gk: { value: o.gk ?? 0 } }, vertexShader: 'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'uniform vec3 a,b,c,g,gd;uniform float gp,gk;varying vec3 d;void main(){vec3 q=normalize(d);vec3 o=q.y>0.?mix(b,a,pow(q.y,.6)):mix(b,c,pow(-q.y,.5));o+=g*gk*pow(max(dot(q,gd),0.),gp);gl_FragColor=vec4(o,1.);}' });
  const x = new THREE.Mesh(new THREE.SphereGeometry(180, 48, 32), m); x.frustumCulled = false; x.renderOrder = -10; return x;
}
// additive light cone
export function beam(c, len, r0, r1, k = 1) {
  const g = new THREE.CylinderGeometry(r0, r1, len, 48, 1, true); g.translate(0, -len / 2, 0); g.rotateX(-PI / 2);   // points to +z
  const m = new THREE.ShaderMaterial({ uniforms: { c: { value: C(c) }, k: { value: k }, L: { value: len } }, side: THREE.DoubleSide, ...ADD, vertexShader: 'varying vec3 n,v;varying float z;void main(){z=position.z;vec4 p=modelViewMatrix*vec4(position,1.);n=normalize(normalMatrix*normal);v=normalize(-p.xyz);gl_Position=projectionMatrix*p;}', fragmentShader: 'uniform vec3 c;uniform float k,L;varying vec3 n,v;varying float z;void main(){float f=pow(abs(dot(n,v)),2.2),q=1.-clamp(z/L,0.,1.);gl_FragColor=vec4(c*k*f*q*q,f*q*q);}' });
  const x = new THREE.Mesh(g, m); x.frustumCulled = false; return x;
}
// glossy floor: mirrored picture at half size, softened with distance to the mirror line
export class Mirror {
  constructor(film, size, c, k = .5, y = 0) {
    this.f = film; this.rt = new THREE.WebGLRenderTarget(film.w >> 1, film.h >> 1, { type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter }); this.cam = new THREE.PerspectiveCamera(); this.M = new THREE.Matrix4(); this.y = y;
    this.m = new THREE.ShaderMaterial({ uniforms: { t: { value: this.rt.texture }, M: { value: this.M }, c: { value: C(c) }, k: { value: k }, fd: { value: size * .5 }, fc: { value: C(c) }, bl: { value: 2.2 } }, vertexShader: 'uniform mat4 M;varying vec4 q;varying vec3 w;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;q=M*p;gl_Position=projectionMatrix*viewMatrix*p;}', fragmentShader: 'uniform sampler2D t;uniform vec3 c,fc;uniform float k,fd,bl;varying vec4 q;varying vec3 w;void main(){vec2 s=q.xy/q.w*.5+.5;vec3 r=textureLod(t,s,bl).rgb*.6+textureLod(t,s,bl+1.6).rgb*.4;float f=1.-smoothstep(.25,1.,length(w.xz)/fd);vec3 v=normalize(cameraPosition-w);float fr=k*(.35+.65*pow(1.-abs(v.y),2.));gl_FragColor=vec4(c*(.35+.65*f)+r*fr,1.);}' });
    this.o = new THREE.Mesh(new THREE.CircleGeometry(size, 64).rotateX(-PI / 2), this.m); this.o.position.y = y;
  }
  update(scene, cam) {
    const c = this.cam; cam.updateMatrixWorld(); c.fov = cam.fov; c.near = cam.near; c.far = cam.far; c.aspect = W / H; const p = cam.getWorldPosition(V()), d = cam.getWorldDirection(V()); p.y = 2 * this.y - p.y; d.y = -d.y; c.position.copy(p); c.up.set(cam.up.x, -cam.up.y, cam.up.z); c.up.set(-0, 1, 0); c.lookAt(p.clone().add(d)); c.updateProjectionMatrix(); c.updateMatrixWorld();
    c.projectionMatrix.elements[8] *= 1; this.M.copy(c.projectionMatrix).multiply(c.matrixWorldInverse); this.o.visible = false; const r = this.f.r; r.setRenderTarget(this.rt); r.setClearColor(0, 1); r.clear(); const sa = r.shadowMap.autoUpdate; r.render(scene, c); r.shadowMap.autoUpdate = sa; this.o.visible = true;
  }
}
