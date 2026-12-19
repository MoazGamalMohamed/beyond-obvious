"""Narration for the how-it's-built / puzzle line (standard Arabic, free Edge neural voices).

    python vo.py episodes/FS-H001.json OUTDIR [--voice ar-SA-HamedNeural] [--rate +6%]

Writes OUTDIR/vo.wav (all lines, short gaps) and OUTDIR/timeline.json:
  {"dur": total_s, "lines": [{"i", "t0", "t1", "text", "words": [{"w", "show", "t0", "t1"}]}]}
Word times come from the voice's own word boundaries, so captions sit on the spoken word.
The captions show the word without harakat; the voice reads the vowelled text.
"""
import asyncio, json, os, re, subprocess, sys, tempfile

import edge_tts
import numpy as np
import soundfile as sf

HARAKAT = re.compile(r"[\u064B-\u0652\u0670\u0640]")
PROXY = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
GAP = float(os.environ.get("HP_GAP", "0.10"))      # silence between lines
MAXP = float(os.environ.get("HP_MAXPAUSE", "0.26"))  # longest pause inside a line (the voice gives ~0.7 s at "...")
SR = 48000


def plain(w):
    return HARAKAT.sub("", w)


async def say(text, voice, rate, mp3):
    kw = {"proxy": PROXY} if PROXY else {}
    c = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary", **kw)
    words = []
    with open(mp3, "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append({"w": ch["text"], "t0": ch["offset"] / 1e7,
                              "t1": (ch["offset"] + ch["duration"]) / 1e7})
    return words


KASRA = ("\u0650", "\u064d")
STOPS = ("...", "…", ".", "!", "؟", "?")


def spoken(text):
    """moaz Dec 19: a word after a preposition (any genitive) must be HEARD with its kasra, also at a stop.
    The voice drops a final short vowel before a full stop, so (a) a stop right after a word that ends in kasra
    becomes a comma (the voice keeps the vowel there), and (b) a line that ends in kasra gets a throw-away tail
    word «وَ» that is voiced and then cut off exactly at its start. Returns (text_to_voice, has_tail)."""
    toks = text.split()
    for k, w in enumerate(toks):
        for st in STOPS:
            core = w[: -len(st)] if w.endswith(st) else None
            if core and core.endswith(KASRA) and k < len(toks) - 1:
                toks[k] = core + "،"
                break
    last = toks[-1]
    core = last
    for st in STOPS + ("،",):
        if core.endswith(st):
            core = core[: -len(st)]
            break
    if core.endswith(KASRA):
        toks[-1] = core + "، وَ"
        return " ".join(toks), True
    return " ".join(toks), False


def to_wav(mp3, wav, words, tempo=1.0, cut=None):
    """Decode, trim the voice's long lead/tail silence, shorten long inner pauses; word times follow the cuts.
    Cuts are placed only where the audio itself is silent (measured), never by the word clock, so no word end
    can be clipped."""
    # tempo: the line is voiced at natural speed (the reading that passed the listening check) and then made
    # faster without changing pitch or any sound, so the checked reading is exactly the one that ships
    how = f"atempo={tempo}" if os.environ.get("HP_STRETCH") == "atempo" else f"rubberband=tempo={tempo}:pitchq=quality:transients=crisp"
    af = ["-af", how] if abs(tempo - 1) > 1e-3 else []
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-ac", "1", "-ar", str(SR)] + af + [wav], check=True)
    for w in words:
        w["t0"] /= tempo; w["t1"] /= tempo
    x, _ = sf.read(wav, dtype="float32")
    if cut is not None:                              # drop the tail word: cut where it starts, short fade
        n = int(cut / tempo * SR)
        x = x[:n].copy()
        f = int(0.012 * SR)
        x[-f:] *= np.linspace(1, 0, f)
        sf.write(wav, x, SR, subtype="PCM_16")
    hop = SR // 200                                  # 5 ms
    nb = len(x) // hop
    rms = np.sqrt((x[:nb * hop].reshape(nb, hop) ** 2).mean(1) + 1e-12)
    thr = max(rms.max() * 10 ** (-46 / 20), 10 ** (-58 / 20))
    loud = rms > thr
    idx = np.flatnonzero(loud)
    a = max(0.0, idx[0] * hop / SR - 0.03)           # first sound - 30 ms
    b = min(len(x) / SR, (idx[-1] + 1) * hop / SR + 0.09)   # last sound + 90 ms
    keep = [(a, b)]
    runs, k = [], idx[0]
    while k <= idx[-1]:                              # silent runs strictly inside the speech
        if not loud[k]:
            j = k
            while j <= idx[-1] and not loud[j]:
                j += 1
            runs.append((k * hop / SR, j * hop / SR))
            k = j
        else:
            k += 1
    for r0, r1 in runs:
        if r1 - r0 > MAXP:                           # keep MAXP of it, cut the middle (pure silence)
            c0, c1 = r0 + MAXP / 2, r1 - MAXP / 2
            seg = keep.pop()
            keep += [(seg[0], c0), (c1, seg[1])]
    out, shift, segs = [], 0.0, []
    for s0, s1 in keep:
        segs.append((s0, s1, shift - s0))
        piece = x[int(s0 * SR):int(s1 * SR)].copy()
        f = int(0.004 * SR)                          # tiny fades inside the silence, no clicks
        if len(piece) > 2 * f:
            piece[:f] *= np.linspace(0, 1, f); piece[-f:] *= np.linspace(1, 0, f)
        out.append(piece); shift += s1 - s0
    for w in words:
        d = w["t1"] - w["t0"]
        t0 = w["t0"]
        for s0, s1, off in segs:
            if t0 <= s1 + 1e-6:                      # inside this kept piece, or in the cut just before it
                w["t0"] = max(0.0, max(t0, s0) + off)
                break
        w["t1"] = w["t0"] + d
    y = np.concatenate(out)
    sf.write(wav, y, SR, subtype="PCM_16")
    return len(y) / SR


def main():
    ep_path, out = sys.argv[1], sys.argv[2]
    ep = json.load(open(ep_path, encoding="utf-8"))
    args = sys.argv[3:]
    voice = args[args.index("--voice") + 1] if "--voice" in args else ep.get("voice", "ar-SA-HamedNeural")
    rate = args[args.index("--rate") + 1] if "--rate" in args else ep.get("rate", "+0%")
    tempo = float(args[args.index("--tempo") + 1]) if "--tempo" in args else float(ep.get("tempo", 1.0))
    redo = {int(x) for x in args[args.index("--redo") + 1].split(",")} if "--redo" in args else set()
    os.makedirs(out, exist_ok=True)
    tl, t, parts = [], 0.0, []
    with tempfile.TemporaryDirectory() as td:
        for i, ln in enumerate(ep["lines"]):
            mp3, wav = f"{td}/{i}.mp3", f"{out}/line_{i:02d}.wav"
            keep = f"{out}/line_{i:02d}.json"
            if "--reuse" in args and os.path.exists(keep) and i not in redo:
                k = json.load(open(keep, encoding="utf-8"))
            else:
                k = None
            if k and k["tts"] == ln["tts"] and k["rate"] == rate and k["tempo"] == tempo and os.path.exists(wav):
                words, d = k["words"], k["d"]       # a take that already passed the listening check
            else:
                text, tail = spoken(ln["tts"])
                words = asyncio.run(say(text, voice, rate, mp3))
                cut = None
                if tail:
                    cut = words[-1]["t0"] - 0.005          # the tail «وَ» starts here
                    words = words[:-1]
                d = to_wav(mp3, wav, words, tempo, cut)
                json.dump({"tts": ln["tts"], "rate": rate, "tempo": tempo, "d": d, "words": words},
                          open(keep, "w", encoding="utf-8"), ensure_ascii=False)
            words = [dict(w) for w in words]
            shown = ln.get("show", "").split()
            if shown and len(shown) != len(words):
                raise SystemExit(f"line {i}: show has {len(shown)} words, the voice returned {len(words)}")
            for k, w in enumerate(words):
                w["show"] = shown[k] if shown else plain(w["w"])
                w["t0"] = round(t + w["t0"], 3)
                w["t1"] = round(t + w["t1"], 3)
            tl.append({"i": i, "t0": round(t, 3), "t1": round(t + d, 3), "text": plain(ln["tts"]), "tts": ln["tts"],
                       "words": words})
            parts.append(wav)
            t += d + GAP
            print(f"line {i:02d} {d:5.2f}s {len(words)} words")
    # concat with gaps
    with tempfile.TemporaryDirectory() as td:
        sil = f"{td}/gap.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono",
                        "-t", str(GAP), sil], check=True)
        lst = f"{td}/list.txt"
        with open(lst, "w") as f:
            for p in parts:
                f.write(f"file '{os.path.abspath(p)}'\nfile '{sil}'\n")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                        "-c:a", "pcm_s16le", f"{out}/vo.wav"], check=True)
    meta = {"code": ep["code"], "voice": voice, "rate": rate, "dur": round(t, 3), "lines": tl,
            "ear_ok": ep.get("ear_ok", [])}
    json.dump(meta, open(f"{out}/timeline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"total {t:.1f}s -> {out}/vo.wav")


if __name__ == "__main__":
    main()
