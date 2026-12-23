"""Test sheet of film 12's cast."""
try:
    import bpy, kit as K, cast as C, rain as R, space3 as S3, math
    import numpy as np
    from f402_crowd import place
    from m001_knock import HANG, cam, hands, live
except ImportError:
    pass


def shots(T):
    return [dict(t0=0, f=live(a)), dict(t0=1, f=live(b)), dict(t0=2, f=live(c)), dict(t0=3, f=live(d)), dict(t0=4, f=live(e)), dict(t0=5, f=live(g))]


def a(S, T):
    R.light(); R.sand(); St = R.Stall((0, .6, 0)); R.cactus((3.1, .2, 0), 1.1, face=True)
    bb = R.burghi(); z = R.ziad((.95, -.8, 0), -.4); U = R.Um(0)
    def anim(t, lt, u):
        place(bb, -.6, -.6, 0, .2); C.act(t, .5, look=(.2, 0), arms=(1.2, 2.2)); R.hold(bb, U.E, 1)
        hands(z, HANG, HANG, 0); K.face(z, brows=.3); S3.wear(z)
        cam((0, -5.4, 1.5), (.3, 0, 1.25), 26); return {}
    return anim
def b(S, T):
    R.light("evening"); R.sand("evening"); D = R.Toad((-.5, 0, 0)); L = R.Toad((.35, .1, 0), .9, "lady", True, (.34, .24, .06)); R.letter(None, 1.).location = (0, .8, .4); P = R.Pond((.95, .3, 0), 2, .7)
    def anim(t, lt, u):
        D.pose(t, (.2, 0), call=.7, talk=.3, yaw=.2); L.pose(t, (-.4, 0), lids=.3); cam((0, -2.0, .75), (.1, 0, .22), 30); return {}
    return anim
def c(S, T):
    R.space(); H = R.Ship(); bb = R.burghi(); z = R.ziad((.55, -.3, 0), -.1)
    def anim(t, lt, u):
        H.set(t); place(bb, -.55, -.3, 0, .2); C.act(t, .5, arms=(1.2, 1.6)); hands(z, HANG, HANG, 0); K.face(z); S3.wear(z)
        cam((3.6, -13, 1.0), (0, 0, 2.2), 26); return {}
    return anim
def d(S, T):
    R.space(); R.ball((-2.3, 6, 1.2), 1.5, R.cobalt, air=(.10, .45, .6)); R.ball((1.2, 6, 1.2), 1.4, R.twoface); R.ball((4.4, 6, 1.2), 1.2, R.lavaball)
    def anim(t, lt, u): cam((.8, -3, 1.2), (.9, 6, 1.2), 30); return {}
    return anim
def e(S, T):
    R.light("storm"); R.sand("storm"); s = R.Storm(); D = R.Drops(300, ((-4, 4), (-1, 6), (0, 5)), stretch=7)
    def anim(t, lt, u): s.set(t, 0, .8, 1); D.set(t); cam((0, -4, 1.2), (0, 6, 2.4), 24); return {}
    return anim
def g(S, T):
    K.world((.02, .01, .01), 1); R.stars(); m = R.lava(); H = R.Shards(300, ((-4, 4), (-1, 6), (0, 5))); r = R.rock(None, .5); r.location = (1, 1, 1); K.light("AREA", (-2, -4, 3), 100, (1, .8, .6), 2, (0, 0, 1))
    def anim(t, lt, u): m(t); H.set(t); cam((0, -4, 1.2), (0, 6, .8), 24); return {}
    return anim
