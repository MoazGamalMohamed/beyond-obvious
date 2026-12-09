# -*- coding: utf-8 -*-
"""Audit every voiced Fi Sabil line against the LOCKED identities (eg_voicelock) + the pitch rules (eg_voiceid).

  python fs_voice_audit.py [CODE ...]      -> voice_audit.json (code -> [line problems]) + a printed summary
Every shipped line (vo/<code>.json "wav") is judged; also its untouched take ("raw_wav") when it differs, so a line
whose only problem is the old pitch re-shaping can ship as its own take (fs_make rerender) without new voicing.
"""
import glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ.setdefault("OMP_NUM_THREADS", "4")
import eg_voiceid as VID


def _p(path):
    return path if os.path.exists(path) else os.path.join(HERE, "vo", os.path.basename(path))


def audit(codes=None):
    out = {}
    files = sorted(f for f in glob.glob(os.path.join(HERE, "vo", "FS-*.json")) if not f.endswith("_words.json"))
    for f in files:
        code = os.path.basename(f)[:-5]
        if codes and code not in codes:
            continue
        rows = []
        for m in json.load(open(f, encoding="utf-8")):
            w = _p(m["wav"])
            if not os.path.exists(w):
                rows.append(dict(i=m["i"], who=m["who"], problems=["no audio"])); continue
            pr = VID.check(w, m["voice"])
            raw = _p(m.get("raw_wav", m["wav"]))
            raw_pr = VID.check(raw, m["voice"]) if pr and os.path.exists(raw) and raw != w else None
            rows.append(dict(i=m["i"], who=m["who"], voice=m["voice"], flow=m.get("flow"), problems=pr,
                             raw_problems=raw_pr, text=m["text"]))
        out[code] = rows
        nb = [r for r in rows if r["problems"]]
        print(code, "OK" if not nb else f"{len(nb)} line(s): " + " | ".join(
            f"L{r['i']} {r['problems'][0]}" for r in nb), flush=True)
    return out


if __name__ == "__main__":
    res = audit(set(sys.argv[1:]) or None)
    dst = os.path.join(HERE, "voice_audit.json")
    old = json.load(open(dst, encoding="utf-8")) if os.path.exists(dst) and len(sys.argv) > 1 else {}
    old.update(res)
    json.dump(dict(sorted(old.items())), open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    bad = {c: [r for r in rows if r["problems"]] for c, rows in old.items()}
    bad = {c: v for c, v in bad.items() if v}
    print(f"\n{sum(len(v) for v in bad.values())} line(s) in {len(bad)} of {len(old)} voiced items fail the voice lock "
          f"(VID {VID.VERSION})")
