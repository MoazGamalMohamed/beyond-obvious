# -*- coding: utf-8 -*-
"""Clean, typeset equations for long-form beats (moaz's Beyond Obvious rule: never
hand-typed Unicode math). Renders TeX math with matplotlib's mathtext in the
Computer Modern face (no LaTeX install needed), caches a transparent PNG per
equation and returns it as a cairo surface."""
import os, hashlib, cairo

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "build", "eq")
_S = {}


def png_for(tex, color="#F4F7FB", fontsize=64):
    os.makedirs(CACHE, exist_ok=True)
    h = hashlib.sha1(f"{tex}|{color}|{fontsize}".encode()).hexdigest()[:14]
    p = os.path.join(CACHE, h + ".png")
    if not os.path.exists(p):
        import matplotlib
        matplotlib.use("Agg")
        matplotlib.rcParams["mathtext.fontset"] = "cm"
        import matplotlib.pyplot as plt
        fig = plt.figure(figsize=(0.01, 0.01))
        fig.text(0, 0, tex, fontsize=fontsize, color=color)
        fig.savefig(p, dpi=200, transparent=True, bbox_inches="tight", pad_inches=0.12)
        plt.close(fig)
    return p


def surface(tex, **kw):
    key = (tex, tuple(sorted(kw.items())))
    if key not in _S:
        _S[key] = cairo.ImageSurface.create_from_png(png_for(tex, **kw))
    return _S[key]
