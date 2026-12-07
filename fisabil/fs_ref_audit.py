# -*- coding: utf-8 -*-
"""Rebuild egref_index.json.gz (native Egyptian vocalizations, see eg_ref.py) and list every lexicon word that
disagrees with it. Reads only the text columns of HF Rabe3/egyptian-arabic-tts-diacritized (~1 s per shard).
Run: python -I fs_ref_audit.py [build]"""
import collections, gzip, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)


def build():
    import pyarrow.parquet as pq
    from huggingface_hub import HfFileSystem
    fs = HfFileSystem(); H = re.compile("[ً-ْٰـ]")
    TOK = re.compile(r"[ء-يً-ْٰ]+")
    import eg_ref as R
    idx, src = collections.defaultdict(collections.Counter), collections.Counter()
    for i in range(139):
        p = f"datasets/Rabe3/egyptian-arabic-tts-diacritized/data/train-{i:05d}-of-00139.parquet"
        with fs.open(p, "rb", block_size=1 << 20) as f:
            t = pq.ParquetFile(f).read(columns=["source", "text_merged"]).to_pydict()
        for s, m in zip(t["source"], t["text_merged"]):
            if s == "masri":                      # non-commercial rows: left out
                continue
            src[s] += 1
            for w in TOK.findall(m or ""):
                if H.search(w):
                    idx[R.norm_letters(H.sub("", w))][w] += 1
    data = {"source": "HF Rabe3/egyptian-arabic-tts-diacritized text_merged (lahgtna + mostafa rows)",
            "rows": dict(src), "forms": {k: dict(v.most_common(8)) for k, v in idx.items()}}
    gzip.open(os.path.join(HERE, "egref_index.json.gz"), "wt", encoding="utf-8").write(
        json.dumps(data, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    if sys.argv[1:] == ["build"]:
        build()
    import eg_ref as R
    from eg_lexicon import LEX
    for k, mine, ex, d in R.check_words(list(LEX), LEX):
        print(k, mine, ex, d)
