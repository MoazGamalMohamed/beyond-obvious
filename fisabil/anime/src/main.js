import { init } from './s1.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep1/' + tl)).json(); window.M = await init(sc, TL); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
