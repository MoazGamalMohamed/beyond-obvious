// case 35, whole film
import { makeKit, finish } from './kit35.js'; import { props35 } from './props35.js'; import * as A from './c35a.js'; import * as B from './c35b.js'; import * as C from './c35c.js'; import * as D from './c35d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep35/' + tl)).json(); const k = await makeKit(sc, TL); props35(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
