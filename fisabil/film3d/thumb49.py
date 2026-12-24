"""FILM 49, picture for the thumbnail: Burghi with the stolen walnut in the shadow of a crow as large as a house, that looks down at him; six more behind."""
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
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    import roost as N0
    import milky as Y0
    from milky import Milk, Boat, insp, room, BRAS, IVOR, LUM, OLIV, STEEL
    from roost import Car, Crow, Flock, Half, Leaves, HTAN, RUBB, STONE9, SHELL, BARK, COPP, FEAT, BEAK, aim, chimney, disguise, fug, litter, mask, masked, noscrew, nut, ridge, roofs, screw, tree, wanted, ziad
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "NPR"), (7, 7, "NPR")]


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    P.air("dusk49", 1.25)
    B = Crow(0)
    F_ = [Crow(i, hat=(None, "specs", "cap", None)[i % 4]) for i in range(4)]
    K.tube("bgh", [(-3 + .6 * i, 6.4, 2.02 + .03 * math.sin(i)) for i in range(11)], .07, BARK(), None)
    N_ = nut(None, (-.02, 2.86, .98), 1.75)
    b = fug()
    keylight(1.5, (0, 2.6, 1.3))
    assert N_

    def anim(t, lt, u):
        B.put(1., (.98, 4.35, -.62), -.42, 4.3, (-.55, -.62), -1., .0, 0, .24, .06, 0, .95)
        for i, c in enumerate(F_):
            c.put(1., (-2.25 + .82 * i, 6.35, 2.06), .1, 1.25, (.1 * i, -.6), -1., 0, 0, .15, .1 * (-1) ** i, 0, .8)
        bu(T, 1., 1., b, -.55, 3.05, .30, z=.16, look=(.75, .75), wide=1.7, brow=1.5, tilt=-.14, arms=(2.0, 2.2), blink=9)
        cam((-.05, -.45, 1.0), (.10, 3.2, 1.22), 30, roll=-.05)
    return anim
