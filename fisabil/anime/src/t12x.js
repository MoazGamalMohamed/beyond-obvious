import * as THREE from 'three'; import * as K from './cast.js'; import * as E from './engine.js'; import * as K12 from './cast12.js'; import * as PL from './lab12.js';
window.go = async (code) => { const f = new Function('THREE', 'K', 'E', 'K12', 'PL', 'return (async()=>{' + code + '})()'); return await f(THREE, K, E, K12, PL); }; window.ready = true;
