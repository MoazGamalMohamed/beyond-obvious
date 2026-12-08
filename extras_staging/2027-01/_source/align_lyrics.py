"""Time the known lyric words of a generated song (for the lyric-video renderers).

Whisper (faster-whisper, word timestamps) listens to the sung track; its words are matched to the
song's lyric words in order (difflib), matched lyric words take Whisper's times, and any lyric words
Whisper missed are spread evenly between their matched neighbours. Prints coverage per line so a
bad take (skipped / garbled lines) is caught before rendering.

Usage (run with the venv that has faster-whisper, e.g. /home/user/cbx/bin/python):
  python align_lyrics.py <song.json> <audio> <out_words.json> [--model small.en]
Writes [[word, t0, t1], ...] and prints the line word counts to put in the film JSON.
"""
import sys, json, re, argparse, difflib


def lyric_lines(song):
    out = []
    for raw in song["lyrics"].splitlines():
        raw = raw.strip()
        if not raw or raw.startswith("["):
            continue
        out.append(raw.split())
    return out


def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower().replace("’", "'"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("song"); ap.add_argument("audio"); ap.add_argument("out")
    ap.add_argument("--model", default="small.en")
    a = ap.parse_args()
    song = json.load(open(a.song))
    lines = lyric_lines(song)
    flat = [(li, w) for li, ln in enumerate(lines) for w in ln]

    from faster_whisper import WhisperModel
    m = WhisperModel(a.model, device="cpu", compute_type="int8")
    prompt = " ".join(w for _, w in flat)
    segs, _ = m.transcribe(a.audio, word_timestamps=True, beam_size=5, language="en",
                           initial_prompt=prompt[:600], vad_filter=False)
    heard = [(w.word.strip(), w.start, w.end) for s in segs for w in (s.words or [])]
    print("heard:", " ".join(h[0] for h in heard))

    A = [norm(w) for _, w in flat]; B = [norm(h[0]) for h in heard]
    times = [None] * len(flat)
    for blk in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            times[blk.a + k] = (heard[blk.b + k][1], heard[blk.b + k][2])
    # fill gaps by spreading between matched neighbours
    n = len(times); i = 0
    while i < n:
        if times[i] is not None:
            i += 1; continue
        j = i
        while j < n and times[j] is None:
            j += 1
        t_lo = times[i - 1][1] if i > 0 else (times[j][0] - 0.4 * (j - i) if j < n else 0.0)
        t_hi = times[j][0] if j < n else t_lo + 0.4 * (j - i)
        step = max(0.12, (t_hi - t_lo) / (j - i))
        for k in range(i, j):
            s0 = t_lo + (k - i) * step
            times[k] = (s0, min(t_hi, s0 + step * 0.9))
        i = j
    words = [[w, round(t[0], 3), round(t[1], 3)] for (_, w), t in zip(flat, times)]
    json.dump(words, open(a.out, "w"), indent=0)
    # coverage report per line
    matched = [False] * n
    for blk in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            matched[blk.a + k] = True
    k = 0
    for li, ln in enumerate(lines):
        c = sum(matched[k:k + len(ln)])
        print(f"L{li:02d} {c}/{len(ln)} {words[k][1]:6.2f}-{words[k + len(ln) - 1][2]:6.2f}  {' '.join(ln)}")
        k += len(ln)
    print("line_word_counts:", [len(ln) for ln in lines])
    print(f"coverage {sum(matched)}/{n} = {sum(matched) / n:.0%}")


if __name__ == "__main__":
    main()
