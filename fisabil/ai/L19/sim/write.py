"""write.py OUT.json LETTERS.npy : Shannon's way of writing with a book and a pin (1948). To add a sign: take the last k signs, open the book at a place by lot,
read on until these k signs are met, copy the sign that follows. No table and no network. k = 0 ... 12. Also: length of the longest piece of the result that stands
word for word in the book (for k = 12 it copies)."""
import json, sys
import numpy as np
from text import write
L = np.load(sys.argv[2])[:100_000_000]; B = L.tobytes(); out = {}
for k in (0, 1, 2, 3, 4, 6, 8, 12):
    r = np.random.default_rng(4); s = B[:0] + bytes([1]) if k else b''; s = B[(i := int(r.integers(1e8 - 1e6))) + B[i:i + 10000].find(b'\x01') + 1:][:k] if k else b''
    while len(s) < 260:
        i = int(r.integers(len(B) - 1_000_000)); past = s[len(s) - k:] if k else b''; j = B.find(past, i); j = B.find(past) if j < 0 else j; s += B[j + k:j + k + 1]
    own = max((n for n in range(5, 200, 5) if any(B.find(s[a:a + n]) >= 0 for a in range(k, len(s) - n, 12))), default=0) if k >= 6 else 0
    out[k] = dict(text=write(np.frombuffer(s, np.int8)), own=own); print(k, own, out[k]['text'], flush=True)
json.dump(out, open(sys.argv[1], 'w'), ensure_ascii=False)
