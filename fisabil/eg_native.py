# -*- coding: utf-8 -*-
"""Listen to native Egyptian speakers and copy them (moaz, Dec 7: "when in doubt compare it with the Egyptian
Arabic ... just listen how the correct one is done and copy that").

The phoneme model behind the pronunciation gate (eg_vowels) hears some things in a way no speaker could fix: a
short vowel that every Egyptian swallows in fast speech, a stressed vowel it colours, a strong r it calls an
interdental. When the gate rejects our voice on a word, the honest test is to run THE SAME CHECK on real native
speakers saying the same word. If most natives "fail" it in the same place and the same way, that is simply how
the word is said (as this model hears it): the flag is not a mistake, and it is waived for that word.

Source: HF Rabe3/egyptian-arabic-tts-diacritized (native Egyptian recordings with diacritized transcripts,
lahgtna + mostafa rows; the non-commercial "masri" rows are left out). Only audio is used, nothing is redistributed.

  python -I eg_native.py index                    # word -> native clips (text columns only, ~3 min)
  python -I eg_native.py calibrate W1,W2,...       # fetch clips, run the gate on them -> egnative.json
  python -I eg_native.py show W                    # what natives get flagged for on W

What is NEVER waived, whatever natives do: moaz's own words and minimal pairs (hard words), the article and
construct rules, taa marbuta said -at, MSA q, gender endings. Only vowel-level flags (dropped / extra / unclear /
vowel quality) and the interdental flag can be waived, only at the same position in the word, and only when at
least NATIVE_MIN clips were heard and at least NATIVE_RATE of them show the same flag.
"""
import collections, gzip, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
DATASET = "Rabe3/egyptian-arabic-tts-diacritized"
N_SHARDS = 139
INDEX = os.path.join(HERE, "egnative_index.json.gz")
TABLE = os.path.join(HERE, "egnative.json")
CACHE = os.environ.get("FS_NATIVE_CACHE", "/tmp/egnative")
NATIVE_MIN = 4
NATIVE_RATE = 0.5
K = 8                      # clips per word
H = re.compile("[ً-ْٰـ]")
TOK = re.compile(r"[ء-يً-ْٰ]+")
PUNCT_AFTER = re.compile(r"([ء-يً-ْٰ]+)\s*([،,.؟?!…:؛])")


def key(word):
    """bare, normalized spelling used to look a word up in native speech."""
    import eg_ref
    return eg_ref.norm_letters(H.sub("", word))


WAIVABLE = ("dropped ", "extra vowel ", "interdental")


def waivable(why):
    if why.startswith(WAIVABLE):
        return True
    return "->" in why and "gender" not in why and not why.startswith(("-ak", "-ik"))


# ------------------------------------------------------------------ index: word -> native clips
def build_index(words=None):
    import pyarrow.parquet as pq
    from huggingface_hub import HfFileSystem
    from eg_lexicon import LEX
    want = set(words) if words else {key(k) for k in LEX}
    fs = HfFileSystem()
    idx = collections.defaultdict(list)
    for s in range(N_SHARDS):
        p = f"datasets/{DATASET}/data/train-{s:05d}-of-{N_SHARDS:05d}.parquet"
        with fs.open(p, "rb", block_size=1 << 20) as f:
            t = pq.ParquetFile(f).read(columns=["source", "text_merged", "diac_word_coverage", "cer_vs_source",
                                               "duration_s", "speaker_id"]).to_pydict()
        for r, (src, txt, cov, cer, dur, spk) in enumerate(zip(t["source"], t["text_merged"], t["diac_word_coverage"],
                                                              t["cer_vs_source"], t["duration_s"], t["speaker_id"])):
            if src == "masri" or not txt or (cov or 0) < 0.5 or (cer if cer is not None else 1) > 0.2 \
                    or not (1.0 <= (dur or 0) <= 20.0):
                continue
            for w in set(key(x) for x in TOK.findall(txt)):
                if w in want and len(idx[w]) < 40:
                    idx[w].append([s, r, spk or ""])
        print(f"shard {s}: {len(idx)} words indexed", flush=True)
    gzip.open(INDEX, "wt", encoding="utf-8").write(json.dumps(
        {"source": f"HF {DATASET} (lahgtna + mostafa rows; coverage>=0.5, cer<=0.2, 1-20 s)", "rows": idx},
        ensure_ascii=False, separators=(",", ":")))


_IDX = None


def index():
    global _IDX
    if _IDX is None:
        _IDX = json.load(gzip.open(INDEX, "rt", encoding="utf-8"))["rows"] if os.path.exists(INDEX) else {}
    return _IDX


# ------------------------------------------------------------------ fetch clips (one shard at a time, then deleted)
def _pick(words, k=3 * K):
    """up to k candidate clips per word (at most 2 per speaker), using as few shards as possible."""
    idx = index()
    need = {w: [tuple(x) for x in idx.get(w, [])] for w in words}
    load = collections.Counter(s for rows in need.values() for s, _r, _sp in rows)
    out = {}
    for w, rows in need.items():
        rows = sorted(rows, key=lambda x: -load[x[0]])
        seen, pick = collections.Counter(), []
        for s, r, sp in rows:                      # at most 2 clips per speaker
            if seen[sp] < 2:
                pick.append((s, r)); seen[sp] += 1
            if len(pick) >= k:
                break
        out[w] = pick
    return out


def _clip_path(s, r):
    return os.path.join(CACHE, "clips", f"{s:03d}_{r:03d}.wav")


def fetch(pairs):
    """make sure every (shard, row) clip is in the cache as 16 kHz mono wav + its transcript."""
    import io
    import numpy as np, soundfile as sf
    todo = collections.defaultdict(list)
    for s, r in pairs:
        if not os.path.exists(_clip_path(s, r)):
            todo[s].append(r)
    os.makedirs(os.path.join(CACHE, "clips"), exist_ok=True)
    for s, rows in sorted(todo.items()):
        import pyarrow.parquet as pq
        from huggingface_hub import hf_hub_download
        p = hf_hub_download(DATASET, f"data/train-{s:05d}-of-{N_SHARDS:05d}.parquet", repo_type="dataset",
                            local_dir=os.path.join(CACHE, "shards"))
        t = pq.read_table(p, columns=["audio", "text_merged"])
        for r in rows:
            a = t.column("audio")[r].as_py()
            y, sr = sf.read(io.BytesIO(a["bytes"]), dtype="float32")
            y = y.mean(1) if y.ndim > 1 else y
            if sr != 16000:
                import librosa
                y = librosa.resample(y, orig_sr=sr, target_sr=16000)
            sf.write(_clip_path(s, r), y.astype(np.float32), 16000)
            json.dump({"text": t.column("text_merged")[r].as_py()},
                      open(_clip_path(s, r)[:-4] + ".json", "w", encoding="utf-8"), ensure_ascii=False)
        os.remove(p)                                   # 600 MB each: keep only the clips we need
        print(f"  shard {s}: {len(rows)} clips", flush=True)


# ------------------------------------------------------------------ run the gate on a native clip
def native_flags(s, r, w, diac):
    """(pos, why) flags the gate raises on word w in native clip (s, r) when it expects OUR target diac."""
    from phonemes import phones
    from eg_vowels import check_line
    text = json.load(open(_clip_path(s, r)[:-4] + ".json", encoding="utf-8"))["text"]
    toks = TOK.findall(text)
    hits = [i for i, x in enumerate(toks) if key(x) == w]
    if not hits:
        return None
    ends = {m.start(1) for m in PUNCT_AFTER.finditer(text)}
    pos, breaks = 0, set()
    for i, x in enumerate(toks):
        pos = text.index(x, pos)
        if pos in ends:
            breaks.add(i)
        pos += len(x)
    hits = [j for j in hits if same_word(toks[j], diac)]
    if not hits:
        return None                                    # natives said another word with these letters (خَلَص / خِلِص)
    i = hits[0]
    targets = [x if H.search(x) else _lex_diac(x) for x in toks]   # an undiacritized word: our verified form
    targets[i] = diac
    trace = []
    check_line(targets, phones(_clip_path(s, r)), strict=set(range(len(toks))), hard=set(), construct=set(),
               breaks=breaks, native=None, trace=trace)
    return sorted({(p, why) for wi, p, why in trace if wi == i})


def same_word(native_tok, diac):
    """the native transcript marks this token with the same short vowels as our target (same word, same sense);
    an undiacritized token could be a homograph, so it is not used."""
    import eg_ref
    a, b = eg_ref.marks(native_tok), eg_ref.marks(diac)
    if len(a) != len(b) or not H.search(native_tok):
        return False
    known = [(x[1], y[1]) for x, y in zip(a[:-1], b[:-1]) if x[1] in ("a", "i", "u") and y[1] in ("a", "i", "u")]
    return len(known) >= 1 and all(x == y for x, y in known)


def _lex_diac(x):
    try:
        from eg_lexicon import LEX, AMBIG
        import fisabil_tts as FT
        k = FT.lex_key(x)
        return LEX[k][0] if k in LEX and FT.bare(x) not in AMBIG else x
    except Exception:
        return x


def calibrate(words_diac):
    """words_diac: {bare key: our diacritized target}. Updates egnative.json."""
    table = json.load(open(TABLE, encoding="utf-8")) if os.path.exists(TABLE) else {}
    picks = _pick(list(words_diac))
    fetch([p for v in picks.values() for p in v])
    for w, diac in words_diac.items():
        res, used = [], []
        for s, r in picks[w]:                      # the first K clips where natives say this very word
            x = native_flags(s, r, w, diac)
            if x is not None:
                res.append(x); used.append((s, r))
            if len(res) >= K:
                break
        cnt = collections.Counter(f"{p}|{why}" for x in res for p, why in x)
        table[w] = {"target": diac, "n": len(res), "flags": dict(cnt.most_common()),
                    "clips": [f"{s}:{r}" for s, r in used]}
        print(f"{w} ({diac}): {len(res)} native clips; " +
              (", ".join(f"{k} x{v}" for k, v in cnt.most_common(6)) or "natives pass every check"), flush=True)
    json.dump(table, open(TABLE, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    return table


_W = None


def waivers():
    """{bare key: {(pos, why)}}: vowel-level flags most native speakers also get on that word."""
    global _W
    if _W is None:
        _W = {}
        t = json.load(open(TABLE, encoding="utf-8")) if os.path.exists(TABLE) else {}
        for w, e in t.items():
            n = e.get("n", 0)
            if n < NATIVE_MIN:
                continue
            ok = set()
            for k, c in e["flags"].items():
                p, why = k.split("|", 1)
                if waivable(why) and c / n >= NATIVE_RATE:
                    ok.add((int(p), why))
            if ok:
                _W[w] = (e["target"], ok)
    return _W


def waived(diac, pos, why):
    """True when natives saying this word (with this exact target) get the same flag at the same place."""
    e = waivers().get(key(diac))
    return bool(e) and e[0] == diac and (pos, why) in e[1]


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "index":
        build_index()
    elif cmd == "calibrate":
        from eg_lexicon import LEX
        import fisabil_tts as FT
        ws = {}
        for x in sys.argv[2].split(","):
            ws[key(x)] = LEX[FT.lex_key(x)][0]
        calibrate(ws)
    elif cmd == "show":
        t = json.load(open(TABLE, encoding="utf-8"))
        print(json.dumps(t.get(key(sys.argv[2])), ensure_ascii=False, indent=1))
