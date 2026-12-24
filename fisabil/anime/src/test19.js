// sheet of the drawn cast and props of case 19
import { makeKit } from './kit17.js'; import { props19 } from './props19.js';
window.go = async code => { const TL = await (await fetch('/ep18/tl_mock.json')).json(); const k = await makeKit(.5, TL); props19(k); const out = []; const shot = fn => { k.hide(); k.clear(); k.st.ov(fn); out.push(k.st.cv.toDataURL('image/jpeg', .9)); }; await new Function('k', 'shot', 'out', 'return (async()=>{' + code + '})()')(k, shot, out); return out; };
