import * as THREE from 'three'; import * as K from './cast.js'; import * as E from './engine.js'; import * as K8 from './cast11.js'; import * as PL from './lab51.js';
window.go = async (code) => { const f = new Function('THREE', 'K', 'E', 'K8', 'PL', 'return (async()=>{' + code + '})()'); return await f(THREE, K, E, K8, PL); }; window.ready = true;
