#!/usr/bin/env python3
"""Use a near-miss take that today's gate passes, instead of voicing the line again.

    python3 fs_promote_cands.py [--write] FS-B31 FS-A32 ...

fs_swap keeps the 3 best takes of a failed line in gpu_takes_d16/<CODE>/_cands/L??_c?.json|wav (voice held, natural
pace). When a wrong reference or rule is corrected later, one of them may be clean. For every line fs_ready_check
refuses, each stored near-miss of the CURRENT wording is judged again from its stored phones: the bank flags with
today's fs_gate, the package gate's hard flags, today's word rules. Clean ones are listed; --write installs the best
(lowest score) and keeps the old take in _before_swap/, like fs_swap does."""
import sys, os, json, glob, re, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
import fs_ready_check as RC, fs_rejudge as RJ
from fisabil_eps import EPS
write = "--write" in sys.argv; strip = RJ.strip; n = 0


for c in [a if a.startswith("FS-") else "FS-" + a for a in sys.argv[1:] if not a.startswith("--")]:
    st, bad = RC.check(c)
    for i in sorted(bad):
        text = EPS[c]["lines"][i][1]; good = []
        for p in sorted(glob.glob(f"gpu_takes_d16/{c}/_cands/L{i:02d}_c?.json")):
            j = json.load(open(p, encoding="utf-8"))
            if "phones" not in j or strip(" ".join(w[0] for w in j.get("words", []))) != strip(text): continue
            j["text"] = text; j, _gone = RJ.rejudge(text, j); why = RC.hard(j) + RC.rules(c, i, j)
            if "--why" in sys.argv: print(f"   {c} L{i} {os.path.basename(p)} score {j['score']} {why or 'CLEAN'} pauses {j.get('pauses')}")
            # a breath where the script itself has … . ! ؟ is how the line is meant to be read; any other gap blocks
            gaps = [g for g in j.get("pauses") or [] if not (g.get("kind") == "after punctuation" and g.get("gap", 9) <= 0.5)]
            if not why and not gaps: good.append((j["score"], p, j))
        if not good: continue
        s, p, j = min(good, key=lambda g: g[0]); n += 1; print(f"{c} L{i}: {os.path.basename(p)} is clean (score {s}, {len(good)} clean)", text)
        if write:
            d = f"gpu_takes_d16/{c}"; bk = f"{d}/_before_swap"; os.makedirs(bk, exist_ok=True); old = {}
            for ext in ("wav", "json"):
                if os.path.exists(f"{d}/L{i:02d}.{ext}"): shutil.copy(f"{d}/L{i:02d}.{ext}", f"{bk}/L{i:02d}.{ext}")
            if os.path.exists(f"{d}/L{i:02d}.json"): old = json.load(open(f"{d}/L{i:02d}.json", encoding="utf-8"))
            shutil.copy(p[:-5] + ".wav", f"{d}/L{i:02d}.wav"); j["i"] = i
            j.setdefault("model", old.get("model")); j.setdefault("swaps", []).append({"words": ["*"], "donor": p, "why": "near-miss re-judged"})
            json.dump(j, open(f"{d}/L{i:02d}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(n, "lines", "installed" if write else "can be fixed from stored takes")
