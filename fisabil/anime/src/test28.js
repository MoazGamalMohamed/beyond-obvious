// sheet of the drawn cast and props of case 28
import { makeKit } from './kit28.js'; import { props28 } from './props28.js';
window.go = async code => { const TL = await (await fetch('/ep28/tl_mock.json')).json(); const k = await makeKit(.4, TL); props28(k); const out = []; const shot = fn => { k.hide(); k.clear(); k.st.ov(fn); out.push(k.st.cv.toDataURL('image/jpeg', .9)); }; await new Function('k', 'shot', 'out', 'return (async()=>{' + code + '})()')(k, shot, out); return out; };
