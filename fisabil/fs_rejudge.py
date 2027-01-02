#!/usr/bin/env python3
"""Judge STORED takes again with today's gate, from what each take already carries (no voice model, no audio).

    python3 fs_rejudge.py [--write] 'FS-B31' 'FS-T0*' ...        (also the _cands/ near-misses with --cands)

Two corrections of the gate itself (Jan 2 2027), measured on moaz's own readings:
  1. word bank: a word whose every stored rendering is a mis-hearing is also compared with its own vowelled spelling
     (fs_gate.Native.spelling_ref);
  2. "ة said as -t" and "last consonant not heard" need the second listener not to contradict the first (fs_second).
Only those flags can change. A cleared one is listed in the take ("bank_fixed", "second_ok"); everything else in the take
stays, and a flag with any other cause stays."""
import sys, os, json, glob, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
import fisabil_tts as FT, fs_gate as G, fs_word_rules as W, fs_second as X, fs_ear
from fisabil_eps import EPS
NAT = G.Native(); SP = ("unlike_moaz", "not_like_moaz")
strip = lambda s: re.sub(r"[^\u0621-\u064a\s]", "", re.sub("[\u064b-\u0652]", "", s)).split()


def by_ear(text, heard):
    """the words the three transcripts refuse (fs_ear.judge without listening again)"""
    per = {}; sw = []
    for k, h in heard.items():
        sw, errs = fs_ear.align(text, h); per[k] = [fs_ear.word_ok(e) for e in errs]
    return [w for i, w in enumerate(sw) if sum(bool(per[k][i][0]) for k in per) < min(2, len(per))]


def rejudge(text, j):
    """-> (take with today's flags, [what was cleared])"""
    toks, tg, cons, brk = FT.line_targets(text); gone = []
    syms = j["phones"].split(); per, _ = G.split_words(tg, syms)
    if any(len(f) > 2 and f[1] in SP for f in j.get("sound", [])):
        fl, _ = G.sound_flags(tg, X.without_habit_t(toks, tg, syms, j.get("ipa")), NAT); new = {f[1]: [f[1], f[2], f[3]] for f in fl if f[2] in SP}; out = []
        for f in j["sound"]:
            if len(f) > 2 and f[1] in SP:
                if f[0] in new: out.append(new[f[0]])
                else: gone.append(("bank", f[0]))
            else: out.append(f)
        j["sound"] = out
    if j.get("ear_bad") and j.get("ipa") and j.get("heard"):
        left = list(j["ear_bad"]); ear = by_ear(text, j["heard"])
        for n, t in enumerate(toks):
            b = FT.bare(t).strip("؟!.،…")
            if n >= len(per) or b not in left or any(FT.bare(x).strip("؟!.،…") == b for x in ear): continue
            why = W.check(t, tg[n], per[n], n in brk, n > 0 and (n - 1) not in brk)
            no = [r for r in why if not X.confirmed(r, t, per, n, j["ipa"], j["heard"])]
            if no and len(no) == len(why) and left.count(b) <= len(no):        # nothing else spoke against this word
                left = [x for x in left if x != b]; gone.append(("second", b))
        j["ear_bad"] = left
    return j, gone


if __name__ == "__main__":
    write = "--write" in sys.argv; n = 0
    for pat in [a for a in sys.argv[1:] if not a.startswith("--")]:
        for p in sorted(glob.glob(f"gpu_takes_d16/{pat}/L??.json") + (glob.glob(f"gpu_takes_d16/{pat}/_cands/L??_c?.json") if "--cands" in sys.argv else [])):
            c = p.split("/")[1]; i = int(re.search(r"/L(\d\d)", p).group(1))
            if c not in EPS or i >= len(EPS[c]["lines"]): continue
            j = json.load(open(p, encoding="utf-8")); text = EPS[c]["lines"][i][1]
            if "phones" not in j or strip(" ".join(w[0] for w in j.get("words", []))) != strip(text): continue
            try: j, gone = rejudge(text, j)
            except KeyError: continue
            if gone:
                n += 1; print(c, p.split("/", 2)[2], "cleared:", gone, "| left:", j.get("ear_bad"), [(f[0], f[1]) for f in j["sound"]])
                if write:
                    j["bank_fixed"] = sorted(set(j.get("bank_fixed", []) + [w for k, w in gone if k == "bank"]))
                    j["second_ok"] = sorted(set(j.get("second_ok", []) + [w for k, w in gone if k == "second"]))
                    json.dump(j, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(n, "takes changed" if write else "takes would change")
