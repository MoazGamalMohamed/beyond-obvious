#!/usr/bin/env python3
"""Is every line of an episode ready to render? One answer per code, from the stored takes (gpu_takes_d16/<CODE>/L??.json).

    python3 fs_ready_check.py FS-B23 FS-P043 ...        (or --upcoming schedule.json)

A code is READY only when: every script line HAS a take (a missing folder is "NO TAKES", never a pass), the take was
voiced from today's wording, the package gate's hard flags are clear, and today's word rules (fs_word_rules) find nothing.
Lines with moaz's ear_ok are accepted. Jan 2 2027: written after a missing folder was read as "passes"."""
import sys, os, re, json, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
import fisabil_tts as FT, fs_gate, fs_second, fs_word_rules as W
from fisabil_eps import EPS


OUTRO = "اشترك، كل يوم معلومة ممكن تنقذ بيها حد بتحبه."      # one shared take, approved by moaz's ear (Jan 1 04:25Z)


def rushed(j):
    if any("dip" in str(h) and "اللي" in str(h) for h in j.get("hes", [])):
        return True
    return any(float(m.group(1)) >= 32 for h in j.get("hes", []) for m in [re.search(r"rushed: (\d+) phones/s", str(h))] if m)


def hard(j):                                     # same test as fs_gate_package._hard, with the reasons
    out = []
    for k in ("ear_bad", "heavy_bad", "voice_bad"):
        if j.get(k): out.append(f"{k}={j[k]}")
    if rushed(j): out.append("rushed/dip " + str([h for h in j.get("hes", []) if "rushed" in str(h) or "dip" in str(h)])[:80])
    for f in j.get("sound", []):
        if len(f) > 1 and (f[1] in ("heavy_light", "unlike_moaz") or
                           (f[1] == "not_like_moaz" and len(f) > 2 and float(str(f[2]).rsplit("distance ", 1)[-1].rstrip(")")) >= 1.0)):
            out.append(f"{f[0]} {f[1]}")
    return out


def rules(c, i, j):
    text = EPS[c]["lines"][i][1]
    toks, tg, cons, brk = FT.line_targets(text)
    per, _ = fs_gate.split_words(tg, j["phones"].split())
    bad = []
    for n, t in enumerate(toks):
        if n < len(per) and n < len(tg):
            bad += [r for r in W.check(t, tg[n], per[n], n in brk, n > 0 and (n - 1) not in brk)
                    if fs_second.confirmed(r, t, per, n, j.get("ipa"), j.get("heard"))]
            b = FT.bare(t).strip("،,.؟!…:«»")
            if b.endswith("ة") and re.sub("[\u064b-\u0652]", "", tg[n]).endswith("ت") and per[n]:      # construct: the taa is said
                T = {"t", "tt", "T", "TT", "d", "dd"}
                if not (set(per[n][-2:]) & T) and not (n + 1 < len(per) and per[n + 1] and per[n + 1][0] in T):
                    bad.append(f"{b}: construct t missing ({' '.join(per[n])})")
    return bad


def check(c, root="gpu_takes_d16"):
    """-> (state, {line: [reasons]})"""
    if c not in EPS: return "NO SCRIPT", {}
    L = EPS[c]["lines"]; bad = {}
    if not glob.glob(f"{root}/{c}/L??.json"): return "NO TAKES", {i: ["no take"] for i in range(len(L))}
    for i, l in enumerate(L):
        p = f"{root}/{c}/L{i:02d}.json"
        if not os.path.exists(p): bad[i] = ["no take"]; continue
        j = json.load(open(p, encoding="utf-8"))
        if j.get("ear_ok") or (c.startswith("FS-P") and l[1].strip() == OUTRO and j["text"].strip() == OUTRO): continue
        if j["text"].strip() != l[1].strip(): bad[i] = ["old wording"]; continue
        r = hard(j)
        try: r += rules(c, i, j)
        except KeyError as e: r.append(f"no LEX key {e}")
        if r: bad[i] = r
    return ("READY" if not bad else "FIX"), bad


if __name__ == "__main__":
    codes = [a if a.startswith("FS-") else "FS-" + a for a in sys.argv[1:] if not a.startswith("--")]
    res = {}
    for c in codes:
        st, bad = check(c); res[c] = dict(state=st, bad=bad)
        print(f"{c} {st} " + (f"{sorted(bad)}" if bad else ""))
        if "--why" in sys.argv:
            for i in sorted(bad): print(f"    L{i} {EPS[c]['lines'][i][0]} {EPS[c]['lines'][i][1]}\n        {bad[i]}")
    json.dump(res, open("/tmp/ready.json", "w"), ensure_ascii=False, indent=1)
