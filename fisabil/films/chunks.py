# -*- coding: utf-8 -*-
"""Film voice chunks (SOUND FIRST, moaz Dec 8-9): each chapter of films/FS_Fnn.py is voiced and gated like a short.

Code FS-F<film><chapter>: FS-F0100 = film 1 cold open, FS-F0101 = chapter c1, ..., FS-F0108 = end. The chunk reuses the
whole short toolchain (fisabil_vo takes, vo_gate, careful listener, voice-id, moaz's reading via native_ref), but it is
never rendered as a short: the film engine assembles the verified chapter audio later. The chunk's lines are exactly the
chapter's SCRIPT lines, in order, so a script edit only re-voices the chapter it touches.
"""
import glob
import importlib.util
import os
import types

HERE = os.path.dirname(os.path.abspath(__file__))


def film_modules():
    for path in sorted(glob.glob(os.path.join(HERE, "FS_F[0-9][0-9].py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        yield int(os.path.basename(path)[4:6]), m


def chunks():
    """-> {code: module-like namespace} for every chapter of every film."""
    from fs_auto import build, lines, music
    out = {}
    for n, film in film_modules():
        for k, (ch, title) in enumerate(film.CHAPTERS):
            rows = [r for r in film.SCRIPT if r[0] == ch]
            if not rows:
                continue
            code = f"FS-F{n:02d}{k:02d}"
            _m, _c = music("Investigations")
            ep = dict(code=code, kind="فيلم", title=title or film.TITLE, hook=title or film.TITLE, music=_m, credit=_c,
                      lines=lines(*[(r[1], r[2]) for r in rows]))
            beats = [dict(shot="scene", bg="sky", who=r[1]) for r in rows]
            shots, trans, sfx, screen = build(ep, beats)
            out[code] = types.SimpleNamespace(EP=ep, HEADER=title or film.TITLE, TAIL=0.5, CAPTION=film.TITLE,
                                              PIN=getattr(film, "COMMENT", film.TITLE), SHOTS=shots, TRANS=trans,
                                              SFX=sfx, SCREEN_TEXT=screen, FILM=n, CHAPTER=ch)
    try:                                               # cinematic line: sound-only chunks FS-F90nn (films/cine_voice.py)
        import cine_voice
        CINE = cine_voice.CINE
        # FS-F91nn = the same lines again for a GPU fast-lane run (cine_voice.GPU_COPY), so a slow CPU run of
        # FS-F90nn and the GPU run never write the same files; whichever verifies first is used
        todo = [(f"FS-F90{k:02d}", c) for k, c in sorted(CINE.items())] + \
               [(f"FS-F91{k:02d}", CINE[k]) for k in getattr(cine_voice, "GPU_COPY", []) if k in CINE]
        for code, c in todo:
            k = int(code[-2:])
            _m, _c = music("Investigations")
            ep = dict(code=code, kind="سينما", title=c["title"], hook=c["title"], music=_m, credit=_c,
                      lines=lines(*[("P", t) for t in c["lines"]]))
            beats = [dict(shot="scene", bg="sky", who="P") for _ in c["lines"]]
            shots, trans, sfx, screen = build(ep, beats)
            out[code] = types.SimpleNamespace(EP=ep, HEADER=c["title"], TAIL=0.5, CAPTION=c["title"],
                                              PIN=c.get("comment", c["title"]), SHOTS=shots, TRANS=trans,
                                              SFX=sfx, SCREEN_TEXT=screen, FILM=90, CHAPTER=f"cine{k}")
    except Exception as e:                             # a broken cine script must never stop the films
        print("cine voice chunks not loaded:", e)
    return out
