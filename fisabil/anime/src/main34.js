// case 33, whole film
import { makeKit, finish } from './kit33.js'; import { props33 } from './props33.js'; import * as A from './c33a.js'; import * as B from './c33b.js'; import * as C from './c33c.js'; import * as D from './c33d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep33/' + tl)).json(); const k = await makeKit(sc, TL); props33(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
