"""The empty classroom as one square picture: what is seen through the open door (jobs/INTRO/win/d7_000.jpg).
blender ... -P render.py -- jobs/INTRO/class_still.py jobs/INTRO/timeline.json OUT --at 0 --res 1000x1000"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import intro as I  # noqa: E402


def still(S, T):
    I.classroom()
    for j in range(2):
        for x in (-1.26, -.42, .42, 1.26):
            I.seat(x + (.42 if j else 0), 1.35 + .8 * j)

    def anim(t, lt, u):
        I.cam((0, 5.6, 1.98), (0, 0, 1.80), 40)
    return anim


def shots(T):
    return [dict(t0=0, f=I.live(still))]
