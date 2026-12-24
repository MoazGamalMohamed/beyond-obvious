"""FILM 34, picture for the thumbnail: Velo in the air before a huge low sun, jaws and claws open; Proto turns the open beak to it: the moment before the bite."""
import math

try:
    import bpy
    import gobi as Y
    from f3409_fight import dusk
    import kit as K
    from m001_knock import cam, live
except ImportError:            # finish.py reads this file outside Blender
    pass
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    dusk(.62, x=2., z=5.4, r=6.2)
    R, Q = Y.Raptor((-.44, 2.2, .42), math.pi / 2 - .30, 1.), Y.Proto((1.42, 2.45, 0), -math.pi / 2 - .30, 1.1)
    K.light("AREA", (-1.4, -.8, 1.9), 190, (1, .82, .52), .8, (0, 2.2, .7)).visible_glossy = False

    for n in bpy.data.materials['w_sud'].node_tree.nodes:
        if n.type == 'BSDF_PRINCIPLED':
            n.inputs['Emission Color'].default_value = (1, .30, .012, 1)
            n.inputs['Emission Strength'].default_value = 1.1

    def anim(t, lt, u):
        R.set(t, look=(-.10, .42), jaw=.55, pitch=-.12, arms=((-1.9, -.4, .5),) * 2, legs=((-1.0, .9), (-.65, .75)), claw=(-.7, -.7), tail=(.1, .25), lid=0)
        Q.set(t, look=(.32, -.42), jaw=.45, lid=0, crouch=.04)
        cam((.10, -.42, .55), (.30, 2.4, .84), 23, roll=-.05)
        return {}
    return anim
