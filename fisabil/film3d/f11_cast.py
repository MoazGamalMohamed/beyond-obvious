"""Test sheet of film 11's cast."""
import math
try:
    import bpy, kit as K, cast as C, grove as G, space3 as S3
    from f402_crowd import place
    from m001_knock import HANG, cam, hands, live
except ImportError:
    pass
def shots(T): return [dict(t0=0, f=live(a)), dict(t0=1, f=live(b)), dict(t0=2, f=live(c))]
def a(S, T):
    G.light(); G.ground(); P = G.rows(); 
    for i, p in enumerate(P): G.number("١٢٣٤٥٦٧"[i], (p[0], p[1] - .3, 1.3))
    bb = G.burghi(); z = G.ziad((.75, 0, 0), -.3); mv = G.falling(40)
    def anim(t, lt, u):
        mv(t); place(bb, -.7, 0, 0, .2); C.act(t, .5, look=(.2, 0), arms=(1.2, 1.6))
        hands(z, HANG, HANG, 0); K.face(z, brows=.3); S3.wear(z)
        cam((0, -3.4, 1.3), (0, 0, 1.0), 26); return {}
    return anim
def b(S, T):
    G.light("dusk"); G.ground("dusk"); G.stump((-.6, .4, 0)); G.tower((-.95, .4, .78), 20); G.lampdesk(None, (-.4, .3, .78)); G.sheet(.4, .56, None, (.3, -.5, .6), stamp=1)
    M = G.Mole((.9, .2, 0), .3, 1.2); S = [G.shoot((.2 * i - .2, -.9, 0), .2 + .1 * i, i) for i in range(4)]
    def anim(t, lt, u):
        M.pose(t); G.shiver(S, t); cam((0, -3.4, 1.3), (0, 0, .7), 26); return {}
    return anim
def c(S, T):
    G.light("winter"); G.ground("winter"); D = G.Deer((-1.2, 0, 0), .4); D2 = G.Deer((.1, .4, 0), -.3, .9, False); M = G.Mammoth((2.6, 4, 0), -.5)
    def anim(t, lt, u):
        D.pose(t, wide=.3); D2.pose(t, neck=1, chew=1); M.pose(t, trunk=((0, -.36, -.08), (0, -.75, -.4), (0, -.7, -1.0), (0, -.9, -1.3)))
        cam((0, -4.6, 1.5), (.5, 1, 1.1), 24); return {}
    return anim
