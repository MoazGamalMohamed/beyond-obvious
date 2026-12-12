# -*- coding: utf-8 -*-
"""fs_learn: let the voice learn HOW TO BE FED each word so that it comes out the way moaz says it.

    python3 -I fs_learn.py "<carrier line>" WORD [more candidate spellings...]

moaz (Dec 12): "I need this to be self independent and self correcting... you still say مية and واحدة incorrectly".
For one script word the voice is given every candidate spelling (vowelled, plain, the ALTS, automatic variants) inside
a short carrier line, each take is heard by the phoneme recogniser, and the word is compared with moaz's own
renderings of that word (private word bank). The spelling that lands closest to him is stored in the private
say_as.json and used by fisabil_tts.build_input from then on. Nothing derived from his voice enters the repo.
"""
import sys, os, json, re
FS = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, FS); os.chdir(FS)
import numpy as np
import fisabil_tts as FT, fs_gate, fs_sound, phonemes
HAR = re.compile("[ً-ْ]")
PRIV = fs_gate.PRIV


def variants(key):
    d = FT.LEX[key][0]; b = HAR.sub("", d); out = [d, b] + list(FT.alts(key))
    out.append(b[:-1] + "ه" if b.endswith("ة") else b)
    for i, c in enumerate(d):                       # one long-vowel letter dropped (short vowel) ...
        if c in "او" and 0 < i < len(d) - 1: out.append(d[:i] + d[i + 1:])
    out.append(d.replace("ّ", ""))                   # ... the shadda dropped / written as a doubled letter
    m = re.search("([^\u064b-\u0652])([\u064e-\u0650]?)ّ([\u064e-\u0650]?)", d)      # letter (+vowel) + shadda (+vowel)
    if m: out.append(d.replace(m.group(0), m.group(1) + "ْ" + m.group(1) + (m.group(2) or m.group(3))))
    seen = []
    for x in out:
        if x and x not in seen: seen.append(x)
    return seen


def learn(tts, S, NAT, spk, prm, line, key, extra=(), takes=int(os.environ.get("FS_LEARN_TAKES", "2")), tmp="/tmp/fs_learn", his_clip=None):
    os.makedirs(tmp, exist_ok=True)
    toks, tg, cons, brk = FT.line_targets(line)
    wi = next(j for j, t in enumerate(toks) if FT.lex_key(t) == key); target = tg[wi]
    refs = NAT.bank.get(target, [])
    his_ipa = phonemes.phones(his_clip).split() if his_clip else None     # moaz reading this very line
    if len(refs) < 2 and not his_ipa: return None, []
    base = FT.build_input(line, {wi: "diac"}); res = []
    saved = FT.SAY_AS.pop(key, None)
    dflt = FT.build_input(line, {wi: "diac"})
    cur = [t for t in dflt.split() if HAR.sub("", t).strip("،.؟!…:") == HAR.sub("", FT.LEX[key][0])][0].strip("،.؟!…:")
    for c in variants(key) + [x for x in extra if x]:
        ds = []
        for k in range(takes):
            p = f"{tmp}/c.wav"; tts.synthesize(dflt.replace(cur, c, 1), speaker=spk, output=p, params=prm, normalize=False)
            per, _ = fs_gate.split_words(tg, fs_gate.hear_t(S, p))
            d3 = sorted(fs_gate.dist(fs_gate.vsig(per[wi]), fs_gate.vsig(r)) for r in refs)[:3]
            sc = float(np.mean(d3)) if d3 else 0.0; ipa = phonemes.phones(p)
            if his_ipa: sc += 6.0 * FT._lev(ipa.split(), his_ipa) / max(1, len(his_ipa))    # second listener, whole line vs his
            ds.append((sc, " ".join(per[wi]) + " | " + ipa))
        res.append((round(float(np.mean([x[0] for x in ds])), 2), c, [x[1] for x in ds]))
        print(f"   {c}: {res[-1][0]}  heard {res[-1][2]}", flush=True)
    res.sort()
    return res[0], res


if __name__ == "__main__":
    import torch; torch.set_num_threads(4)
    from voicetut_tts import VoiceTutTTS, GenerationParams
    from fisabil_eps import VOICE
    tts = VoiceTutTTS.from_pretrained(device="cpu", dtype="bfloat16", language="arz")
    S = fs_sound.Sound(); NAT = fs_gate.Native(); prm = GenerationParams(num_step=32, guidance_scale=2.2, speed=1.0)
    p = os.path.join(PRIV, "say_as.json"); table = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    jobs = json.loads(sys.argv[1]) if sys.argv[1].startswith("[") else [[sys.argv[1], sys.argv[2], sys.argv[3:]]]
    for job in jobs:
        line, key, extra = job[:3]; clip = job[3] if len(job) > 3 else None
        print("WORD", key, "| moaz:", [" ".join(r) for r in NAT.bank.get(FT.line_targets(line)[1][[FT.lex_key(t) for t in FT.line_targets(line)[0]].index(key)], [])[:6]], flush=True)
        best, res = learn(tts, S, NAT, VOICE["P"], prm, line, key, extra, his_clip=clip)
        if best and key in FT.FIRST_MODE:
            print("SKIP", key, "- moaz already ruled on this word (FIRST_MODE)"); continue
        if best:
            table[key] = best[1]; json.dump(table, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
            print("BEST", key, "->", best[1], best[0], flush=True)
