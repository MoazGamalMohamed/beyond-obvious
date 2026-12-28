"""pairs.py OUT.json KIND SEED [steps] : a network reads m numbers of two digits (79 35 12 ...) and writes them in Arabic words, where the units come before the tens: تسعة و سبعون.
Reader and writer are the gated network of Lecture 18, hidden state of d = 64 numbers each. The writer starts from the last hidden state of the reader.
bag  : that is all it gets (one fixed-length vector).
look : attention before each word: query q = h(writer) Q, keys and values from every hidden state of the reader, a = softmax(q.k/sqrt(d)), c = sum a v.
The same number of steps, the same texts. m is drawn from 1 to 8 in learning; asked with m = 1 ... 12, writing alone word by word.
right[m] = part of the numbers written rightly; whole[m] = part of the texts without any error. map: the weights for one text (rows: words, columns: digits)."""
import json, sys, time
import torch
torch.set_num_threads(1); F = torch.nn.functional; D = 64
ONE = 'واحد اثنان ثلاثة أربعة خمسة ستة سبعة ثمانية تسعة'.split(); TEN = 'عشرون ثلاثون أربعون خمسون ستون سبعون ثمانون تسعون'.split(); W = ['<'] + ONE + TEN + ['أحد', 'اثنا', 'عشر', 'عشرة', 'و', '،', '.']; I = {w: i for i, w in enumerate(W)}


def words(n):
    a, b = divmod(n, 10)
    if a == 1: return ['عشرة'] if b == 0 else [{1: 'أحد', 2: 'اثنا'}.get(b, ONE[b - 1]), 'عشر']
    return [TEN[a - 2]] if b == 0 else [ONE[b - 1], 'و', TEN[a - 2]]


SP = {n: [I[w] for w in words(n)] for n in range(10, 100)}


def text(ns):
    x, y = [], []
    for i, n in enumerate(ns): x += [n // 10, n % 10, 10]; y += SP[n] + [I['،'] if i < len(ns) - 1 else I['.']]
    return x[:-1], y


class Cell(torch.nn.Module):
    """h' = (1 - z) h + z g, as in Lecture 18"""
    def __init__(s, n): super().__init__(); s.E = torch.nn.Embedding(n, D); s.W, s.Z = torch.nn.Linear(D, D), torch.nn.Linear(D, D); s.U, s.Y = torch.nn.Linear(D, D, bias=False), torch.nn.Linear(D, D, bias=False)
    def forward(s, h, x): e = s.E(x); z = torch.sigmoid(s.Z(h) + s.Y(e)); return (1 - z) * h + z * torch.tanh(s.W(h) + s.U(e))


class Net(torch.nn.Module):
    def __init__(s, look):
        super().__init__(); L = lambda: torch.nn.Linear(D, D, bias=False); s.look = look; s.r, s.w = Cell(12), Cell(len(W)); s.m = torch.nn.Linear(D * (1 + look), D); s.o = torch.nn.Linear(D, len(W))
        if look: s.Q, s.K, s.V = L(), L(), L()

    def read(s, X):
        """all rows have the same length"""
        h = torch.zeros(len(X), D); H = []
        for t in range(X.shape[1]): h = s.r(h, X[:, t]); H.append(h)
        H = torch.stack(H, 1); return h, ((s.K(H), s.V(H)) if s.look else None)

    def step(s, h, y, KV):
        h = s.w(h, y); a = None
        if s.look: a = torch.softmax((KV[0] @ s.Q(h)[:, :, None])[:, :, 0] / D ** .5, 1); u = torch.cat([h, (a[:, None] @ KV[1])[:, 0]], 1)
        else: u = h
        return h, s.o(torch.tanh(s.m(u))), a

    def write(s, X, n):
        h, KV = s.read(X); y = torch.zeros(len(X), dtype=torch.long); Y, A = [], []
        for _ in range(n): h, o, a = s.step(h, y, KV); y = o.argmax(1); Y.append(y); A.append(a)
        return torch.stack(Y, 1), A


def some(m, n, g):
    N = torch.randint(10, 100, (n, m), generator=g).tolist(); T = [text(r) for r in N]; k = max(len(y) for _, y in T); return N, torch.tensor([x for x, _ in T]), torch.tensor([y + [-100] * (k - len(y)) for _, y in T])


def score(net, m, n=400):
    N, X, _ = some(m, n, torch.Generator().manual_seed(7)); Y, _ = net.write(X, 4 * m); good = whole = 0
    for r, y in zip(N, Y.tolist()):
        w = ' '.join(W[i] for i in y).split(' .')[0].split(' ، '); ok = [i < len(w) and w[i] == ' '.join(words(v)) for i, v in enumerate(r)]; good += sum(ok); whole += all(ok)
    return good / n / m, whole / n


if __name__ == '__main__':
    kind, seed, steps = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 6000; torch.manual_seed(seed); g = torch.Generator().manual_seed(50 + seed); net = Net(kind == 'look'); opt = torch.optim.Adam(net.parameters(), 3e-3); t0 = time.time(); log = []
    for t in range(steps):
        for q in opt.param_groups: q['lr'] = 3e-3 * min(1, (t + 1) / 100) * (1 - .95 * t / steps)
        m = 1 + (t % 8); _, X, Y = some(m, 64, g); h, KV = net.read(X); y = torch.zeros(len(X), dtype=torch.long); L = 0; c = (Y >= 0).sum()
        for j in range(Y.shape[1]): h, o, _ = net.step(h, y, KV); L = L + F.cross_entropy(o, Y[:, j], ignore_index=-100, reduction='sum'); y = Y[:, j].clamp(min=0)
        opt.zero_grad(); (L / c).backward(); torch.nn.utils.clip_grad_norm_(net.parameters(), 1.); opt.step()
        if t % 500 == 499: log.append([t + 1, float(L / c)]); print(kind, seed, t + 1, round(float(L / c), 4), round(time.time() - t0), flush=True)
    R = dict(kind=kind, seed=seed, weights=sum(p.numel() for p in net.parameters()), log=log, right={}, whole={})
    with torch.no_grad():
        for m in range(1, 13): R['right'][m], R['whole'][m] = score(net, m)
        if kind == 'look':
            x, y = text([79, 35, 12]); Y, A = net.write(torch.tensor([x]), len(y)); R['map'] = dict(read=x, write=[W[i] for i in Y[0].tolist()], a=[[round(float(v), 4) for v in a[0]] for a in A])
            N, X, Y = some(4, 400, torch.Generator().manual_seed(8)); O, A = net.write(X, 16); hit = tot = 0                         # does the word look at its own digit? units -> second digit, tens -> first digit, or the memory just after it
            u = {I[w] for w in ONE + ['أحد', 'اثنا']}; v = {I[w] for w in TEN}; P = {'units': [0.] * 11, 'tens': [0.] * 11}; cnt = {'units': 0, 'tens': 0}
            for b, r in enumerate(N):
                j = 0
                for i, n in enumerate(r):
                    for w in words(n):
                        q = 'units' if I[w] in u else 'tens' if I[w] in v else None
                        if q:
                            if i == 0:                                              # the first number of four
                                cnt[q] += 1
                                for z in range(11): P[q][z] += float(A[j][b, z])
                        j += 1
                    j += 1
            R['place'] = {q: [round(p / max(cnt[q], 1), 3) for p in P[q]] for q in P}
    print({m: round(v, 3) for m, v in R['right'].items()}, R.get('place')); json.dump(R, open(sys.argv[1], 'w'), ensure_ascii=False)
