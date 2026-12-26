"""letters.py TEXT.txt OUT.json [K] [quick] : the same neuron, one for every sign of the Arabic alphabet, learns to guess the next letter of «Kalila wa-Dimna».
Input: the last K signs (one lamp per place and sign, plus the constant 1). Every neuron adds up its weights; the largest sum names the next sign.
Rule of the lecture, for many neurons: only after a wrong guess, the neuron of the right sign adds the input, the neuron that spoke wrongly subtracts it.
Text: first 90 % to learn (SWEEPS times), last 10 % never shown, only to test. Compared with: always the commonest sign, and a table of pairs (which sign follows this one most often)."""
import json, sys, numpy as np, collections
AB = ' ابتثجحخدذرزسشصضطظعغفقكلمنهويةىءأإآؤئ.'


def encode(t): m = {c: i for i, c in enumerate(AB)}; return np.array([m[c] for c in t])


def look(z, K): n, L = len(z), len(AB); return np.stack([z[K - 1 - k:n - 1 - k] + k * L for k in range(K)] + [np.full(n - K, K * L)], 1), z[K:]


def learn(F, y, K, sweeps, r, test):
    L = len(AB); W = np.zeros((L, K * L + 1)); A = np.zeros_like(W); n = 0; log = []
    for s in range(sweeps):
        wrong = 0
        for i in r.permutation(len(y)):
            f = F[i]; g = int(W[:, f].sum(1).argmax()); n += 1
            if g != y[i]: W[y[i], f] += 1; W[g, f] -= 1; A[y[i], f] += n; A[g, f] -= n; wrong += 1
        V = W - A / n; log.append((s + 1, 1 - wrong / len(y), score(W, *test), score(V, *test))); print('sweep', log[-1], flush=True)
    return W, V, log


def score(W, F, y): return float(np.mean(W[:, F].sum(2).argmax(0) == y))


def write(W, K, seed, n, r=None, T=0):
    z = list(encode(seed))
    for _ in range(n):
        f = [z[-1 - k] + k * len(AB) for k in range(K)] + [K * len(AB)]; s = W[:, f].sum(1)
        z.append(int(s.argmax()) if not T else int(r.choice(len(s), p=np.exp((s - s.max()) / T) / np.exp((s - s.max()) / T).sum())))
    return ''.join(AB[i] for i in z)


if __name__ == '__main__':
    t = open(sys.argv[1], encoding='utf-8').read(); quick = 'quick' in sys.argv; K = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 6; z = encode(t); c = int(.9 * len(z)); a, b = z[:c], z[c:]; F, y = look(a, K); test = look(b, K); r = np.random.default_rng(0)
    top = np.bincount(a).argmax(); P = np.zeros((len(AB),) * 2); np.add.at(P, (a[:-1], a[1:]), 1); base = float(np.mean(b[K:] == top)); pair = float(np.mean(P.argmax(1)[b[K - 1:-1]] == b[K:]))
    print('signs', len(z), 'alphabet', len(AB), 'K', K, 'weights', len(AB) * (K * len(AB) + 1), '| commonest sign', repr(AB[top]), round(base, 4), '| pairs', round(pair, 4))
    W, V, log = learn(F, y, K, 1 if quick else 5, r, test)
    for s in ('كليلة ودم', 'قال الاس', 'زعموا ان ', 'فلما سمع الاسد ذلك '):
        s = s if all(ch in AB for ch in s) and len(s) >= K else ' ' * (K - len(s)) + s; print(repr(s), '->', write(V, K, s, 40), '|', write(V, K, s, 60, np.random.default_rng(3), 60))
    json.dump(dict(K=K, AB=AB, base=base, pair=pair, log=log, V=V.round(1).tolist()), open(sys.argv[2], 'w'), ensure_ascii=False)
