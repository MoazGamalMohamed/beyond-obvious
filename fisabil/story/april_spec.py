# -*- coding: utf-8 -*-
"""Builds the SPEC dict of an April story (FS-T108..T137) from april_slate (captions == script) plus the
per-story beats, so every st_tNNN.py is only its picture plan."""
import april_slate as A
import story_engine as E

FLOOR = {"A": 4.8, "B": 4.2, "C": 4.2, "D": 4.2, "E": 4.2, "F": 4.2, "G": 4.2, "H": 4.2, "I": 5.0, "Z": 5.8}


def mk(tid, title, beats, low="E", motif="spark", floor=None, **extra):
    ids = [s[0] for s in A.STORIES]
    i = ids.index(tid)
    tease = ("بكرة: " + A.STORIES[i + 1][8]) if i + 1 < len(ids) else "شهر جديد... بحكايات أغرب"
    b = dict(beats)
    b["Z"] = {"scene": "endcard", "audio": "end", "motif": motif, "tease": tease}
    spec = {"pre": "FS-" + tid, "title": title, "sub": "قصة حقيقية — حصلت فعلاً", "low_beat": low,
            "line_beat": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "Z"], "caps": A.caps(tid),
            "floor": dict(FLOOR, **(floor or {})), "beats": b, "cam_clamp": True}
    spec.update(extra)
    return spec


def run(spec):
    E.run(spec)
