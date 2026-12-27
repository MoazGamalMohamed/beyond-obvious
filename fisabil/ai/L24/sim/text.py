"""text.py FILE.parquet OUTDIR : the articles become one long line of 38 signs, saved as numbers in letters.npy.
Text: Arabic Wikipedia, dump of 1 November 2023 (huggingface.co/datasets/wikimedia/wikipedia, 20231101.ar, first file; CC BY-SA).
Signs: 0 = space, 1 = full stop, 2...37 = the 36 letters of ABC. Vowel marks are removed. A sentence is kept only if it has nothing but these letters
(and commas, brackets and the like, which become spaces), at least five words, and was not met before. The articles are taken in the order of the file."""
import re, sys
from multiprocessing import Pool
import numpy as np, pyarrow.parquet as pq
ABC = 'ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىي'; NUM = {c: i + 2 for i, c in enumerate(ABC)}; NUM[' '] = 0
MARK = re.compile('[\u0610-\u061a\u0640\u064b-\u065f\u0670]'); SIDE = re.compile('[،؛:,;()"«»“”\'’\\-–—/\u200e\u200f\u200c ]+'); END = re.compile('[.!؟?\n]+')


def work(g):
    f = pq.ParquetFile(sys.argv[1]); out = []; seen = set()
    for t in f.read_row_group(g, columns=['text'])['text'].to_pylist():
        for s in END.split(MARK.sub('', t)):
            s = SIDE.sub(' ', s).strip()
            if s.count(' ') < 4 or s in seen: continue
            try: a = [NUM[c] for c in s]
            except KeyError: continue
            seen.add(s); out.extend(a); out.append(1)
    return np.array(out, np.int8)


def write(a): return ''.join((' .' + ABC)[i] for i in a)


if __name__ == '__main__':
    n = pq.ParquetFile(sys.argv[1]).num_row_groups
    with Pool(3) as p: T = np.concatenate(p.map(work, range(n)))
    np.save(sys.argv[2] + '/letters.npy', T); print(len(T), 'signs', (T == 0).sum() + (T == 1).sum(), 'words'); print(write(T[:600]))
