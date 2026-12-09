# -*- coding: utf-8 -*-
"""Turn moaz's recording of the reading script (fs_script_doc.py) into the per-line native reference
(native/index.json + native/<code>/L<i>.flac) that native_ref.py holds the voice to.

  python -I fs_native_ref.py ingest REC1.m4a [REC2.m4a ...]   # any format ffmpeg reads; a file named after a
                                                              # short (A07.m4a, FS-B12 part2.mp3) starts there
  python -I fs_native_ref.py transcribe REC.ogg K N           # GitHub shard K of N: hear its share of the pieces
  python -I fs_native_ref.py assemble REC.ogg                 # match the shards' pieces to the lines + analyse
  python -I fs_native_ref.py status                           # how many lines of each short have a reference
(.github/workflows/fisabil_native.yml runs transcribe x N + assemble when fisabil/native/job.json changes)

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
    if os.environ.get("FS_NREF_SET") == "films":   # moaz's reading of the film scripts (films/films_doc.py order):
        sys.path.insert(0, os.path.join(HERE, "films"))   # every chapter chunk FS-F<film><chapter>, in film order
        from chunks import chunks
        return [(code, i, t) for code, m in sorted(chunks().items()) for i, (_w, t, _o) in enumerate(m.EP["lines"])]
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


def align_last(script, heard):
    """fs_words.align_words, but when moaz repeats a word or a phrase the LAST repetition is the reference (moaz,
    Dec 8: "if i repeated a word, take the last one"): equal-cost paths are broken toward later heard words.
    Returns (times per script word or None, matched heard indexes)."""
    from fs_words import fold, _lev
    n, m = len(script), len(heard)
    fs = [fold(w) for w in script]; fh = [fold(h[0]) for h in heard]
    cost = lambda i, j: _lev(fs[i], fh[j]) / max(1, len(fs[i]), len(fh[j])) - 1e-4 * j
    INF = 1e9; D = [[INF] * (m + 1) for _ in range(n + 1)]; B = [[None] * (m + 1) for _ in range(n + 1)]; D[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            if i and D[i - 1][j] + 0.7 < D[i][j]:
                D[i][j] = D[i - 1][j] + 0.7; B[i][j] = "d"
            if j and D[i][j - 1] + 0.7 < D[i][j]:
                D[i][j] = D[i][j - 1] + 0.7; B[i][j] = "i"
            if i and j and D[i - 1][j - 1] + cost(i - 1, j - 1) < D[i][j]:
                D[i][j] = D[i - 1][j - 1] + cost(i - 1, j - 1); B[i][j] = "s"
    i, j, times, used = n, m, [None] * n, set()
    while i or j:
        b = B[i][j]
        if b == "s":
            if cost(i - 1, j - 1) < 0.75:
                times[i - 1] = (heard[j - 1][1], heard[j - 1][2]); used.add(j - 1)
            i -= 1; j -= 1
        elif b == "d":
            i -= 1
        else:
            j -= 1
    return times, used


def analyse(wm, code, i, text, a, sr=16000, hw=None):
    """one line of moaz's reading -> reference entry (audio saved under native/<code>/)."""
    from fs_words import script_words, align_words, fill
    from phonemes import phones_timed
    import eg_vowels as V
    d = os.path.join(NR.DIR, code); os.makedirs(d, exist_ok=True)
    rel = os.path.join(os.path.relpath(NR.DIR, HERE), code, f"L{i:02d}.flac")
    sf.write(os.path.join(HERE, rel), a, sr)
    wav = os.path.join(d, f"L{i:02d}.wav"); sf.write(wav, a, sr)          # phonemes need a wav path (cached)
    if hw is None:
        heard, hw = hear(wm, a)
    else:
        heard = " ".join(w for w, _a, _b in hw)
    sw = script_words(text)
    al, used = align_last(sw, hw)
    tms = fill(sw, al, 0.02, len(a) / sr - 0.05)
    from fs_words import fold
    sf_ = {fold(w) for w in sw}
    extra = [w for k, (w, _a, _b) in enumerate(hw) if k not in used and fold(w)]
    comments = [w for w in extra if fold(w) not in sf_ and not any(fold(w) and fold(w) in x or x in fold(w) for x in sf_ if len(x) > 2)]
    words = [[w, round(t0, 3), round(t1, 3)] for w, (t0, t1) in zip(sw, tms)]
    import fs_prosody as P
    fr, thr = envelope(a, sr)
    gaps = [round(P.boundary_silence(fr, thr, words[k][2], words[k + 1][1])[1], 2) for k in range(len(words) - 1)] + [0.0]
    ph = phones_timed(wav)
    toks, tg, cons, brk = FT.line_targets(text)
    tr = []
    V.check_line(tg, " ".join(p for p, _t in ph), set(range(len(tg))), FT.hard_set(toks), cons, brk,
                 native="off", trace=tr)
    import eg_timing as TM                                               # his phone timing, stored (the audio
    tim = TM.ratios(wav, tg, words)                                      # itself stays out of the public repo)
    os.remove(wav)
    return {"timing": {f"{a},{b}": [k, round(x, 3)] for (a, b), (k, x) in tim.items()}, "timing_version": TM.VERSION,
            "code": code, "i": i, "text": text, "targets": tg, "file": rel, "heard": heard,
            "score": round(FT.wscore(text, heard), 3), "words": words, "gaps": gaps,
            "phones": [[p, round(t, 3)] for p, t in ph], "flags": [[wi, why] for wi, _pos, why in tr],
            "extra": extra, "comment_words": comments, "version": NR.VERSION}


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


def _shards(pcs, n):
    """contiguous piece ranges of about equal audio time"""
    tot = sum(b - a for a, b in pcs); out, cur, acc = [], [], 0.0
    for k, (a, b) in enumerate(pcs):
        cur.append(k); acc += b - a
        if acc >= tot / n * (len(out) + 1) and len(out) < n - 1:
            out.append(cur); cur = []
    out.append(cur)
    return out


def transcribe(path, k, n):
    a = load16k(path); pcs = pieces(a)
    wm = FT.load_listener()
    mine = _shards(pcs, n)[k]
    res = []
    for q in mine:
        t0, t1 = pcs[q]
        text, words = hear(wm, a[int(t0 * 16000):int(t1 * 16000)])
        res.append({"q": q, "t0": t0, "t1": t1, "text": text, "words": [[w, round(x + t0, 3), round(y + t0, 3)] for w, x, y in words]})
        print(f"piece {q} {t0:.1f}-{t1:.1f}: {text}", flush=True)
    os.makedirs(os.path.join(NR.DIR, "work"), exist_ok=True)
    out = os.path.join(NR.DIR, "work", f"{os.path.basename(path)}.s{k}.json")
    json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False)
    print("->", out, len(res), "pieces")


def align_stream(lines, P, start=0):
    """moaz read most shorts in one breath (Dec 8: 466 pieces for 669 lines, a piece often holds 2-7 lines), so lines
    are found WORD by word: the whole script (every line's words, in order) is aligned to the whole heard word stream.
    1 anchors: word trigrams that occur exactly once in the script and once in what was heard, kept in order (longest
      increasing chain);
    2 between two anchors, a word DP (insert/delete 0.7, substitution = letter distance) that prefers the LATER heard
      word on a tie, so a repeated word or a re-read phrase takes his last reading ("take the last one").
    Returns ({line index: [heard index or None per script word]}, heard stream [(word, t0, t1, piece)])."""
    from fs_words import script_words, fold, _lev
    import bisect
    H = [(w, x, y, q) for q, p in enumerate(P) for w, x, y in p["words"] if fold(w)]
    S = [(li, k, w) for li in range(start, len(lines)) for k, w in enumerate(script_words(lines[li][2]))]
    fs = [fold(w) for _li, _k, w in S]; fh = [fold(h[0]) for h in H]
    def grams(v):
        c = {}
        for j in range(len(v) - 2):
            c.setdefault((v[j], v[j + 1], v[j + 2]), []).append(j)
        return c
    gs, gh = grams(fs), grams(fh)
    cand = sorted((ix[0], gh[g][0]) for g, ix in gs.items() if len(ix) == 1 and len(gh.get(g, [])) == 1)
    # longest increasing chain in heard position
    tails, tix, prev = [], [], [None] * len(cand)
    for n, (i, j) in enumerate(cand):
        p = bisect.bisect_left(tails, j)
        if p == len(tails):
            tails.append(j); tix.append(n)
        else:
            tails[p] = j; tix[p] = n
        prev[n] = tix[p - 1] if p else None
    chain, n = [], tix[-1] if tix else None
    while n is not None:
        chain.append(cand[n]); n = prev[n]
    chain = chain[::-1]
    anchors = [(-1, -1)] + [(i + d, j + d) for i, j in chain for d in range(3)]
    anchors = sorted(set(anchors)) + [(len(S), len(H))]
    mapping = [None] * len(S)
    for (i0, j0), (i1, j1) in zip(anchors, anchors[1:]):
        if i0 >= 0:
            mapping[i0] = j0
        a, b = list(range(i0 + 1, i1)), list(range(j0 + 1, j1))
        if not a:
            continue
        n_, m_ = len(a), len(b)
        if n_ * m_ > 4_000_000:                      # a huge unanchored stretch: leave it unmatched
            continue
        cost = lambda x, y: _lev(fs[a[x]], fh[b[y]]) / max(1, len(fs[a[x]]), len(fh[b[y]])) - 1e-5 * y
        D = np.full((n_ + 1, m_ + 1), 1e9); D[0, :] = np.arange(m_ + 1) * 0.7; D[:, 0] = np.arange(n_ + 1) * 0.7
        B = np.zeros((n_ + 1, m_ + 1), dtype=np.int8)
        B[0, 1:] = 2; B[1:, 0] = 1
        for x in range(1, n_ + 1):
            for y in range(1, m_ + 1):
                c_s = D[x - 1, y - 1] + cost(x - 1, y - 1); c_d = D[x - 1, y] + 0.7; c_i = D[x, y - 1] + 0.7
                if c_s <= c_d and c_s <= c_i:
                    D[x, y], B[x, y] = c_s, 0
                elif c_d <= c_i:
                    D[x, y], B[x, y] = c_d, 1
                else:
                    D[x, y], B[x, y] = c_i, 2
        x, y = n_, m_
        while x or y:
            bb = B[x, y]
            if bb == 0:
                if cost(x - 1, y - 1) < 0.75:
                    mapping[a[x - 1]] = b[y - 1]
                x -= 1; y -= 1
            elif bb == 1:
                x -= 1
            else:
                y -= 1
    per = {}
    for (li, k, _w), j in zip(S, mapping):
        per.setdefault(li, []).append(j)
    return per, H


def assemble(path, work=None):
    """all shards' pieces -> lines (in order) -> per-line references; pieces that are no line (moaz's remarks about a
    word, false starts) are heard again with language detection and listed in native/report.json for review."""
    import glob
    work = work or os.path.join(NR.DIR, "work")
    got_p = {}
    for f in glob.glob(os.path.join(work, f"{os.path.basename(path)}.s*.json")):
        for r in json.load(open(f, encoding="utf-8")):
            got_p[r["q"]] = r
    a = load16k(path); pcs = pieces(a)
    assert len(got_p) == len(pcs), f"shards cover {len(got_p)} of {len(pcs)} pieces"
    P = [got_p[q] for q in range(len(pcs))]
    lines = expected()
    st = start_index(path, lines)
    per, H = align_stream(lines, P, st)
    idx = json.load(open(NR.INDEX, encoding="utf-8")) if os.path.exists(NR.INDEX) else {"lines": {}}
    used, got, missing = set(), {}, []
    for li in range(st, len(lines)):
        js = [j for j in per.get(li, []) if j is not None]
        nw = len(per.get(li, []))
        if not nw or len(js) < max(1, int(0.6 * nw + 0.5)):
            missing.append(lines[li]); continue
        j0, j1 = min(js), max(js)
        t0, t1 = max(0.0, H[j0][1] - 0.12), min(len(a) / 16000, H[j1][2] + 0.12)
        hw = [(H[j][0], H[j][1] - t0, H[j][2] - t0) for j in range(j0, j1 + 1)]
        used |= set(range(j0, j1 + 1))
        code, i, text = lines[li]
        e = analyse(None, code, i, text, a[int(t0 * 16000):int(t1 * 16000)], hw=hw)
        e["src"] = [os.path.basename(path), round(t0, 2), round(t1, 2)]
        e["matched_words"] = f"{len(js)}/{nw}"
        e["at"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        idx["lines"][f"{code}:{i}"] = e
        got[li] = e
        if e["comment_words"]:
            print(f"  {code} L{i}: extra words {e['comment_words']}", flush=True)
    json.dump(idx, open(NR.INDEX, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    # heard words that belong to no line: moaz's remarks (what a word means, a correction) -> listed for review
    rep = {"remarks": [], "missing_lines": [list(x) for x in missing], "comments": []}
    run = []
    def flush():
        if len(run) >= 2:
            prev = max((li for li, e in got.items() if e["src"][2] <= H[run[0]][1] + 0.2), default=None)
            rep["remarks"].append({"t0": H[run[0]][1], "t1": H[run[-1]][2], "text": " ".join(H[j][0] for j in run),
                                   "after": list(lines[prev][:2]) if prev is not None else None})
    for j in range(len(H)):
        if j in used:
            flush(); run = []
        else:
            run.append(j)
    flush()
    rep["comments"] = [[e["code"], e["i"], e["comment_words"]] for e in idx["lines"].values() if e.get("comment_words")]
    json.dump(rep, open(os.path.join(NR.DIR, "report.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"matched {len(got)} lines; remarks {len(rep['remarks'])}; missing lines {len(rep['missing_lines'])}")
    recover(path, work)


def recover(path, work=None):
    """lines the word alignment could not place (Whisper garbled his reading of them, Dec 8: 5 of 669) are cut from
    the stretch of audio between the line before and the line after: he read the script in order, so that stretch
    holds his reading of the line. The cut ends at the last heard word that resembles the line, when any does.
    Entries are marked recovered: their word times are less sure, so native_ref does not judge pauses on them."""
    import glob
    from fs_words import script_words
    work = work or os.path.join(NR.DIR, "work")
    got_p = {}
    for f in glob.glob(os.path.join(work, f"{os.path.basename(path)}.s*.json")):
        for r in json.load(open(f, encoding="utf-8")):
            got_p[r["q"]] = r
    P = [got_p[q] for q in sorted(got_p)]
    a = load16k(path)
    lines = expected()
    st = start_index(path, lines)
    per, H = align_stream(lines, P, st)
    idx = json.load(open(NR.INDEX, encoding="utf-8"))
    rp = os.path.join(NR.DIR, "report.json")
    rep = json.load(open(rp, encoding="utf-8"))
    pos = {(c, i): li for li, (c, i, _t) in enumerate(lines)}
    ok = lambda li: [j for j in per.get(li, []) if j is not None]
    still, rec = [], []
    for code, i, text in rep["missing_lines"]:
        li = pos[(code, i)]
        b = next((max(ok(k)) for k in range(li - 1, st - 1, -1) if ok(k)), -1)
        n = next((min(ok(k)) for k in range(li + 1, len(lines)) if ok(k)), len(H))
        gap = list(range(b + 1, n))
        if not gap:
            still.append([code, i, text]); continue
        sw = script_words(text)
        _al, used = align_last(sw, [H[j][:3] for j in gap])
        k0, k1 = 0, (max(used) if used else len(gap) - 1)      # the line starts right after the one before it
        t0, t1 = max(0.0, H[gap[k0]][1] - 0.12), min(len(a) / 16000, H[gap[k1]][2] + 0.12)
        hw = [(H[j][0], H[j][1] - t0, H[j][2] - t0) for j in gap[k0:k1 + 1]]
        e = analyse(None, code, i, text, a[int(t0 * 16000):int(t1 * 16000)], hw=hw)
        e.update(src=[os.path.basename(path), round(t0, 2), round(t1, 2)], matched_words=f"{len(used)}/{len(sw)}",
                 recovered=True, at=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
        idx["lines"][f"{code}:{i}"] = e
        rec.append([code, i, text, e["heard"]])
        print(f"  recovered {code} L{i} {t0:.1f}-{t1:.1f} s: heard «{e['heard']}» for «{text}»", flush=True)
    json.dump(idx, open(NR.INDEX, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    rep["missing_lines"], rep["recovered"] = still, rec
    json.dump(rep, open(rp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    status()


def audit(codes):
    """every SHIPPED line of these shorts against moaz's reading, without new takes: the vowel checker on the shipped
    audio (with his waivers), the word-by-word comparison with his reading, the speaker check. -> native/audit.json"""
    from phonemes import phones_timed
    import eg_vowels as V, eg_voiceid as VID
    out = {}
    for code in codes:
        vj = os.path.join(HERE, "vo", code + ".json"); wj = os.path.join(HERE, "vo", code + "_words.json")
        if not (os.path.exists(vj) and os.path.exists(wj)):
            out[code] = {"error": "no voice files"}; continue
        meta, W = json.load(open(vj)), json.load(open(wj))
        res = {}
        for m, words in zip(meta, W):
            wav = m["wav"] if os.path.exists(m["wav"]) else os.path.join(HERE, "vo", os.path.basename(m["wav"]))
            if not os.path.exists(wav):
                res[m["i"]] = ["shipped audio missing"]; continue
            ph = phones_timed(wav)
            toks, tg, cons, brk = FT.line_targets(m["text"])
            st = FT.strict_set(toks) | {j for j, t in enumerate(toks) if FT.bare(t) in FT.AMBIG}
            nb, rep = V.check_line(tg, " ".join(p for p, _t in ph), st, FT.hard_set(toks), cons, brk)
            probs = [f"«{w}» {why}" for _wi, w, whys in rep for why in whys]
            nc = NR.compare(m["text"], wav, words, ph)
            if nc is None:
                probs.append("moaz has not read this line")
            else:
                probs += nc
            probs += VID.check(wav, m.get("voice", ""))
            res[m["i"]] = probs
        out[code] = res
        bad = {i: p for i, p in res.items() if p}
        print(f"{code}: {len(bad)}/{len(res)} lines differ" + "".join(f"\n   L{i}: " + " | ".join(p) for i, p in bad.items()), flush=True)
    json.dump(out, open(os.path.join(NR.DIR, "audit.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return out


def reconcile():
    """where moaz's reading disagrees with our lexicon: the vowel checker's flags on HIS reading, grouped by word.
    A flag he gets on every reading of a word is how he says it -> candidate lexicon change (his reading wins);
    a flag on one reading among several is the listener's noise. -> native/reconcile.json, printed."""
    import collections
    idx = json.load(open(NR.INDEX, encoding="utf-8"))
    occ = collections.defaultdict(list)                 # lexicon key -> [(code, i, flags on that word, his phones)]
    for e in idx["lines"].values():
        toks = FT.TOK.findall(e["text"])
        fl = collections.defaultdict(list)
        for wi, why in e["flags"]:
            fl[wi].append(why)
        for wi, t in enumerate(toks):
            k = FT.lex_key(t)
            if wi < len(e["words"]):
                w = e["words"][wi]
                ph = " ".join(p for p, tt in e["phones"] if w[1] - 0.02 <= tt <= w[2] + 0.02)
            else:
                ph = ""
            occ[k].append((e["code"], e["i"], fl.get(wi, []), ph))
    rows = []
    for k, L in occ.items():
        kinds = collections.Counter(k for _c, _i, f, _p in L for k in {NR._kind(w) for w in f})
        for kind, n in kinds.items():
            if n >= max(1, (len(L) + 1) // 2):         # on at least half of his readings of the word
                rows.append({"word": k, "lex": FT.LEX[k][0] if k in FT.LEX else None, "kind": kind,
                             "flagged": n, "readings": len(L),
                             "examples": [[c, i, f, p] for c, i, f, p in L if any(NR._kind(w) == kind for w in f)][:3]})
    rows.sort(key=lambda r: (-r["flagged"], r["word"]))
    json.dump(rows, open(os.path.join(NR.DIR, "reconcile.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(rows)} word/kind disagreements between moaz's reading and the lexicon")
    for r in rows:
        print(f"  {r['word']:<12} {r['lex'] or '-':<16} {r['kind']:<16} {r['flagged']}/{r['readings']}  "
              + " ; ".join(f"{c[3:]} L{i} [{p}]" for c, i, _f, p in r["examples"]))
    return rows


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
    elif len(sys.argv) > 4 and sys.argv[1] == "transcribe":
        transcribe(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif len(sys.argv) > 2 and sys.argv[1] == "assemble":
        assemble(sys.argv[2])
    elif len(sys.argv) > 2 and sys.argv[1] == "recover":
        recover(sys.argv[2])
    elif len(sys.argv) > 2 and sys.argv[1] == "audit":
        audit(sys.argv[2].split(","))
    elif len(sys.argv) > 1 and sys.argv[1] == "reconcile":
        reconcile()
    else:
        status()
