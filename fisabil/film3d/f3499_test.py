"""test"""
import math
try:
    import bpy
    import gobi as Y
    import kit as K
    import numpy as np
    from m001_knock import cam, live
    from rogue import dolly, lerp
except ImportError:
    pass
SOURCES = {}
def shots(T):
    return [dict(t0=0, f=live(a)), dict(t0=1, f=live(b)), dict(t0=2, f=live(c)), dict(t0=3, f=live(d)), dict(t0=4, f=live(e)), dict(t0=5, f=live(f_))]
def go(fn, a, c, f=26):
    def g(t, lt, u):
        fn(t, u); dolly(u, a, a, c, c, f, (0, 0)); return {}
    return g
def a(S, T):
    d = Y.inside(); Y.L.desk(None, (0, 1.9, 0)); Y.file_(None, (0, 1.85, .745), png="s34_file.png"); Y.bowl(None, (.4, 1.8, .745))
    return go(lambda t, u: None, (0, -2.6, 1.6), (0, 2, 1.1), 22)
def b(S, T):
    Y.dunes("eve34"); Y.key(); Y.tent((-1.2, 6, 0), 1., .2); p = Y.Plank((1.3, 2.4, 0)); p.set(.2); Y.board((-1.7, 2.0, 0), .8, .2)[1](1, 0)
    F = Y.Film((3.6, 6., 0), .9, 2.6)
    return go(lambda t, u: F.set(t, 1., jaw=.5), (0, -2.6, 1.5), (0, 3, 1.1), 24)
def c(S, T):
    Y.dunes("noon34"); Y.key(); r = Y.Robleg((-1.1, 2.2, 0)); r.set(0); Y.melon(None, (-1.1, 1.65, .3), .3, [(.2, -.8, .5)])
    e = Y.sickle(None, .8); e.location = (.2, 2.2, 1.0); Y.nest((1.0, 1.5, .02), 1.); m = Y.medal(None, 2.); m.location = (1.0, 2.4, 1.6); c_, fl = Y.camera_(None, .8); c_.location = (2.2, 2.6, 0); fl.scale = (.1,)*3
    F = Y.Film((3.3, 5., 0), .9, 2.6)
    return go(lambda t, u: F.set(t, .1, jaw=.5), (.2, -2.2, 1.6), (.3, 2, .7), 24)
def d(S, T):
    Y.dunes("eve34", flat=9); Y.key(); E, f = Y.eyering((-.9, 4, 1.7), 1.3); f(.8); E, f = Y.eyering((1.9, 4.6, 1.4), 1.0, col=(.55, .27, .05)); f(.2)
    return go(lambda t, u: None, (0, -2.6, 1.6), (0.3, 4, 1.4), 24)
def e(S, T):
    Y.P.air("strm34", 1.); Y.key(); F = Y.Fall(); Q = Y.Proto((0, 3, 0), 1.2)
    return go(lambda t, u: (Q.set(t), F.set(.45, t)), (0, -3.4, 1.6), (0, 6, 1.4), 24)
def f_(S, T):
    Y.dunes("nit34", m=1); Y.key(.4)
    for i in range(6): Y.lantern((-1 + .4 * i, 2 + .2 * (i % 2), 0), 1., 5)[1](1)
    Q = Y.Proto((1.2, 2.6, 0), .3, .35); R = Y.Raptor(kind="bone"); P = Y.Proto((-.3, 3.4, .05), 1.35, kind="bone"); Y.locked(R, P)
    return go(lambda t, u: Q.set(t), (0, -1.4, 1.3), (0, 2.6, .4), 24)
