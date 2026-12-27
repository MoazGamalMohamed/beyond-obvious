// sheet of the drawn cast and props of case 18
import { makeKit } from './kit17.js'; import { props17 } from './props17.js'; import * as T18 from './tools18.js';
window.go = async code => { const TL = await (await fetch('/ep18/tl_mock.json')).json(); const k = await makeKit(.5, TL); props17(k); T18.tools18(k); k.cyc18 = T18.cyc; const out = []; const shot = fn => { k.hide(); k.clear(); k.st.ov(fn); out.push(k.st.cv.toDataURL('image/jpeg', .9)); }; await new Function('k', 'shot', 'out', 'return (async()=>{' + code + '})()')(k, shot, out); return out; };
