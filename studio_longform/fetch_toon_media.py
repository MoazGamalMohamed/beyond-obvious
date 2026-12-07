# -*- coding: utf-8 -*-
"""Fetch the free, commercially-usable photos used by the cartoon prototype.

The cartoon builder (build_toon.py) is a HYBRID: cartoon scenes carry the
"action" beats (crowd vanishing, gears, lights-out, rock strata) while real
photos carry the beats where a genuine image is strongest (glowing city,
overgrown ruins, Voyager, the golden record). This script collects every
``photo="..."`` query from build_toon.SCRIPT and downloads a license-clean
cover-cropped JPG for each into assets/media/<slug>.jpg (same cache + slug
scheme as fetch_media.py, so lf_media.has()/draw_photo() find them). Missing
photos fall back cleanly to the cartoon scene, so the film always renders.

Run (needs network):  python fetch_toon_media.py
Idempotent: skips images already cached.
"""
import os, sys, json, time
import fetch_media as fm
from build_toon import SCRIPT


def main():
    want = {}
    for d in SCRIPT:
        q = d.get("photo")
        if q:
            want[(q, d.get("src", "auto"))] = fm.slug(q)
    print(f"{len(want)} unique photos to ensure", flush=True)
    cfile = os.path.join(fm.MEDIA, "credits.json")
    credits = json.load(open(cfile)) if os.path.exists(cfile) else {}
    ok = miss = 0
    for (q, src), sl in want.items():
        path = os.path.join(fm.MEDIA, sl + ".jpg")
        if os.path.exists(path):
            ok += 1
            print(f"  have {q}", flush=True)
            continue
        got = fm.fetch_one(q, src)
        if got and fm._save_cover(got[0], path):
            credits[sl] = {"query": q, **got[1]}
            ok += 1
            print(f"  OK  [{got[1]['source']:16s}] {q}", flush=True)
        else:
            miss += 1
            print(f"  MISS {q}  (falls back to the cartoon scene)", flush=True)
        time.sleep(0.3)
    json.dump(credits, open(cfile, "w"), indent=1)
    lines = ["Image credits — all free for commercial use + modification:\n"]
    seen = set()
    for c in credits.values():
        a = c.get("attribution", "")
        if a and a not in seen:
            seen.add(a)
            lines.append("• " + a)
    open(os.path.join(fm.MEDIA, "CREDITS.txt"), "w").write("\n".join(lines))
    print(f"done: {ok} ready, {miss} missing", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
