"""words.py FILE.parquet OUTDIR : reads the articles, cuts them into words, gives every word a number.
Text: Arabic Wikipedia, dump of 1 November 2023 (huggingface.co/datasets/wikimedia/wikipedia, 20231101.ar, first file; CC BY-SA). Writes tokens.npy (the text as numbers, -1 between articles) and vocab.json.
Rules, and no others: vowel marks are removed; the spellings of alef (أ إ آ ا) count as one word and the most frequent spelling is shown; a leading و is cut off as the word "and" if what remains is itself a more frequent word."""
import json, re, sys
from collections import Counter, defaultdict
from multiprocessing import Pool
import numpy as np, pyarrow.parquet as pq
V = 20000; MARK = re.compile('[\u0610-\u061a\u0640\u064b-\u065f\u0670]'); WORD = re.compile('[\u0621-\u063a\u0641-\u064a]+'); ALEF = str.maketrans('أإآ', 'ااا')


def read(g):
    f = pq.ParquetFile(sys.argv[1]); return [WORD.findall(MARK.sub('', t)) for t in f.read_row_group(g, columns=['text'])['text'].to_pylist()]
def count(g): C = Counter(); [C.update(t) for t in read(g)]; return C
def number(g):
    out = []
    for t in read(g):
        for w in t: out.extend(NUM.get(w) or (-2,))
        out.append(-1)
    return np.array(out, np.int32)


if __name__ == '__main__':
    n = pq.ParquetFile(sys.argv[1]).num_row_groups; raw = Counter()
    with Pool(4) as p:
        for C in p.imap_unordered(count, range(n)): raw.update(C)
    one = Counter(); spell = defaultdict(Counter)
    for w, c in raw.items(): k = w.translate(ALEF); one[k] += c; spell[k][w] += c
    cut = {k: k[1:] for k, c in one.items() if len(k) > 3 and k[0] == 'و' and one.get(k[1:], 0) > c}; final = Counter()
    for k, c in one.items():
        if k in cut: final[cut[k]] += c; final['و'] += c
        else: final[k] += c
    top = [k for k, _ in final.most_common(V)]; idx = {k: i for i, k in enumerate(top)}; NUM = {}
    for w in raw:
        k = w.translate(ALEF); parts = ['و', cut[k]] if k in cut else [k]
        if any(q in idx for q in parts): NUM[w] = tuple(idx.get(q, -2) for q in parts)
    with Pool(4) as p: T = np.concatenate(p.map(number, range(n)))
    show = lambda k: spell[k].most_common(1)[0][0] if k in spell else k
    np.save(sys.argv[2] + '/tokens.npy', T); json.dump(dict(words=[show(k) for k in top], count=[final[k] for k in top], articles=int((T == -1).sum()), total=int((T != -1).sum()), kept=int((T >= 0).sum()), different=len(one)), open(sys.argv[2] + '/vocab.json', 'w'), ensure_ascii=False)
