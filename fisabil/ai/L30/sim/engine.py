"""engine.py FOLDER "QUESTION" [PAGES] : a complete small search engine for Arabic texts, written with nothing but Python.
It reads every .txt file of the folder, cuts it into pages of 100 words, and answers a question with the pages that carry its words, best page first, each with its source.
  surprise of a word   s_w = ln(1 + (N - n_w + 1/2) / (n_w + 1/2))        N pages, n_w of them hold the word: a rare word tells much, a word of every page almost nothing
  score of a page      sum over the words shared with the question of   s_w (k1 + 1) f / (f + k1 (1 - b + b L / Lmean))        f = how often the page says the word, L = its length
The index is the one at the end of a book: for every word the list of its pages. A question visits only these lists, never the whole library."""
import collections, glob, math, os, re, sys
MARK = re.compile('[\u0610-\u061a\u0640\u064b-\u065f\u0670]'); WORD = re.compile('[\u0621-\u063a\u0641-\u064a]+|[0-9]+|[A-Za-z]+'); ALEF = str.maketrans('أإآٱ', 'اااا')
FRONT = ('وال', 'بال', 'كال', 'فال', 'لل', 'ال'); BACK = ('ها', 'ان', 'ات', 'ون', 'ين', 'يه', 'ية', 'ه', 'ة', 'ي'); K1, B, SIZE = .9, .4, 100


def stem(w):
    """light10 (Larkey, Ballesteros & Connell, SIGIR 2002): cut one و (if 3 letters remain), one article with its glued letter (if 2 remain), then the endings of the list, each once, if 2 letters remain"""
    if not '\u0621' <= w[0] <= '\u064a': return w.lower()
    if w[0] == 'و' and len(w) > 3: w = w[1:]
    for p in FRONT:
        if w.startswith(p) and len(w) >= len(p) + 2: w = w[len(p):]; break
    for s in BACK:
        if w.endswith(s) and len(w) >= len(s) + 2: w = w[:-len(s)]
    return w


def words(t): return WORD.findall(MARK.sub('', t).translate(ALEF))


class Library:
    def __init__(s, folder):
        s.pages, s.length, s.index = [], [], collections.defaultdict(dict)                       # index: word -> {page: how often the page says it}
        for path in sorted(glob.glob(os.path.join(folder, '**', '*.txt'), recursive=True)):
            text = open(path, encoding='utf-8', errors='replace').read().split()
            for k in range(0, len(text), SIZE): s.add(' '.join(text[k:k + SIZE]), f'{os.path.relpath(path, folder)}, page {k // SIZE + 1}')
        s.mean = sum(s.length) / max(1, len(s.length))

    def add(s, text, source):
        f = collections.Counter(stem(w) for w in words(text))
        if f:
            for w, c in f.items(): s.index[w][len(s.pages)] = c
            s.pages.append((source, text)); s.length.append(sum(f.values()))

    def surprise(s, w): n = len(s.index.get(w, ())); return math.log(1 + (len(s.pages) - n + .5) / (n + .5))

    def ask(s, question, most=3):
        """the best pages: [(score, source, text, {word: surprise} of the shared words)]"""
        score, shared = collections.defaultdict(float), collections.defaultdict(dict)
        for w in {stem(w) for w in words(question)}:
            for p, f in s.index.get(w, {}).items(): score[p] += s.surprise(w) * (K1 + 1) * f / (f + K1 * (1 - B + B * s.length[p] / s.mean)); shared[p][w] = s.surprise(w)
        return [(score[p], *s.pages[p], shared[p]) for p in sorted(score, key=score.get, reverse=True)[:most]]


if __name__ == '__main__':
    lib = Library(sys.argv[1]); q = sys.argv[2]; print(len(lib.pages), 'pages,', len(lib.index), 'different words; to point at one page a question needs', round(math.log(max(1, len(lib.pages))), 1), 'of surprise')
    for score, source, text, got in lib.ask(q, int(sys.argv[3]) if len(sys.argv) > 3 else 3): print(f'\n{score:5.1f}  {source}   shared surprise {sum(got.values()):.1f}:', ', '.join(f'{w} {v:.1f}' for w, v in sorted(got.items(), key=lambda a: -a[1]))); print('      ', text)
