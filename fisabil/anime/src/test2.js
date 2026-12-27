import * as THREE from 'three'; import * as K from './cast.js'; import * as K2 from './tayf.js'; import * as E from './engine.js'; import * as Q from './cast2.js'; import * as HN from './horn.js';
window.go = async (code) => { const f = new Function('THREE', 'K', 'K2', 'E', 'Q', 'HN', 'return (async()=>{' + code + '})()'); return await f(THREE, K, K2, E, Q, HN); };
