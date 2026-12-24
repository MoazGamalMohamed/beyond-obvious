// case 8, whole film
import { makeKit, finish } from './kit8.js'; import { tools } from './tools5.js'; import { tools6 } from './tools6.js'; import { tools7 } from './tools7.js'; import { tools8 } from './tools8.js'; import * as A from './c8a.js'; import * as B from './c8b.js'; import * as F from './c8c.js'; import * as G from './c8d.js'; import * as X from './c8e.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep8/' + tl)).json(); const k = await makeKit(sc, TL); tools(k); tools6(k); tools7(k); tools8(k); for (const m of [A, B, F, G, X]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
