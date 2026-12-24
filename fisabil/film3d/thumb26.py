"""FILM 26, picture for the thumbnail: the whole Earth hums; Burghi in his night cap bangs on a little door in it, a green wave with big eyes peeps out."""
import math

try:
    import bpy
    import kit as K
    import lost as O
    import neigh as G
    import f2612_map as f12
    from club import bu
    from m001_knock import cam, live
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    O.space()
    O.stars(900, 91)
    E = G.earth((.62, 2.35, 1.12), 1.42)
    G.aim(E, -28, 50, (-.55, -1, .30))
    D = G.Door((.66, .66, .52), (.62, .15, .015), .66, .02)
    D.set(-1.16)
    K.prim("cube", "dk", O.DARK(), None, loc=(.66, .72, 1.24), scale=(.34, .012, .74), size=2)
    L_ = f12.Lost(.50)
    L_.E.location = (.70, .60, .74)
    RG = K.pbr("n_rng", (.95, .60, .12), .4, emit=(1, .52, .08), es=.9)
    for r in (1.56, 1.72, 1.90):
        K.prim("torus", "rg", RG, None, loc=(.62, 2.6, 1.12), rot=(PI / 2, 0, 0), major_radius=r, minor_radius=.012, major_segments=160)
    b = G.burghi()
    K.light("AREA", (-1.2, -1.8, 2.0), 90, (1, .84, .56), .7, (-.2, .4, 1.1)).visible_glossy = False
    K.light("AREA", (.75, -.7, 1.5), 13, (1, .84, .56), .4, (.68, .6, 1.0)).visible_glossy = False

    def anim(t, lt, u):
        L_.set(t, (-.65, .15), 9, .8, 0, -.12, .9)
        bu(T, t, lt, b, -.70, .32, .55, z=.02, look=(.7, .0), wide=1.3, brow=-.8, tilt=-.10, arms=(1.5, 2.5), blink=9)
        cam((-.10, -1.72, 1.12), (.06, .5, 1.12), 24, roll=.05)
        return {}
    return anim
