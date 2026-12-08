# -*- coding: utf-8 -*-
"""Pick which long-form film the engine builds:  LF_TOPIC=<name>.

  humans (default) -> lf_script.py  (What If Lab, "If Every Human Vanished Tonight")
  anything else    -> topics/<name>.py

A topic module defines SCRIPT, CHAPTERS, TITLE and may also define:
  SLUG, BRAND (on-screen mark), BRAND_NAME, VOICE, SPEED, PAL {chapter: (bg, accent, accent2) hex},
  DESC, TAGS, THUMB {img, lines:[(text, hex)], sub}, CINEMATIC (depth parallax + multi-shot + grain).
Each beat may carry img="query" (one photo) or imgs=[...] (several shots cut inside the beat).
"""
import os, importlib

NAME = (os.environ.get("LF_TOPIC", "humans") or "humans").strip()
T = importlib.import_module("lf_script" if NAME in ("humans", "lf_script") else "topics." + NAME)


def shots(d):
    """All image queries a beat uses, in order."""
    if d.get("imgs"):
        return list(d["imgs"])
    return [d["img"]] if d.get("img") else []


def queries(script=None):
    """(query, src) for every image the film uses (deduplicated, in order)."""
    out, seen = [], set()
    for d in (script or T.SCRIPT):
        extra = [d["vopt"]["img"]] if isinstance(d.get("vopt"), dict) and d["vopt"].get("img") else []
        for q in shots(d) + extra:                     # vopt img: a photo a drawn scene uses (e.g. lf_vision.fovea)
            if q not in seen:
                seen.add(q); out.append((q, d.get("src", "auto")))
    return out
