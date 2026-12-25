"""blender -b --disable-autoexec -noaudio -P render.py -- SCENE.py TIMELINE.json OUTDIR --frames A:B | --at t1,t2 [--res WxH] [--spp N]"""
import importlib.util
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bpy  # noqa: E402
import kit as K  # noqa: E402
from bpy_extras.object_utils import world_to_camera_view  # noqa: E402
from mathutils import Vector  # noqa: E402

FPS, TAIL = 24, .9


class Timeline:
    def __init__(self, p):
        d = json.load(open(p, encoding="utf-8"))
        self.lines = d["lines"]
        self.k = d.get("knocks", [])                      # groups of knock times
        self.env = d.get("env", {})                       # loudness of each speaker per frame, 0..1 (moves the mouths)
        self.dur = d.get("end") or self.lines[-1]["t1"] + TAIL

    def amp(self, t, who):
        e = self.env.get(who, [])
        i = int(t * FPS + .5)
        return e[i] if 0 <= i < len(e) else 0.

    def w(self, i, k=0):
        return self.lines[i]["words"][k]["t0"]

    def we(self, i, k=-1):
        return self.lines[i]["words"][k]["t1"]


class State:
    def pilot_parent(self, sub):
        for o in bpy.data.objects:
            if (o.type == "ARMATURE" and o.name.startswith("RIG")) or (o.type == "LIGHT" and o.data.type == "POINT" and o.parent is None):
                o.parent = sub


