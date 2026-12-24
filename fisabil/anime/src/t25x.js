import * as THREE from 'three'; import * as K from './cast.js'; import * as E from './engine.js'; import * as K8 from './cast25.js'; import * as LB from './lab25.js';
window.go = async (code) => { const f = new Function('THREE', 'K', 'E', 'K8', 'LB', 'return (async()=>{' + code + '})()'); return await f(THREE, K, E, K8, LB); }; window.ready = true;
