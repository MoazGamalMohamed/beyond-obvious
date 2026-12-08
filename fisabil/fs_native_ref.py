# -*- coding: utf-8 -*-
"""Turn moaz's recording of the reading script (fs_script_doc.py) into the per-line native reference
(native/index.json + native/<code>/L<i>.flac) that native_ref.py holds the voice to.

  python -I fs_native_ref.py ingest REC1.m4a [REC2.m4a ...]   # any format ffmpeg reads; a file named after a
                                                              # short (A07.m4a, FS-B12 part2.mp3) starts there
  python -I fs_native_ref.py status                           # how many lines of each short have a reference

How a recording becomes per-line references:
 1 ffmpeg -> 16 kHz mono; split at every silence >= SPLIT s (he leaves ~2 s between lines, ~4 s between shorts)
 2 each piece is heard by the gate's own listener (Whisper large-v3-turbo, word times)
 3 the pieces are matched IN ORDER to the script lines (dynamic programming over the posting order; a piece may
   be noise or a false start, a line may be skipped, a long line may span 2-3 pieces). When he re-reads a line,
   the LAST reading is kept.
 4 per matched line: the audio is cut and saved, word times come from the same aligner as the voice's takes
   (fs_words), the phonemes from the same wav2vec2 listener, the pause after every word from the energy envelope,
   and the vowel checker's flags on HIS reading (so a flag both voices get is not held against the voice).
A line is kept only if the listener hears the script in it (word score <= MATCH_MAX).
"""
import datetime, json, os, re, subprocess, sys
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fisabil_tts as FT                                          # noqa: E402
import native_ref as NR                                           # noqa: E402

SPLIT = 0.9        # s of silence that separates two pieces of the recording
MIN_PIECE = 0.35   # s: shorter pieces are clicks/breaths
MATCH_MAX = 0.45   # Whisper word-score (0 = every word heard) above which a piece is not that line
SKIP_PIECE, SKIP_LINE = 0.55, 0.9
BAND = 80          # a piece is matched to lines within this many places of its own position


def expected():
    import fs_script_doc as D
    out = []
    for code, slot in D.codes("all"):
        _t, rows = D.episode(code)
        out += [(code, r["n"] - 1, r["text"]) for r in rows]
    return out


def load16k(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def envelope(a, sr=16000):
    hop = sr // 100
    fr = np.sqrt(np.convolve(a ** 2, np.ones(hop * 3) / (hop * 3), "same")[::hop])
    floor = np.percentile(fr, 10)
    thr = max(1e-4, 3.0 * floor, 0.05 * np.percentile(fr, 95))   # a phone memo has a noise floor
    return fr, thr


def pieces(a, sr=16000):
    fr, thr = envelope(a, sr)
    speech = fr >= thr
    out, i, n = [], 0, len(speech)
    while i < n:
        if not speech[i]:
            i += 1; continue
        j = i
        while j < n:
            if speech[j]:
                j += 1; continue
            k = j
            while k < n and not speech[k]:
                k += 1
            if (k - j) * 0.01 >= SPLIT or k >= n:
                break
            j = k
        if (j - i) * 0.01 >= MIN_PIECE:
            out.append((max(0.0, i * 0.01 - 0.15), min(len(a) / sr, j * 0.01 + 0.15)))
        i = j + 1
    return out


def hear(wm, a):
    segs, _ = wm.transcribe(a, language="ar", word_timestamps=True, beam_size=5)
    words = [(w.word.strip(), w.start, w.end) for s in segs for w in (s.words or [])]
    return " ".join(w for w, _a, _b in words), words


def start_index(name, lines):
    m = re.search(r"(?:FS[-_ ]?)?([AB])[-_ ]?(\d{2})", os.path.basename(name), re.I)
    if not m:
        return 0
    code = f"FS-{m.group(1).upper()}{m.group(2)}"
    return next((k for k, (c, _i, _t) in enumerate(lines) if c == code), 0)


def match(lines, heard, start):
    """DP: pieces (in order) -> lines (in order) from `start`. Returns {line index: (first piece, last piece, score)}."""
    P, L = len(heard), len(lines) - start
    INF = 1e9
    D = np.full((P + 1, L + 1), INF); B = {}
    D[0, 0] = 0.0
    for l in range(1, L + 1):
        D[0, l] = D[0, l - 1] + SKIP_LINE
    cache = {}

    def sc(p0, p1, l):
        k = (p0, p1, l)
        if k not in cache:
            cache[k] = FT.wscore(lines[start + l][2], " ".join(heard[q] for q in range(p0, p1 + 1)))
        return cache[k]
    for p in range(1, P + 1):
        for l in range(max(0, p - BAND), min(L, p + BAND) + 1):
            best, arg = D[p - 1, l] + SKIP_PIECE, ("skip_piece",)
            if l:
                if D[p, l - 1] + SKIP_LINE < best:
                    best, arg = D[p, l - 1] + SKIP_LINE, ("skip_line",)
                for span in (1, 2, 3):
                    p0 = p - span
                    if p0 < 0:
                        break
                    s = sc(p0, p - 1, l - 1)
                    if s <= MATCH_MAX and D[p0, l - 1] + s < best:
                        best, arg = D[p0, l - 1] + s, ("match", p0, s)
            D[p, l], B[(p, l)] = best, arg
    l = int(np.argmin(D[P, :])); p = P; got = {}
    while p > 0 or l > 0:
        arg = B.get((p, l), ("skip_line",)) if p > 0 else ("skip_line",)
        if arg[0] == "match":
            got[start + l - 1] = (arg[1], p - 1, arg[2]); p, l = arg[1], l - 1
        elif arg[0] == "skip_piece":
            p -= 1
        else:
            l -= 1
    # re-reads: a later skipped piece that is the same line at least as well -> keep the later reading
    used = {q for a, b, _s in got.values() for q in range(a, b + 1)}
    for li, (a, b, s) in sorted(got.items()):
        q = b + 1
        while q < P and q not in used:
            s2 = sc(q, q, li - start)
            if s2 <= s + 0.05:
                used -= set(range(a, b + 1)); a, b, s = q, q, s2; used.add(q); got[li] = (a, b, s)
            q += 1
    return got


def analyse(wm, code, i, text, a, sr=16000):
    """one line of moaz's reading -> reference entry (audio saved under native/<code>/)."""
    from fs_words import script_words, align_words, fill
    from phonemes import phones_timed
    import eg_vowels as V
    d = os.path.join(NR.DIR, code); os.makedirs(d, exist_ok=True)
    rel = os.path.join(os.path.relpath(NR.DIR, HERE), code, f"L{i:02d}.flac")
    sf.write(os.path.join(HERE, rel), a, sr)
    wav = os.path.join(d, f"L{i:02d}.wav"); sf.write(wav, a, sr)          # phonemes need a wav path (cached)
    heard, hw = hear(wm, a)
    sw = script_words(text)
    tms = fill(sw, align_words(sw, hw), 0.02, len(a) / sr - 0.05)
    words = [[w, round(t0, 3), round(t1, 3)] for w, (t0, t1) in zip(sw, tms)]
    import fs_prosody as P
    fr, thr = envelope(a, sr)
    gaps = [round(P.boundary_silence(fr, thr, words[k][2], words[k + 1][1])[1], 2) for k in range(len(words) - 1)] + [0.0]
    ph = phones_timed(wav)
    toks, tg, cons, brk = FT.line_targets(text)
    tr = []
    V.check_line(tg, " ".join(p for p, _t in ph), set(range(len(tg))), FT.hard_set(toks), cons, brk,
                 native="off", trace=tr)
    os.remove(wav)
    return {"code": code, "i": i, "text": text, "targets": tg, "file": rel, "heard": heard,
            "score": round(FT.wscore(text, heard), 3), "words": words, "gaps": gaps,
            "phones": [[p, round(t, 3)] for p, t in ph], "flags": [[wi, why] for wi, _pos, why in tr],
            "version": NR.VERSION}


def ingest(paths):
    lines = expected()
    os.makedirs(NR.DIR, exist_ok=True)
    idx = json.load(open(NR.INDEX, encoding="utf-8")) if os.path.exists(NR.INDEX) else {"lines": {}}
    wm = FT.load_listener()
    for path in paths:
        a = load16k(path)
        pcs = pieces(a)
        heard = [hear(wm, a[int(t0 * 16000):int(t1 * 16000)])[0] for t0, t1 in pcs]
        st = start_index(path, lines)
        got = match(lines, heard, st)
        print(f"{os.path.basename(path)}: {len(a) / 16000 / 60:.1f} min, {len(pcs)} pieces, {len(got)} lines matched "
              f"(from {lines[st][0]})")
        for li, (p0, p1, s) in sorted(got.items()):
            code, i, text = lines[li]
            t0, t1 = pcs[p0][0], pcs[p1][1]
            e = analyse(wm, code, i, text, a[int(t0 * 16000):int(t1 * 16000)])
            e["src"] = [os.path.basename(path), round(t0, 2), round(t1, 2)]
            e["at"] = datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
            idx["lines"][f"{code}:{i}"] = e
            print(f"  {code} L{i}: score {e['score']}  «{text}»")
        json.dump(idx, open(NR.INDEX, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    status()


def status():
    lines = expected()
    idx = json.load(open(NR.INDEX, encoding="utf-8")) if os.path.exists(NR.INDEX) else {"lines": {}}
    have = {k for k, e in idx["lines"].items()}
    cur = {f"{c}:{i}" for c, i, t in lines if (idx["lines"].get(f"{c}:{i}") or {}).get("text") == t}
    per = {}
    for c, i, t in lines:
        per.setdefault(c, [0, 0]); per[c][1] += 1
        if f"{c}:{i}" in cur:
            per[c][0] += 1
    full = [c for c, (h, n) in per.items() if h == n]
    part = [f"{c} {h}/{n}" for c, (h, n) in per.items() if 0 < h < n]
    print(f"native reference: {len(cur)}/{len(lines)} script lines ({len(have) - len(cur)} stale: line text changed "
          f"since he read it); complete shorts {len(full)}/{len(per)}")
    if part:
        print("  partial: " + ", ".join(part))


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "ingest":
        ingest(sys.argv[2:])
    else:
        status()
