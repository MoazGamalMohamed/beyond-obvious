"""FILM 46, picture for the thumbnail: Dabdoub floats huge in front of the Earth in nothing but his bow tie, waves; behind him ringmaster Burghi in a tiny capsule window cannot believe it."""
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
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "Discover"), (7, 7, "Discover")]


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]


def s_thumb(S, T):
    P.air("orb46", 1.35)
    stars(260)
    EA = earth()
    d = Dab()
    b = master()
    ball(glow('u_sn', (1, .66, .20), 1.2), None, (9.5, 22, 5.6), 1.5)
    keylight(1.7, (0, 2.6, 1.3))

    def anim(t, lt, u):
        d.put(1., (.60, 2.9, .02), -.16, up=.95, wave=1., look=(-.1, .05), wide=1.2, brow=.15, s=1.55, tilt=.14, nod=0., blink=9, jaw=1.)
        bu(T, 1., 1., b, -1.12, 3.25, .45, z=.30, look=(.75, .10), wide=1.6, brow=1.4, tilt=.14, arms=(2.6, 2.3), blink=9)
        cam((-.10, -.55, 1.15), (.0, 3.0, 1.30), 29, roll=-.05)

    return anim
