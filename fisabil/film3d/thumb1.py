"""Thumbnail of film 1: the two heroes scream at the viewer, the open mouth is in the window right behind them (scene 1's set)."""
import math

import m001_knock as M

try:
    import cast as C
    import kit as K
except ImportError:
    pass


def s_thumb(S, T):
    c = C.cabin()
    K.world(M.INK, 1)
    c["sea"].data.energy = 0
    z, b = M.pair(c, .86, -.82, zr=math.pi + .20, br=math.pi - .24, zy=-.62, by=-.55)
    b.location.z = .30
    a, H = M.fish_out(-math.pi / 2, .98)
    H.location = (0, -4.05, 1.50)
    K.light("AREA", (0, -2.6, 3.0), 210, (.25, .8, 1), 1.0, (0, -4.2, 1.6))
    K.light("AREA", (-1.6, -2.6, .3), 130, (1, .12, .45), .8, (0, -4.0, 1.4))
    K.light("AREA", (.1, 1.9, 2.3), 46, (1, .93, .84), 1.2, (0, -.6, 1.4))

    def anim(t, lt, u):
        c["key"].data.energy = 16
        M.flap(a, t, .52)
        a["light"].data.energy = 130
        C.act(t, .95, look=(0, 0), wide=1, brow=-1, arms=(2.5, 2.5), shake=0)
        M.hands(z, M.UP, M.UP, 1, 0)
        K.face(z, brows=1, lids=1, jaw=.9, yaw=0, pitch=-.02, lean=0)
        M.cam((0, 1.45, 1.44), (0, -3, 1.52), 30, 2.4, 11)
    return anim


def shots(T):
    return [dict(t0=0, f=M.live(s_thumb))]
