"""code.py OUT.json LETTERS.npy DOOR.pt : the predictor becomes a compressor. 100 000 unseen signs are written as one long binary number by arithmetic coding:
an interval [low, low + width) starts as [0, 1); each sign keeps its own share p of the width. After all signs the width is the product of the p, and
ceil(-log2 width) + 1 bits name a number inside it. Then the number alone is given to a second copy of the network, which must give the text back.
Arithmetic: integers of 32 bits with carry-free renormalisation (Witten, Neal, Cleary 1987); probabilities rounded to n/65536, never 0.
Compared: a fixed number for every sign (log2 38), gzip, bzip2, xz on the same signs, one byte each."""
import bz2, gzip, json, lzma, sys
import numpy as np, torch
from net import Door
torch.set_num_threads(1); L = np.load(sys.argv[2])[-1_000_000:][:100_000]; N = len(L); d = torch.load(sys.argv[3]); net = Door(); net.load_state_dict(d['net']); net.eval(); TOP, HALF, Q = 1 << 32, 1 << 31, 1 << 30


class Guess:
    def __init__(s): s.h = None; s.x = 1; s.ideal = 0.
    def table(s):
        with torch.no_grad(): o, s.h = net(torch.tensor([[s.x]]), s.h)
        p = torch.softmax(o[0, 0].double(), 0).numpy(); n = np.floor(p * (65536 - 38)).astype(int) + 1; n[n.argmax()] += 65536 - n.sum(); return np.concatenate([[0], np.cumsum(n)]).tolist()


def encode(a):
    g = Guess(); lo, hi, wait, out = 0, TOP - 1, 0, []; cost = 0.
    for c in a:
        t = g.table(); w = hi - lo + 1; lo, hi = lo + w * t[c] // 65536, lo + w * t[c + 1] // 65536 - 1; g.x = int(c); cost -= np.log2((t[c + 1] - t[c]) / 65536)
        while True:
            if hi < HALF: b = 0
            elif lo >= HALF: b = 1; lo -= HALF; hi -= HALF
            elif lo >= Q and hi < 3 * Q: wait += 1; lo -= Q; hi -= Q; b = None
            else: break
            if b is not None: out.append(b); out.extend([1 - b] * wait); wait = 0
            lo *= 2; hi = 2 * hi + 1
    wait += 1; b = int(lo >= Q); out.append(b); out.extend([1 - b] * wait); return out, cost


def decode(bit, n):
    g = Guess(); lo, hi, a = 0, TOP - 1, []; bit = bit + [0] * 64; v = int(''.join(map(str, bit[:32])), 2); i = 32
    for _ in range(n):
        t = g.table(); w = hi - lo + 1; x = ((v - lo + 1) * 65536 - 1) // w; c = int(np.searchsorted(t, x, 'right')) - 1; a.append(c); lo, hi = lo + w * t[c] // 65536, lo + w * t[c + 1] // 65536 - 1; g.x = c
        while True:
            if hi < HALF: pass
            elif lo >= HALF: lo -= HALF; hi -= HALF; v -= HALF
            elif lo >= Q and hi < 3 * Q: lo -= Q; hi -= Q; v -= Q
            else: break
            lo *= 2; hi = 2 * hi + 1; v = 2 * v + (bit[i] if i < len(bit) else 0); i += 1
    return np.array(a, np.int8)


bit, cost = encode(L); back = decode(bit, N); raw = L.tobytes()
out = dict(signs=N, fixed=float(np.log2(38)), ours=len(bit) / N, surprise=cost / N, same=bool((back == L).all()), gzip=len(gzip.compress(raw, 9)) * 8 / N, bzip2=len(bz2.compress(raw, 9)) * 8 / N, xz=len(lzma.compress(raw, preset=9)) * 8 / N)
json.dump(out, open(sys.argv[1], 'w')); print(out)
