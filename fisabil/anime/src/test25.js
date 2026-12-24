// sheet of the drawn cast and props of case 25
import { makeKit } from './kit25.js'; import { props25 } from './props25.js';
window.go = async code => { const TL = await (await fetch('/ep25/tl_mock.json')).json(); const k = await makeKit(.4, TL); props25(k); const out = []; const shot = fn => { k.hide(); k.clear(); k.st.ov(fn); out.push(k.st.cv.toDataURL('image/jpeg', .9)); }; await new Function('k', 'shot', 'out', 'return (async()=>{' + code + '})()')(k, shot, out); return out; };
