"""FILM 51, picture for the thumbnail: the customer, real and big, comes in from the right before a burning evening; Burghi holds one of his bones."""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import frost
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import marac as L
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from lake import rowboat
    from milpa import glow
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    import iceship as D0
    import circus as C0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    import atlas as M0
    import lostprop as L0
    import milky as Y0
    import roost as N0
    from atlas import Chart, Crab, Sea, coast, palm, swell, town
    from lostprop import BELL, BONE, DUNE, PAPR, PURP, SAIL, SKIN, Bones, Report, Sawfish, Spino, carton, clerk, counter, dbell, crate, dunes, guide, hammer, nizar, person, purple, rain, shelves, slab, spine, stamp, straw, stromer, table, tashman, ziad
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from roost import COPP, BARK, STONE9
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


TONG = [[(d * x, 0, z_) for x, z_ in ((-.10, 0), (.12, 0), (.22, .12), (.25, .28), (.19, .46), (.10, .62), (.09, .80), (.15, 1.0), (.0, .88), (-.06, .72), (-.05, .60), (-.12, .66), (-.16, .56), (-.12, .44), (-.20, .32), (-.22, .16))] for d in (1, -1)]


def s_thumb(S, T):
    P.air("dusk51", 1.7)
    dunes(-.05, 161, (1.0, 26), (-14, 14), .10)
    r = random.Random(5)
    cs = ((.80, .19, 0), (.95, .35, 0), (1, .54, .008))
    for i in range(46):
        o = K.mesh("cfl", np.array(TONG[i % 2]), [tuple(range(len(TONG[0])))], K.pbr("b_cf%d" % (i % 3), cs[i % 3], .8, emit=cs[i % 3], es=(.16, .30, .46)[i % 3]), None, smooth=False)
        s = r.uniform(1.3, 3.0)
        o.location, o.scale = (r.uniform(-7, 7), r.uniform(9.0, 11), -.1), (s, 1, s * 1.35)
    Sp = Spino("croc", "short", "oar", real=True)
    b = clerk()
    BO = K.empty("bob", (0, 0, 0))
    K.tube("bob", [(0, 0, -.62), (.03, 0, 0), (0, 0, .62)], .10, BONE(), BO, [1.4, .8, 1.4])
    for z_ in (-.62, .62):
        for q in (-1, 1):
            ball(BONE(), BO, (q * .10, 0, z_), .125)
    keylight(1.7, (0, 2.0, 1.5))

    def anim(t, lt, u):
        Sp.put(1.2, (3.05, 5.0, -.35), PI, 1.75, .10, (.50, .62, .10), .75, (-.35, -.25), 1.45, 9, 1.4, .10, 0, None, ((.42, -.10), (.50, -.02)))
        bu(T, 1., 1., b, -1.62, 3.9, .35, z=-.12, look=(.75, .5), wide=1.7, brow=1.5, tilt=-.12, arms=(2.75, 2.75), blink=9)
        BO.location, BO.rotation_euler = (-1.60, 3.7, 1.80), (0, 1.40, 0)
        cam((-.05, .35, 1.05), (.05, 4.6, 1.42), 26, roll=-.04)
        return {}
    return anim
