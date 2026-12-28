"""pieces.py LETTERS.npy OUT.json : byte pair encoding (Sennrich, Haddow, Birch 2016), learned on Arabic Wikipedia: start from letters, merge the most frequent pair of neighbours, again and again.
Then the pieces of GPT-2 (from huggingface.co/openai-community/gpt2, if the computer is online): the same sentence in English and in Arabic."""
import json, sys, collections, urllib.request, numpy as np
ABC = ' .' + 'ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىي'; Z = np.load(sys.argv[1], mmap_mode='r'); text = ''.join(ABC[i] for i in np.array(Z[:60_000_000])); W = collections.Counter(text.replace('.', ' ').split()); K = int(sys.argv[3]) if len(sys.argv) > 3 else 5000
words = [w for w in W]; n = [W[w] for w in words]; S = [list(w) for w in words]; C = collections.Counter(); where = collections.defaultdict(set)
for i, s in enumerate(S):
    for p in zip(s, s[1:]): C[p] += n[i]; where[p].add(i)
total = sum(n); letters = sum(len(s) * k for s, k in zip(S, n)); now = letters; rules, curve = [], [[len(ABC) - 2, letters / total]]
for t in range(1, K + 1):
    p = max(C, key=lambda q: (C[q], q)); c = C[p]; rules.append((p[0], p[1], c)); new = p[0] + p[1]
    for i in list(where[p]):
        s = S[i]
        for q in zip(s, s[1:]): C[q] -= n[i]
        r, j = [], 0
        while j < len(s):
            if j + 1 < len(s) and s[j] == p[0] and s[j + 1] == p[1]: r.append(new); j += 2
            else: r.append(s[j]); j += 1
        now -= (len(s) - len(r)) * n[i]; S[i] = r
        for q in zip(r, r[1:]): C[q] += n[i]; where[q].add(i)
    C = +C if t % 50 == 0 else C; C.pop(p, None); where.pop(p, None)
    if t in (10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000): curve.append([len(ABC) - 2 + t, now / total]); print(t, new, c, round(now / total, 2), flush=True)
def cut(w):
    s = list(w)
    for a, b, _ in rules:
        j = 0
        while j + 1 < len(s):
            if s[j] == a and s[j + 1] == b: s[j:j + 2] = [a + b]
            j += 1
    return s
R = dict(words=total, kinds=len(W), once=sum(1 for v in n if v == 1), letters=letters / total, first=[[a, b, c] for a, b, c in rules[:40]], curve=curve, cut={w: cut(w) for w in ('المدرسة', 'والمدرسة', 'مدرستهم', 'القاهرة', 'زرمبوق', 'الكتاب', 'وسيكتبونها', 'المحاضرة', 'الانتباه')})
try:
    g = lambda f: urllib.request.urlopen('https://huggingface.co/openai-community/gpt2/resolve/main/' + f, timeout=60).read().decode(); voc = json.loads(g('vocab.json')); M = {tuple(l.split()): i for i, l in enumerate(g('merges.txt').split('\n')[1:]) if l}
    bs = list(range(33, 127)) + list(range(161, 173)) + list(range(174, 256)); cs = bs[:]; k = 0
    for b in range(256):
        if b not in bs: bs.append(b); cs.append(256 + k); k += 1
    B = {b: chr(c) for b, c in zip(bs, cs)}; back = {v: k for k, v in B.items()}
    def gpt2(t):
        out = []
        for i, w in enumerate(t.split(' ')):
            s = [B[b] for b in ((' ' if i else '') + w).encode()]
            while len(s) > 1:
                j = min(range(len(s) - 1), key=lambda j: M.get((s[j], s[j + 1]), 1e9))
                if (s[j], s[j + 1]) not in M: break
                s[j:j + 2] = [s[j] + s[j + 1]]
            out += s
        assert all(p in voc for p in out); return out
    R['gpt2'] = dict(size=len(voc), en=len(gpt2('The city was beautiful and the sea was calm')), ar=len(gpt2('كانت المدينة جميلة وكان البحر هادئا')), pieces=[bytes(back[c] for c in p).decode('utf8', 'replace') for p in gpt2('The city was beautiful and the sea was calm')])
except OSError as e: print('the pieces of GPT-2 were not fetched:', e)
json.dump(R, open(sys.argv[2], 'w'), ensure_ascii=False); print(json.dumps(R, ensure_ascii=False)[:3000])
