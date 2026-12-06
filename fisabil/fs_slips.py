# -*- coding: utf-8 -*-
"""Slip statistics: which words the voice keeps getting wrong, learned from every take in out/*.log.

    python -I fs_slips.py [logdir...] -> writes slip_stats.json {word: [fails, takes]} and prints the worst words
fs_make.py `check` reads slip_stats.json and flags a script word that failed in >= RISK of >= MIN_TAKES takes,
so the line is reworded BEFORE voicing (each failed line otherwise costs a whole extra build). The gate itself is
unchanged: a flagged word may still be voiced, it simply has to pass like every other word.
"""
import os, re, sys, json, glob, ast
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

HERE = os.path.dirname(os.path.abspath(__file__))
STATS = os.path.join(HERE, "slip_stats.json")
RISK, MIN_TAKES = 0.6, 12
HAR = re.compile(r"[ً-ْٰ]")
TOK = re.compile(r"[ء-يً-ْٰ]+")


def bare(w):
    return HAR.sub("", w)


def scan(paths):
    stats = {}
    for f in paths:
        text = None
        for line in open(f, encoding="utf-8", errors="ignore"):
            m = re.match(r"\[\d+\] [PE]/\S+: (.*)$", line)
            if m:
                text = m.group(1); continue
            m = re.match(r"\s+take \d+: bad=\d+ (\[.*\]) whisper=", line)
            if m and text:
                try:
                    failed = {bare(w) for w, _ in ast.literal_eval(m.group(1))}
                except Exception:
                    continue
                for t in set(bare(x) for x in TOK.findall(text)):
                    s = stats.setdefault(t, [0, 0]); s[1] += 1
                for t in failed:
                    if t in stats:
                        stats[t][0] += 1
    return stats


def risky(text, stats=None):
    """[(word, fail share, takes)] for the words of `text` the voice usually gets wrong."""
    if stats is None:
        stats = json.load(open(STATS)) if os.path.exists(STATS) else {}
    out = []
    for t in dict.fromkeys(bare(x) for x in TOK.findall(text)):
        f, n = stats.get(t, (0, 0))
        if n >= MIN_TAKES and f / n >= RISK:
            out.append((t, round(f / n, 2), n))
    return out


if __name__ == "__main__":
    extra = [f for a in sys.argv[1:] for f in glob.glob(os.path.join(a, "*.log"))]   # more log folders (run artifacts)
    st = scan(sorted(glob.glob(os.path.join(HERE, "out", "*.log"))) + extra)
    json.dump(dict(sorted(st.items())), open(STATS, "w"), ensure_ascii=False, indent=0)
    worst = sorted(((f / n, n, w) for w, (f, n) in st.items() if n >= MIN_TAKES and f / n >= RISK), reverse=True)
    print(f"{len(st)} words seen; {len(worst)} risky (fail >= {RISK:.0%} of >= {MIN_TAKES} takes):")
    for r, n, w in worst:
        print(f"  {w}: {r:.0%} of {n}")
