// case 16, whole film
import { makeKit, finish } from './kit16.js'; import { props16 } from './props16.js'; import * as A from './c16a.js'; import * as B from './c16b.js'; import * as Cc from './c16c.js'; import * as D from './c16d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep16/' + tl)).json(); const k = await makeKit(sc, TL); props16(k); for (const m of [A, B, Cc, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
