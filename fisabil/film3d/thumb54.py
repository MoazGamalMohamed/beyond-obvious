"""FILM 54, picture for the thumbnail: who sewed this animal? the robot cook comes with giant scissors, the duck wants the bill back."""
import math
import random  # noqa: F401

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
    import club as CB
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
    from taxi import CANV, LAVA, MUST, PETR, clouds, stars
    from iceship import parcel
    import atlas as M0
    import lostprop as L0
    import firehole as B0
    from firehole import RED
    import skymeat as M3
    import tailor as M4
    from skymeat import Puff, cloud, doctor, meadow, postman, prof, tree
    from tailor import FC, FELT, FUR, PAPER, THR, Beaver, Duck, Hen, Mach, Moth, Otter, Plat, Sciss, Viper, baby, bench, burghi, button, cushion, egg, flow, moon, needle, patch, pin, ribbon, shop, shrimp, spool, stitches, thimble, threadriver, ziad
    import milky as Y0
    from atlas import coast, palm
    from lostprop import carton, crate, dbell, hammer, person
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from circus import DROP, GLASS, tophat
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    P.air("eve54", 1.9)
    hb(O.WOOD(1), None, (0, 6, -.06), (9, 5, .05), bevel=0)
    hb(FELT(6), None, (0, 9.2, 3), (12, .06, 3.2), bevel=0)
    h = bench(.35, 5.3, 1.35, .60, .62, 1)
    h = .66 if h is None or not isinstance(h, (int, float)) else h
    b, TH = burghi()
    p = Plat()
    d = Duck()
    v = Beaver()
    SC = Sciss(None, 0)
    keylight(1.7, (0, 1.3, 1.7))

    def anim(t, lt, u):
        bu(T, t, lt, b, -1.50, 4.75, .45, z=.10, look=(.5, .15), wide=1.7, brow=1.1, tilt=.08, arms=(2.0, 1.2), blink=1.)
        SC.put((-1.06, 4.45, 1.98), (0, .95, 0), 1.55, .9)
        p.put(t, (.42, 5.25, h), -.75, 2.75, (-.5, .35), 1.7, 1., 1.2, tail=.4, nod=-.12)
        d.put(t, (1.78, 4.75, .30), -.55, 1.75, (-.6, .3), 1.2, 1., -1.2, jaw=.9, flap=.8)
        v.put(t, (2.25, 6.6, .3), -.35, 2.0, (-.5, .1), 1.2, 1., -.9)
        cam((.0, .85, 1.25), (.10, 6, 1.32), 24, roll=.03)
        return {}
    return anim
