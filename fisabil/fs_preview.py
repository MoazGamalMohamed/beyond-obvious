# -*- coding: utf-8 -*-
"""فى سبيل العلم — VISUAL preview (no voice needed).

Renders an episode's cover (frame 0 = curiosity-gap header + hook) and a storyboard
contact sheet (3 frames per line) using a SYNTHETIC per-line timeline (word durations
estimated from length). This lets the visuals be reviewed and QA'd (clipped text,
glyph issues, topical emoji on the right word, number slams) before the real voice
exists. The final render still uses fs_story with the verified voice.

    python -I fs_preview.py FS-A89 out/preview/FS-A89     # writes cover.png + sheet.png

Nothing here voices or touches the pronunciation gate; the timing is a placeholder.
"""
import os, sys, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fs_story as S
from fisabil_eps import EPS, MODS


def _word_dur(w):
    n = len(S.MS.bare(w)) if hasattr(S.MS, "bare") else len(w)
    return min(0.9, max(0.22, 0.14 + 0.055 * n))


class PreviewTL:
    """a stand-in for fs_story.TL built from estimated word times (no audio)."""
    def __init__(self, ep, tail, lead_in=0.12):
        self.lines = []
        t = lead_in
        step = 0.03
        for who, text, o in ep["lines"]:
            ws = [w for w in text.split() if w.strip()]
            start = t
            wt = []
            for w in ws:
                d = _word_dur(w)
                wt.append((w, t, t + d))
                t += d
            dur = max(0.5, t - start)
            # a mild synthetic mouth envelope so the character looks alive
            m = int(dur / step) + 1
            env = (0.55 + 0.4 * np.abs(np.sin(np.arange(m) * 0.9))).astype(np.float32)
            self.lines.append(dict(who=who, id=o.get("id", "l"), text=text, start=start,
                                   end=start + dur, dur=dur, env=env, step=step, words=wt))
            t += S.turn_gap(text)
        self.duration = t - S.turn_gap(ep["lines"][-1][1]) + tail

    def mouth(self, who, t):
        for ln in self.lines:
            if ln["who"] == who and ln["start"] <= t < ln["end"]:
                idx = int((t - ln["start"]) / ln["step"])
                if 0 <= idx < len(ln["env"]):
                    return min(1.0, ln["env"][idx] * 1.2)
        return 0.0

    def shot(self, t):
        i = 0
        for k, ln in enumerate(self.lines):
            if t >= ln["start"] - 0.0001:
                i = k
        return i


def setup_preview(key, fast=True):
    S._KEY, S._EP, S._MOD = key, EPS[key], MODS[key]
    S._CFG = dict(S.PRESET, ss=1.0, mblur=1) if fast else S.PRESET
    # preview lints only what WE author on screen (HEADER + stickers/labels/numbers); spoken-line masri is the
    # voice thread's gate and must not block a visual preview.
    probs = [f"'{x}': {p}" for x in [S._MOD.HEADER] + list(S._MOD.SCREEN_TEXT) for p in S.MS.lint(x)]
    if probs:
        raise SystemExit("on-screen text not clean masri:\n  " + "\n  ".join(probs))
    S._TL = PreviewTL(S._EP, getattr(S._MOD, "TAIL", 1.4))


def render_silent(out_mp4):
    """a SILENT motion preview (synthetic timing) so the staging + animation can be judged before the voice exists.
    Encodes the video directly and muxes a silent track (no loudnorm — it fails on pure silence)."""
    import multiprocessing as mp, subprocess
    fps = S._CFG["fps"]; n = int(S._TL.duration * fps); tmp_v = out_mp4 + ".v.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                          "-s", f"{S.W}x{S.H}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "slow",
                          "-tune", "animation", "-crf", S._CFG["crf"], "-pix_fmt", "yuv420p",
                          "-movflags", "+faststart", tmp_v], stdin=subprocess.PIPE)
    with mp.get_context("fork").Pool(int(os.environ.get("WK", "4"))) as pool:
        for fr in pool.imap(S._frame, range(n), chunksize=2):
            p.stdin.write(fr)
    p.stdin.close(); assert p.wait() == 0
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp_v, "-f", "lavfi",
                    "-i", "anullsrc=r=48000:cl=stereo", "-c:v", "copy", "-c:a", "aac", "-b:a", "64k",
                    "-shortest", "-movflags", "+faststart", out_mp4], check=True)
    os.remove(tmp_v)
    print(f"[silent preview] {S._TL.duration:.1f}s {n} frames -> {out_mp4}")


def main():
    key, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    setup_preview(key, fast=not os.environ.get("HQ"))
    S.frame_png(0.0, os.path.join(outdir, "cover.png"))
    S.sheet(os.path.join(outdir, "sheet.png"))
    if os.environ.get("MP4"):
        render_silent(os.path.join(outdir, key + "_silent.mp4"))
    print(f"[{key}] preview -> {outdir}  dur~{S._TL.duration:.1f}s  lines={len(S._TL.lines)}")


if __name__ == "__main__":
    main()
