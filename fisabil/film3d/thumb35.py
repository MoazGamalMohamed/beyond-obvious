"""FILM 35, picture for the thumbnail: a glowing young volcano stands in the maize; its farmer turns to us with both hands at the face and the hat in the air."""
import math

try:
    import bpy
    import milpa as M
    from f3504_cry import corn
    import kit as K
    from m001_knock import cam, live
except ImportError:            # finish.py reads this file outside Blender
    pass
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    M.ground("aft35", .9, furrow=.05)
    M.key(.8)
    corn(y=8.6)
    corn(y=5.4, h=1.9, hole=(1.1, 2.0))
    C = M.Cone((1.15, 6.2, 0), bombs=520, watt=520)
    f = M.farmer((-.78, 1.9, 0), .12)
    K.light("AREA", (-2.0, -1.0, 2.2), 85, (1, .84, .56), .9, (-.7, 1.9, 1.1)).visible_glossy = False
    K.light("AREA", (.9, 3.4, 1.6), 90, (1, .36, .05), .7, (-.7, 1.9, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        C.set(3.2, 2.05, 1.95, br=.9, sh=4.2)
        f.pose(1., look=(.15, -.05), wide=1., brow=1., lean=-.06, talk=.9, a=(.27, -.27, 1.22), b=(-.27, -.27, 1.22))
        f.hat.location.z = .335 + .24
        f.hat.rotation_euler.y = -.22
        cam((.06, -.62, .86), (.20, 3.0, 1.12), 25, roll=.04)
        return {}
    return anim
