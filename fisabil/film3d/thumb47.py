"""FILM 47, picture for the thumbnail: prince Burghi, crown askew, holds up the shining shoe of golden glass; behind him on the stairs of night the guest of light looks back over her shoulder."""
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
    import ballkit as B0
    from ballkit import palace, prince, Shoe, Lady, Guests
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "Discover"), (7, 7, "Discover")]


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    palace(1.15, True)
    ld = Lady(60)
    gs = Guests(8, 21)
    b = prince()
    sh = Shoe()
    gl = K.light("POINT", (.62, 2.35, 1.35), 14, (1, .74, .36), .12)
    keylight(1.6, (0, 2.6, 1.3))
    assert gl

    def anim(t, lt, u):
        gs.put(1., .2, look=(0, .2), wide=1.3)
        ld.put(1.6, (1.75, 5.1, .30), 1.15, 1., turn=.4, arms=.8)
        sh.put((.40, 2.75, .74), (-.12, .10, -1.10), 2.1, 3.)
        bu(T, 1., 1., b, -.78, 3.05, .50, z=.10, look=(.75, -.15), wide=1.65, brow=1.4, tilt=.16, arms=(2.3, 2.5), blink=9)
        cam((-.05, -.45, 1.15), (.05, 3.2, 1.22), 30, roll=-.05)

    return anim
