import * as THREE from 'three'; import * as K from './cast.js'; import * as E from './engine.js'; import * as K5 from "./cast6.js"; import * as OB from "./heart.js";
window.go = async (code) => { const f = new Function('THREE', 'K', 'E', 'K5', 'OB', 'return (async()=>{' + code + '})()'); return await f(THREE, K, E, K5, OB); }; window.ready = true;
