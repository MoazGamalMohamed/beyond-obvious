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
GAP = float(os.environ.get("HP_GAP", "0.16"))      # silence between lines
MAXP = float(os.environ.get("HP_MAXPAUSE", "0.34"))  # longest pause inside a line (the voice gives ~0.7 s at "...")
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


def to_wav(mp3, wav, words):
    """Decode, trim the voice's long lead/tail silence, shorten long inner pauses; word times follow the cuts."""
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-ac", "1", "-ar", str(SR), wav], check=True)
    x, _ = sf.read(wav, dtype="float32")
    a = max(0.0, words[0]["t0"] - 0.05)
    b = min(len(x) / SR, words[-1]["t1"] + 0.16)
    keep = [(a, b)]
    for w0, w1 in zip(words, words[1:]):           # long pause -> keep MAXP of it (the middle part is cut)
        g = w1["t0"] - w0["t1"]
        if g > MAXP:
            c0, c1 = w0["t1"] + MAXP / 2, w1["t0"] - MAXP / 2
            seg = keep.pop()
            keep += [(seg[0], c0), (c1, seg[1])]
    out, shift, segs = [], 0.0, []
    for s0, s1 in keep:
        segs.append((s0, s1, shift - s0))
        piece = x[int(s0 * SR):int(s1 * SR)].copy()
        f = int(0.006 * SR)                          # tiny fades at every cut, no clicks
        if len(piece) > 2 * f:
            piece[:f] *= np.linspace(0, 1, f); piece[-f:] *= np.linspace(1, 0, f)
        out.append(piece); shift += s1 - s0
    for w in words:
        for s0, s1, off in segs:
            if s0 - 1e-6 <= w["t0"] <= s1 + 1e-6:
                d = w["t1"] - w["t0"]; w["t0"] = max(0.0, w["t0"] + off); w["t1"] = w["t0"] + d
                break
    y = np.concatenate(out)
    sf.write(wav, y, SR, subtype="PCM_16")
    return len(y) / SR


def main():
    ep_path, out = sys.argv[1], sys.argv[2]
    ep = json.load(open(ep_path, encoding="utf-8"))
    args = sys.argv[3:]
    voice = args[args.index("--voice") + 1] if "--voice" in args else ep.get("voice", "ar-SA-HamedNeural")
    rate = args[args.index("--rate") + 1] if "--rate" in args else ep.get("rate", "+0%")
    os.makedirs(out, exist_ok=True)
    tl, t, parts = [], 0.0, []
    with tempfile.TemporaryDirectory() as td:
        for i, ln in enumerate(ep["lines"]):
            mp3, wav = f"{td}/{i}.mp3", f"{out}/line_{i:02d}.wav"
            words = asyncio.run(say(ln["tts"], voice, rate, mp3))
            d = to_wav(mp3, wav, words)
            for w in words:
                w["show"] = plain(w["w"])
                w["t0"] = round(t + w["t0"], 3)
                w["t1"] = round(t + w["t1"], 3)
            tl.append({"i": i, "t0": round(t, 3), "t1": round(t + d, 3), "text": plain(ln["tts"]), "words": words})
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
    meta = {"code": ep["code"], "voice": voice, "rate": rate, "dur": round(t, 3), "lines": tl}
    json.dump(meta, open(f"{out}/timeline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"total {t:.1f}s -> {out}/vo.wav")


if __name__ == "__main__":
    main()
