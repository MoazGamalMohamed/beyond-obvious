"""library.py WIKI.parquet TYDI_DIR OUT.npz : the library of Lecture 30, and the questions that people ask it.
Questions: TyDi QA, Arabic part (Clark et al., TACL 2020; Apache 2.0): 14 805 questions for training and 921 for the test, written by people who did not know the answer; each comes with the page of the Arabic Wikipedia that answers it.
Library: these pages, and then pages of 100 words cut from the Arabic Wikipedia (dump of 1 November 2023, CC BY-SA), from articles whose title is not among the articles of the questions.
A word is kept without vowel marks, with one spelling of alef, and without the small pieces that Arabic glues to it: و ف ب ك ل ال in front, ها ان ات ون ين يه ية ه ة ي behind (the "light10" rule of Larkey, Ballesteros & Connell, SIGIR 2002).
OUT.npz: words (numbers of all pages one after another), start (where each page begins), qwords, qstart, gold (the right page of every question), n_train, surface forms in OUT_vocab.json."""
import json, sys
import numpy as np, pyarrow.parquet as pq
from engine import stem, words                                                          # the same words as in the small search engine
PAGES, SIZE = 1 << 18, 100


if __name__ == '__main__':
    W, T, OUT = sys.argv[1:4]; vocab, first, memo = {}, [], {}
    def num(ws):
        r = []
        for w in ws:
            i = memo.get(w)
            if i is None:
                s = stem(w); i = vocab.get(s)
                if i is None: i = vocab[s] = len(vocab); first.append(w)
                memo[w] = i
            r.append(i)
        return r
    pages, where, Q, gold, titles, ntr = [], {}, [], [], set(), 0
    for part in ('train', 'validation'):
        d = pq.read_table(f'{T}/secondary_task_{part}-00000-of-00001.parquet').to_pydict()
        for i, c, q, t in zip(d['id'], d['context'], d['question'], d['title']):
            if not i.startswith('arabic'): continue
            titles.add(t.strip()); c = c.strip()
            if c not in where: where[c] = len(pages); pages.append(num(words(c)))
            Q.append(num(words(q))); gold.append(where[c])
        if part == 'train': ntr = len(Q)
    own = len(pages); f = pq.ParquetFile(W)
    for g in np.random.default_rng(0).permutation(f.num_row_groups):
        t = f.read_row_group(int(g), columns=['title', 'text']).to_pydict()
        for a, b in zip(t['title'], t['text']):
            if a.strip() in titles: continue
            w = words(b)
            for k in range(0, len(w) - SIZE + 1, SIZE): pages.append(num(w[k:k + SIZE]))
        if len(pages) >= PAGES: break
    pages = pages[:PAGES]; cat = lambda L: (np.array([x for p in L for x in p], np.int32), np.cumsum([0] + [len(p) for p in L]))
    a, b = cat(pages); c, e = cat(Q); np.savez(OUT, words=a, start=b, qwords=c, qstart=e, gold=np.array(gold), n_train=ntr, own=own); json.dump(first, open(OUT.replace('.npz', '_vocab.json'), 'w'), ensure_ascii=False)
    print(len(pages), 'pages,', own, 'of them answer questions;', len(a), 'words,', len(vocab), 'different;', ntr, '+', len(Q) - ntr, 'questions')
