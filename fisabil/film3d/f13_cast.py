"""Test sheet of film 13's cast."""
try:
    import bpy, kit as K, cast as C, club as Q, space3 as S3, math
    from f402_crowd import place
    from m001_knock import HANG, cam, hands, live
except ImportError:
    pass


def shots(T):
    return [dict(t0=i, f=live(f)) for i, f in enumerate((a, b, c, d, e, g, h, j))]


def a(S, T):
    bu = Q.seabed(tgt=(0, 0, 1.)); D = Q.Door(); D.set(.6); Q.carpet(-6, 2.2); r = Q.Rope(); bb = Q.burghi(); z = Q.ziad((1.35, -.2, 0), -.3)
    def anim(t, lt, u):
        bu(t); r.set(0, t); place(bb, -1.45, -.2, 0, .3); C.act(t, .5, look=(.2, 0), arms=(1.2, .4)); hands(z, HANG, HANG, 0); K.face(z, brows=.3); S3.wear(z); cam((0, -8.2, 1.9), (0, 0, 2.1), 26); return {}
    return anim
def b(S, T):
    bu = Q.hall(); L = Q.Lobster((-.7, 0, 0), 1.); L2 = Q.Lobster((.9, .3, 0), .8, .5, False)
    def anim(t, lt, u):
        bu(t); L.set(t, (.9, .3), (.8, .2)); L2.set(t, tail=.5); cam((0, -4.2, 1.3), (0, 0, .9), 28); return {}
    return anim
def c(S, T):
    bu = Q.seabed(); w = Q.WhaleFace((0, 2.6, 0)); bb = Q.burghi()
    def anim(t, lt, u):
        bu(t); w.set((-.4, -.4), .8); place(bb, -1.2, -.2, 0, 2.6); C.act(t, .5); cam((.6, -5.2, 1.5), (.3, 0, 1.6), 26); return {}
    return anim
def d(S, T):
    bu = Q.seabed(.8); s = Q.Shark((.3, .6, 1.5), 1., -.9); bb = Q.burghi()
    def anim(t, lt, u):
        bu(t); s.set(t, .2); place(bb, -1.6, .2, 0, .8); C.act(t, .5); cam((0, -5.6, 1.5), (.3, 0, 1.3), 27); return {}
    return anim
def e(S, T):
    bu = Q.hall(window=True); k = Q.Clam((-.6, 0, .9), 1.2, .2); Q.table((-.6, .1, 0), .7); q = Q.chair((1., .2, 0), -.3)
    def anim(t, lt, u):
        bu(t); k.set(.6, (.2, 0)); cam((0, -4.0, 1.7), (0, 0, 1.1), 28); return {}
    return anim
def g(S, T):
    bu = Q.seabed(.8); Q.coral((-1.2, .6, 0), 2.6, 1); Q.coral((1.4, 1.8, 0), 3.4, 4); s = Q.Sponge((.3, .2, 0), 2.9, 1., True)
    def anim(t, lt, u):
        bu(t); s.set(t); cam((0, -5.4, 1.6), (0, 0, 1.6), 27); return {}
    return anim
def h(S, T):
    bu = Q.hall(xs=()); Q.table((0, 0, 0)); E, F = Q.cake((-.12, 0, .73), .7); J = Q.jar((.62, -.1, .72), .8); Q.table((.62, -.1, 0), .3); l = Q.lens(None, 1.4); l.location = (-.75, -.4, 1.1); y = Q.Jelly(.16); y.E.location = (-.75, -.2, 1.1); k = Q.card(None, 1.6); k.location = (0, -.4, .55)
    def anim(t, lt, u):
        bu(t); y.set(t, None, 0); cam((0, -2.7, 1.3), (0, 0, 1.0), 28); return {}
    return anim
def j(S, T):
    bu = Q.hall(); bb = Q.burghi(); z = Q.ziad((.55, -.1, 0), -.2)
    def anim(t, lt, u):
        bu(t); place(bb, -.5, 0, 0, .15); C.act(t, .5, arms=(1.2, 1.6), brow=.4); hands(z, HANG, ((.3, -.4, 1.2, -.6, .3), HANG[1]), 1); K.face(z, brows=.3); S3.wear(z); cam((0, -3.3, 1.45), (0, 0, 1.2), 27); return {}
    return anim
