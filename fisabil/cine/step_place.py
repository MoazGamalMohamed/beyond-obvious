"""Choose where each Physics of Danger short shows its big step number (1, 2, 3).

For every shot that calls step(), the shot is drawn WITHOUT the caption and the number at several moments, and the
first candidate spot (neon_short.STEP_CANDS, default top right under the caption) that stays clear of the drawing
is written to shorts/step_pos.json (only shots that need to move are stored).  Run after changing a scene:
    python step_place.py s22_ladder s23_heater ...      (or: python step_place.py all)
"""
import sys, os, json, importlib, glob
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "shorts"))
import numpy as np
import neon_short as NS
import neon_j01 as K

FR = (0.12, 0.3, 0.5, 0.7, 0.9)
BX, BY = 100, 115                     # half box around the number's centre (190 px digit + glow, camera drift)
CLEAR = 0.01                          # a few stray pixels are hidden by the shade behind the number

def ink(img):
    """Pixels a viewer reads as drawing: bright strokes or sharp edges (flat dark fills such as water are fine)."""
    L = img.max(axis=2).astype(np.int16)
    g = np.zeros_like(L)
    g[1:-1, 1:-1] = np.maximum(abs(L[2:, 1:-1] - L[:-2, 1:-1]), abs(L[1:-1, 2:] - L[1:-1, :-2]))
    return (L > 150) | (g > 45)

def occ(M, x, y):
    return float(M[max(0, y - BY):y + BY, max(0, x - BX):x + BX].mean())

def place(name):
    mod = importlib.import_module(name)
    K.load("", mod.PRE, mod.SCRIPT, mod.SECTION)
    calls = set()
    mod.caption = lambda *a, **k: None
    mod.step = lambda *a, **k: calls.add(NS._SHOT[0])
    shot = NS.polish(mod.shot)
    for i in range(len(K.T) - 1):                       # which shots show a number
        K.frame(K.T[i] + 0.5 * (K.T[i + 1] - K.T[i]), shot)
    worst = {}
    for i in sorted(calls):
        w = [0.0] * len(NS.STEP_CANDS)
        for f in FR:
            L = ink(K.frame(K.T[i] + f * (K.T[i + 1] - K.T[i]), shot))
            for k, (x, y) in enumerate(NS.STEP_CANDS):
                w[k] = max(w[k], occ(L, int(x), int(y)))
        worst[i] = w
    # one spot for the whole short when one is clear in every shot (the number should not jump around)
    common = next((k for k in range(len(NS.STEP_CANDS)) if all(w[k] < CLEAR for w in worst.values())), None)
    out = {}
    for i, w in worst.items():
        k = common if common is not None else next((k for k, v in enumerate(w) if v < CLEAR), int(np.argmin(w)))
        if k: out[str(i)] = list(NS.STEP_CANDS[k])
        print(name, i, "spot", k, "occ", ["%.3f" % v for v in w], flush=True)
    return mod.PRE, out

if __name__ == "__main__":
    names = sys.argv[1:]
    if names == ["all"]:
        names = sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(HERE, "shorts", "s[0-9]*_*.py")))
    path = os.environ.get("STEP_OUT") or os.path.join(HERE, "shorts", "step_pos.json")
    table = json.load(open(path)) if os.path.exists(path) else {}
    for n in names:
        pre, out = place(n)
        if out: table[pre] = out
        else: table.pop(pre, None)
        json.dump(table, open(path, "w"), ensure_ascii=False, indent=1, sort_keys=True)
