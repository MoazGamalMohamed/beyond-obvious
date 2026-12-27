// case 7, whole film
import { makeKit, finish } from './kit7.js'; import { tools } from './tools5.js'; import { tools6 } from './tools6.js'; import { tools7 } from './tools7.js'; import * as A from './c7a.js'; import * as B from './c7b.js'; import * as D from './c7c.js'; import * as F from './c7d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep7/' + tl)).json(); const k = await makeKit(sc, TL); tools(k); tools6(k); tools7(k); for (const m of [A, B, D, F]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
