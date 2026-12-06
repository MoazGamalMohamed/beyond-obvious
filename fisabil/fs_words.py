# -*- coding: utf-8 -*-
"""Word timings for karaoke captions + word-synced visual beats.
For every VO line: faster-whisper word timestamps on the chosen take, aligned (DP on an Egyptian letter fold)
to the SCRIPT words, so captions always show the script spelling while timing comes from the real audio.
Words whisper missed are interpolated by letter count between their aligned neighbours.
Usage: python -I fs_words.py A|B   ->  vo/<code>_words.json  [[ [word, t0, t1], ... ] per line]
"""
import os, shutil, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fisabil_eps import EPS
import fs_prosody as P
import fisabil_tts as FT
from eg_lexicon import LEX, AMBIG
from eg_vowels import check_line
from phonemes import phones

HERE = os.path.dirname(os.path.abspath(__file__))
HAR = re.compile("[ً-ْٰـ]")
FOLD = str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ى": "ي", "ة": "ه", "ث": "س", "ذ": "ز", "ظ": "ض", "ق": "ا", "ء": "ا",
                      "ؤ": "ا", "ئ": "ا"})


def fold(w):
    return re.sub(r"[^ء-ي]", "", HAR.sub("", w)).translate(FOLD)


def script_words(text):
    return [w for w in text.replace("…", " ").split() if fold(w)]


def script_beats(text):
    """the punctuation that follows each script word in the ORIGINAL text ('…' included) -> for pause tightening."""
    out = []
    for tok in text.split():
        parts = tok.split("…")
        for k, p in enumerate(parts):
            if fold(p):
                out.append(p + ("…" if k < len(parts) - 1 else ""))
    return out


def _lev(a, b):
    d = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, cb in enumerate(b, 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (ca != cb))
    return d[-1]


def align_words(script, heard):
    """script: [str]; heard: [(str,t0,t1)] -> [(word,t0,t1)] one per script word."""
    n, m = len(script), len(heard)
    fs = [fold(w) for w in script]; fh = [fold(h[0]) for h in heard]
    cost = lambda i, j: _lev(fs[i], fh[j]) / max(1, len(fs[i]), len(fh[j]))
    INF = 1e9; D = [[INF] * (m + 1) for _ in range(n + 1)]; B = [[None] * (m + 1) for _ in range(n + 1)]; D[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            if i and D[i - 1][j] + 0.7 < D[i][j]:
                D[i][j] = D[i - 1][j] + 0.7; B[i][j] = "d"
            if j and D[i][j - 1] + 0.7 < D[i][j]:
                D[i][j] = D[i][j - 1] + 0.7; B[i][j] = "i"
            if i and j and D[i - 1][j - 1] + cost(i - 1, j - 1) < D[i][j]:
                D[i][j] = D[i - 1][j - 1] + cost(i - 1, j - 1); B[i][j] = "s"
    i, j, match = n, m, {}
    while i or j:
        b = B[i][j]
        if b == "s":
            if cost(i - 1, j - 1) < 0.75:
                match.setdefault(i - 1, []).append(j - 1)
            i -= 1; j -= 1
        elif b == "d":
            i -= 1
        else:
            j -= 1
    times = [None] * n
    for i, js in match.items():
        times[i] = (min(heard[j][1] for j in js), max(heard[j][2] for j in js))
    return times


def fill(script, times, t_start, t_end):
    """interpolate missing words by letter count between known anchors."""
    n = len(script); out = list(times)
    k = 0
    while k < n:
        if out[k] is not None:
            k += 1; continue
        a = k
        while k < n and out[k] is None:
            k += 1
        lo = out[a - 1][1] if a > 0 else t_start
        hi = out[k][0] if k < n else t_end
        L = [len(fold(script[q])) + 1 for q in range(a, k)]; tot = sum(L); c = lo
        for q, l in zip(range(a, k), L):
            d = (hi - lo) * l / tot; out[q] = (c, c + d); c += d
    return out


def run(key):
    from faster_whisper import WhisperModel
    import soundfile as sf
    import numpy as np
    ep = EPS[key]; code = ep["code"]
    meta = json.load(open(os.path.join(HERE, "vo", code + ".json")))
    wm = WhisperModel("small", device="cpu", compute_type="int8")
    res = []
    for (who, text, o), m in zip(ep["lines"], meta):
        raw = m.get("raw_wav", m["wav"])                 # always align + tighten from the untouched take
        dur = sf.info(raw).duration
        a, sr = sf.read(raw, dtype="float32")
        a = a.mean(1) if a.ndim > 1 else a
        if sr != 16000:                                   # resample for whisper (PyAV-free path)
            a = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32)
        segs, _ = wm.transcribe(a, language="ar", word_timestamps=True, beam_size=5)
        heard = [(w.word.strip(), w.start, w.end) for s in segs for w in (s.words or [])]
        sw = script_words(text)
        tms = fill(sw, align_words(sw, heard), 0.02, dur - 0.05)
        words = [[w, round(a, 3), round(b, 3)] for w, (a, b) in zip(sw, tms)]
        # natural flow: cut pauses a person would not make (mid-phrase), cap beats at punctuation, trim edges,
        # livelier intonation; every variant must pass the pronunciation listener again. Preference order:
        # tightened+livened > tightened > only long gaps cut (>0.3 s) > edges trimmed only.
        toks = FT.TOK.findall(text); tg = [LEX[FT.lex_key(t)][0] for t in toks]
        st = FT.strict_set(toks) | {j for j, t in enumerate(toks) if FT.bare(t) in AMBIG}
        hd = FT.hard_set(toks)
        tried = []
        for tag, gap, lv in (("live", 0.12, True), ("tight", 0.12, False), ("gentle", 0.30, False), ("edges", 99.0, False)):
            tw = raw.replace(".wav", f"_{tag}.wav")
            wv, cut = P.tighten(raw, tw, [list(x) for x in words], text, beats=script_beats(text), min_gap=gap)
            if lv:
                lw = raw.replace(".wav", "_livetmp.wav"); P.liven(tw, lw, who); os.replace(lw, tw)
            nb, rep = check_line(tg, phones(tw), st, hd)
            tried.append((nb, tag, tw, wv, cut, rep))
            if nb == 0:
                break
        if tried[-1][0]:
            # last resort: the untouched take (the one the listener passed while recording), re-checked as shipped.
            # Edge trimming alone can flip the phoneme recognizer on one vowel (FS-A02 «أبيض», 2026-12-06).
            tw = raw.replace(".wav", "_raw.wav"); shutil.copyfile(raw, tw)
            nb, rep = check_line(tg, phones(tw), st, hd)
            tried.append((nb, "raw", tw, [list(x) for x in words], 0.0, rep))
        nb, tag, final, words, cut, rep = min(tried, key=lambda x: x[0]) if tried[-1][0] else tried[-1]
        m["raw_wav"] = raw; m["wav"] = final; m["dur"] = round(sf.info(final).duration, 3)
        m["lively_post"] = tag == "live"; m["flow"] = tag
        m["nbad_final"] = nb                                         # the gate re-checks what is actually shipped
        m["bad_final"] = [(w, y) for _i, w, y in rep]
        res.append(words)
        print(o["id"], f"cut {cut:.2f}s flow={tag} nbad={nb} |", " | ".join(f"{w}@{a:.2f}" for w, a, b in words), flush=True)
    json.dump(res, open(os.path.join(HERE, "vo", code + "_words.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(meta, open(os.path.join(HERE, "vo", code + ".json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    run(sys.argv[1])
