// case 12, whole film
import { makeKit, finish } from './kit12.js'; import { tools } from './tools5.js'; import { tools6 } from './tools6.js'; import { tools7 } from './tools7.js'; import { tools8 } from './tools8.js'; import { tools12 } from './tools12.js'; import * as A from './c12a.js'; import * as B2 from './c12b.js'; import * as C2 from './c12c.js'; import * as D2 from './c12d.js'; import * as E2 from './c12e.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep12/' + tl)).json(); const k = await makeKit(sc, TL); tools(k); tools6(k); tools7(k); tools8(k); tools12(k); for (const m of [A, B2, C2, D2, E2]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
