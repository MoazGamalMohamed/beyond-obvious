# -*- coding: utf-8 -*-
"""No step back (moaz Dec 17 18:56Z: "always improve please, we don't wanna take step back").

    python fs_noregress.py OLD_DIR NEW_DIR      # OLD = the takes of the last sample moaz heard, NEW = the next sample

Before a new sample goes out:
  * a line whose audio did not change is identical (nothing to judge);
  * a changed line is heard by the gate's own listener, old and new, word by word: every word that passed the word
    rules (fs_word_rules: hundreds damma, بدو, موجة, غرّق, ماراثون...) and the construct t in the old take must still
    pass in the new one, and no word may lose consonants or vowels it had (an eaten / cut word);
  * the changed line keeps the episode's pace (fs_pace, the same tolerance the swaps use).
Prints FIXED (flagged before, clean now), STEP BACK (clean before, flagged now) per word; exit 1 on any step back.
"""
import glob
import re
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def word_flags(S, path, text):
    import fisabil_tts as FT, fs_gate, fs_word_rules as WR
    toks, tg, cons, _b = FT.line_targets(text.replace(":", "،"))
    per = fs_gate.split_words(tg, fs_gate.hear_t(S, path))[0]
    out = {}
    for k, t in enumerate(toks):
        p = per[k] if k < len(per) else []
        bad = list(WR.check(t, tg[k], p, k in _b))
        if FT.bare(tg[k]).endswith("ت") and k in cons and p and not {"t", "T", "tt", "TT"} & set(p):
            bad.append("construct t missing")
        out[k] = (t, p, bad)
    return out


def changed_span(ow, nw):
    """(t0, t1) in the OLD take's time where the audio differs; outside it the samples are identical, so any word
    there is the same sound and a different reading of it is listener noise (P038 L0: «على» 3 words before the cut)."""
    import soundfile as sf
    a, sr = sf.read(ow, dtype="float32"); b, sr2 = sf.read(nw, dtype="float32")
    if sr != sr2:
        return 0.0, len(a) / sr
    n = min(len(a), len(b))
    d = (abs(a[:n] - b[:n]) > 0.01).nonzero()[0]          # 1-LSB re-quantisation is not a change
    i0 = int(d[0]) if len(d) else n
    e = (abs(a[::-1][:n] - b[::-1][:n]) > 0.01).nonzero()[0]
    j = int(e[0]) if len(e) else n
    return i0 / sr, (len(a) - j) / sr


def same_audio(a, b, sr, t0, t1, reach=0.5):
    """the OLD word [t0, t1] is in the new take as the very same samples (at any shift: an edit earlier in the line
    moves everything after it). True means nothing about this word changed."""
    import numpy as np
    i0, i1 = int(t0 * sr), int(t1 * sr)
    if i1 - i0 < 64 or i1 > len(a): return False
    m = (i0 + i1) // 2; anc = a[m - 16:m + 16]
    lo, hi = max(0, m - 16 - int(reach * sr)), min(len(b) - 32, m - 16 + int(reach * sr))
    if hi <= lo: return False
    win = np.lib.stride_tricks.sliding_window_view(b[lo:hi + 32], 32)
    for k in np.where(np.abs(win - anc).max(1) < 0.01)[0]:
        off = lo + k - (m - 16)
        if 0 <= i0 + off and i1 + off <= len(b) and np.abs(b[i0 + off:i1 + off] - a[i0:i1]).max() < 0.01:
            return True
    return False


def main(old, new):
    import fs_sound, fs_pace, fs_swap
    S = fs_sound.Sound()
    med = fs_pace.median_rate(fs_pace.takes(new))
    step_back = 0
    for nw in sorted(glob.glob(os.path.join(new, "L??.wav"))):
        L = os.path.basename(nw)[:3]
        ow = os.path.join(old, L + ".wav")
        if os.path.exists(ow) and open(ow, "rb").read() == open(nw, "rb").read():
            continue
        text = json.load(open(nw[:-4] + ".json"))["text"]
        if not os.path.exists(ow):
            print(f"{L}: new line (no old take)"); continue
        a, b = word_flags(S, ow, text), word_flags(S, nw, text)
        oj, nj = json.load(open(ow[:-4] + ".json")), json.load(open(nw[:-4] + ".json"))
        done = {json.dumps(x, ensure_ascii=False, sort_keys=True) for x in oj.get("swaps", [])}
        norm = lambda w: re.sub("[أإآ]", "ا", fs_swap.bare(w))       # «اللي» in a swap = the token «إِللِّي»
        swapped = {norm(w) for x in nj.get("swaps", []) if json.dumps(x, ensure_ascii=False, sort_keys=True) not in done
                   for w in x.get("words", [])}
        whole = "*" in swapped
        # Dec 18 (T003 v7): a re-swap of the same words from the same base writes a swap record identical to the
        # one the old take had (same words, donor path, say), so it was not seen as new and the fresh «بالظبط» was
        # judged sound by sound against the old one ("lost" the stray I after the final ṭ). A word named in any swap
        # of the new take whose audio is not the same samples is new audio.
        swapped |= {norm(w) for x in nj.get("swaps", []) for w in x.get("words", [])
                    if json.dumps(x, ensure_ascii=False, sort_keys=True) in done} - {"*"}
        import soundfile as sf
        oa_, osr = sf.read(ow, dtype="float32"); na_, _ = sf.read(nw, dtype="float32")
        ow_words = oj.get("words") or []
        same = {k for k, w in enumerate(ow_words)
                if not whole and same_audio(oa_, na_, osr, w[1] + 0.01, w[2] - 0.01)}    # the very same samples as before
        if whole:     # the line was voiced again: every word must have passed the gate in the new take
            hard = [x for x in nj.get("sound", []) if x[1] in fs_swap.HARD] + nj.get("ear_bad", []) + nj.get("heavy_bad", [])
            if hard or nj.get("voice_bad"):
                print(f"{L} STEP BACK  re-voiced line carries gate flags: {hard or nj.get('voice_bad')}"); step_back += 1
        for k, (t, p_old, bad_old) in a.items():
            _t, p_new, bad_new = b[k]
            if k in same and len(ow_words) == len(a):
                continue      # identical audio: nothing changed in this word
            if bad_old and not bad_new:
                print(f"{L} FIXED      «{t}»: {bad_old} -> clean ({' '.join(p_new)})")
            elif bad_new and not bad_old:
                print(f"{L} STEP BACK  «{t}»: clean -> {bad_new} ({' '.join(p_new)})"); step_back += 1
            elif whole or norm(t) in swapped or not (p_old and p_new):
                continue      # new audio for this word: judged by the rules above and the gate, not sound by sound
            elif len(fs_swap._cons(p_new)) < len(fs_swap._cons(p_old)) or \
                    (fs_swap._eaten(fs_swap._vows(p_old), fs_swap._vows(p_new), -1)
                     and fs_swap._eaten(fs_swap._vows(p_old), fs_swap._vows(p_new), +1)):
                # the SAME audio around a splice: a shorter or missing sound is an eaten word (T003 «بيه» b ii -> b i)
                print(f"{L} STEP BACK  «{t}» lost a sound: «{' '.join(p_old)}» -> «{' '.join(p_new)}»"); step_back += 1
        if med:
            # Dec 18 (T003 v6 L09): only the speech runs that hold NEW audio are judged. The untouched «القصة الجاية
            # هتصدمك» (same samples as v5) read +13% in v5 and +19% now: the listener counts phones differently on
            # the same audio and the episode median moved with other lines. The same audio cannot be a step back.
            sw = [(w[1], w[2]) for w in (nj.get("words") or []) if norm(w[0]) in swapped]
            lo_, hi_ = (min(x[0] for x in sw) - 0.2, max(x[1] for x in sw) + 0.2) if sw and not whole else (-1, 1e9)
            d = max((abs(fs_pace.off(r, med)) for t0, t1, r in fs_pace.runs(nw)
                     if t1 - t0 >= fs_pace.MIN_RUN and t1 > lo_ and t0 < hi_), default=0)
            if d > fs_pace.TOL:
                print(f"{L} STEP BACK  pace {d:+.0%} off the episode ({med:.1f} phones/s)"); step_back += 1
        print(f"{L}: changed, judged")
    print("NO STEP BACK" if not step_back else f"{step_back} STEP BACK(S): do not send")
    return 1 if step_back else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
