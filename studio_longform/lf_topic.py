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


# ---------------------------------------------------------------- outro: follow nudge + next-film open loop
# A topic may define NEXT = dict(when="Next Friday", line="...", title="...", topic="<next topic>", clip="<its clip key>",
# at="<offset*rate>") and FOLLOW = (spoken line, on-screen title). Right after the payoff the film gets a short follow
# line tied to a reason (the weekly slot), then a tease of the next film, and the end card names it. The next film's
# clip spec is copied from its own topic, so the footage is the same mirrored file.
_FOLLOW = {
    "BEYOND OBVIOUS": ("Follow for a new one every Friday.", "NEW FILM EVERY FRIDAY", "Follow Beyond Obvious"),
    "WHAT IF LAB": ("Follow for a new what if every Sunday.", "NEW WHAT IF EVERY SUNDAY", "Follow What If Lab"),
}


def _outro():
    nx = getattr(T, "NEXT", None)
    if not nx or getattr(T, "_OUTRO_DONE", False):
        return
    T._OUTRO_DONE = True
    script = T.SCRIPT
    end = script[-1] if script and script[-1].get("card") else None
    body = script[:-1] if end else script
    last = body[-1]
    ch = last["chapter"]
    line, title, sub = getattr(T, "FOLLOW", None) or _FOLLOW.get(getattr(T, "BRAND", ""), _FOLLOW["WHAT IF LAB"])
    keep = {k: last[k] for k in ("imgs", "img") if last.get(k)}
    if not keep and last.get("viz"):
        keep = {"viz": last["viz"], "vopt": last.get("vopt") or {}}
    follow = dict(chapter=ch, scene="statement", text=line, title=title, sub=sub, **keep)
    nt = None
    if nx.get("topic"):
        nt = importlib.import_module("topics." + nx["topic"])
    shots_ = nx.get("imgs")
    if not shots_ and nt is not None and nx.get("clip"):
        T.CLIPS = dict(getattr(T, "CLIPS", {}))
        T.CLIPS["nextfilm"] = dict(nt.CLIPS[nx["clip"]])
        shots_ = ["clip:nextfilm@" + nx.get("at", "0*0.8")]
    tease = dict(chapter=ch, scene="statement", text=nx["line"], title=nx["title"],
                 sub=nx["when"] + (" on " + _FOLLOW[T.BRAND][2][7:] if T.BRAND in _FOLLOW else ""),
                 imgs=shots_ or keep.get("imgs") or [])
    if not tease["imgs"]:
        tease.pop("imgs")
    out = body + [follow, tease]
    if end:
        end = dict(end)
        end["sub"] = nx.get("card") or ((nx["when"] + ": " + nt.TITLE) if nt is not None else end.get("sub", ""))
        out.append(end)
    T.SCRIPT = out


_outro()
