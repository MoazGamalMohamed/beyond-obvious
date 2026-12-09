# -*- coding: utf-8 -*-
"""Word timings for karaoke captions + word-synced visual beats.
For every VO line: faster-whisper word timestamps on the chosen take, aligned (DP on an Egyptian letter fold)
to the SCRIPT words, so captions always show the script spelling while timing comes from the real audio.
Words whisper missed are interpolated by letter count between their aligned neighbours.
Usage: python -I fs_words.py A|B   ->  vo/<code>_words.json  [[ [word, t0, t1], ... ] per line]
"""
import os, shutil, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fisabil_eps import EPS, VOICE
import fs_prosody as P
import fs_pause_audit as PA
import fisabil_tts as FT
from eg_lexicon import LEX, AMBIG
from eg_vowels import check_line
from phonemes import phones
WGOOD = 0.25                                     # same word bar as fs_make.WGOOD / fisabil_tts.vo_gate

HERE = os.path.dirname(os.path.abspath(__file__))
HAR = re.compile("[ً-ْٰـ]")
FOLD = str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ى": "ي", "ة": "ه", "ث": "س", "ذ": "ز", "ظ": "ض", "ق": "ا", "ء": "ا",
                      "ؤ": "ا", "ئ": "ا"})


def fold(w):
    return re.sub(r"[^ء-ي]", "", HAR.sub("", w)).translate(FOLD)


def script_words(text):
    return [w for w in text.replace("…", " ").split() if fold(w)]


def script_beats(text, native=True):
    """the punctuation that follows each script word in the ORIGINAL text ('…' included) -> for pause tightening.
    moaz (Dec 8): pause only after a full sentence or a question, never between words. So a … is a comma-sized
    beat, not a sentence end, and once he has read the line, his own pauses decide (native_ref.beats)."""
    out = []
    for tok in text.split():
        parts = tok.split("…")
        for k, p in enumerate(parts):
            if fold(p):
                out.append(p + ("…" if k < len(parts) - 1 else ""))
    if native:
        import native_ref
        out = native_ref.beats(text, out)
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
    wm = FT.load_listener()                               # same careful listener as the takes (large-v3-turbo)
    res = []
    for (who, text, o), m in zip(ep["lines"], meta):
        raw = m.get("raw_wav", m["wav"])                 # always align + tighten from the untouched take
        if not os.path.exists(raw):                       # take made on another machine: same file under vo/
            raw = os.path.join(HERE, "vo", os.path.basename(raw))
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
        toks, tg, cons, brk = FT.line_targets(text)
        voice = m.get("voice") or VOICE[who]
        st = FT.strict_set(toks) | {j for j, t in enumerate(toks) if FT.bare(t) in AMBIG}
        hd = FT.hard_set(toks)
        # every variant is checked twice on the audio that ships: the pronunciation listener AND the pause audit
        # (no audible gap inside a phrase, fs_pause_audit). The first variant that passes both is shipped.
        tried = []; heard_f = {}
        def attempt(tag, gap, lv, protect=()):
            tw = raw.replace(".wav", f"_{tag}.wav")
            wv, cut = P.tighten(raw, tw, [list(x) for x in words], text, beats=script_beats(text), min_gap=gap,
                                protect=protect)
            if lv:
                lw = raw.replace(".wav", "_livetmp.wav"); P.liven(tw, lw, who); os.replace(lw, tw)
            nb, rep, _ph = FT.full_check(tw, tg, st, hd, cons, brk, voice)
            pz = PA.audit_line(tw, wv, text, beats=script_beats(text))
            if nb == 0 and not pz:                    # the careful listener hears the SHIPPED audio too: trimming must
                hf = FT.hear(wm, tw)                  # never clip or blur a word (Dec 7: B18 shipped without its first
                uh, sc = FT.unheard(text, hf), FT.wscore(text, hf)   # two words under the old small listener)
                heard_f[tw] = (hf, uh, sc)
                if uh or sc > WGOOD:
                    rep = rep + [(-1, "listener", f"not heard: {uh} ({sc:.2f})")]
                    nb = 1
            tried.append((nb, tag, tw, wv, cut, rep, pz))
            return nb == 0 and not pz
        # voice lock (moaz, Dec 9): the shipped audio is the take's own voice. The "liven" pitch widening
        # (Praat PSOLA, +0.8 st for Mariam) is off: it pushed low notes lower and high notes higher, and lines
        # with and without it sounded like two different people in one video. FS_LIVEN=1 brings it back.
        LV = os.environ.get("FS_LIVEN", "0") == "1"
        ok = (LV and attempt("live", 0.12, True)) or attempt("tight", 0.12, False)
        if not ok:
            # a cut right next to a word can flip the listener on that word (FS-A02 «أبيض»): keep the gaps around the
            # words that flipped and close every other in-phrase gap, before falling back to gentler trimming.
            flip = {i for t in tried for i, _w, _y in t[5]}
            prot = {k for k, w in enumerate(script_words(text)) if k in flip}
            ok = (prot and ((LV and attempt("protect_live", 0.12, True, prot)) or attempt("protect", 0.12, False, prot))) \
                or attempt("gentle", 0.30, False) or attempt("edges", 99.0, False)
        if not ok:
            # last resort: the untouched take (the one the listener passed while recording), re-checked as shipped.
            tw = raw.replace(".wav", "_raw.wav"); shutil.copyfile(raw, tw)
            words = P.ensure_beats(tw, [list(x) for x in words], script_beats(text))   # pauses after ؟ . ! … still
            nb, rep, _ph = FT.full_check(tw, tg, st, hd, cons, brk, voice)
            hf = FT.hear(wm, tw); heard_f[tw] = (hf, FT.unheard(text, hf), FT.wscore(text, hf))
            if heard_f[tw][1] or heard_f[tw][2] > WGOOD:
                nb += 1; rep = rep + [(-1, "listener", f"not heard: {heard_f[tw][1]} ({heard_f[tw][2]:.2f})")]
            tried.append((nb, "raw", tw, [list(x) for x in words], 0.0, rep, PA.audit_line(tw, words, text, beats=script_beats(text))))
        good = [t for t in tried if t[0] == 0 and not t[6]]
        nb, tag, final, words, cut, rep, pz = good[0] if good else min(tried, key=lambda x: (x[0], len(x[6])))
        m["raw_wav"] = raw; m["wav"] = final; m["dur"] = round(sf.info(final).duration, 3)
        m["lively_post"] = tag.endswith("live"); m["flow"] = tag
        m["nbad_final"] = nb                                         # the gate re-checks what is actually shipped
        m["heavy_final"] = FT.EMPH.VERSION                           # heavy letters checked on the shipped audio too
        m["bad_final"] = [(w, y) for _i, w, y in rep]
        m["pauses_final"] = pz                                       # audible in-phrase gaps left in the shipped audio
        if final not in heard_f:
            hf = FT.hear(wm, final); heard_f[final] = (hf, FT.unheard(text, hf), FT.wscore(text, hf))
        m["heard_final"], m["unheard_final"], m["score_final"] = heard_f[final][0], heard_f[final][1], \
            round(heard_f[final][2], 3)
        m["listener_final"] = FT.LISTENER
        # moaz's own reading of the line (native_ref): the shipped audio is compared with it word by word
        import native_ref as NR
        from phonemes import phones_timed
        phf = phones_timed(final)
        nc = NR.compare(text, final, words, phf)
        m["native_final"] = NR.VERSION if nc is not None else None
        m["native_bad"] = nc or []
        m["native_info"] = NR.info(text, words, phf) if nc is not None else []
        res.append(words)
        print(o["id"], f"cut {cut:.2f}s flow={tag} nbad={nb} pauses={len(pz)} |",
              " | ".join(f"{w}@{a:.2f}" for w, a, b in words), flush=True)
    json.dump(res, open(os.path.join(HERE, "vo", code + "_words.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(meta, open(os.path.join(HERE, "vo", code + ".json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    run(sys.argv[1])
