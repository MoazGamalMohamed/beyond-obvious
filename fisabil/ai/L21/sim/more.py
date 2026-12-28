"""more.py OUT.json : two checks of the deeper pages of Lecture 21.
1 two meanings: one attention step with the real vectors of Lecture 17 (vectors17.json: a few words, learned from Arabic Wikipedia, text CC BY-SA), before any learning (W = 1, vectors of length 1, score = cosine). How near is the vector of 'eye / spring' to other words, alone and in two sentences?
2 rotating instead of adding: q(t) = R_t q, k(s) = R_s k. The score must depend only on s - t, and no vector may change its length."""
import json, os, sys
import numpy as np
X = {w: np.array(v) / np.linalg.norm(v) for w, v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vectors17.json'), encoding='utf-8')).items()}; R = {}
near = lambda v, w: float(X[w] @ v / np.linalg.norm(v)); WHO, TO = 'عين', ('البصر', 'العينين', 'ينابيع', 'مياه', 'رئيسا')
def look(words):
    A = np.array([X[w] for w in words]); t = words.index(WHO); a = np.exp(A @ A[t]); a /= a.sum(); return A[t] + a @ A
R['alone'] = {w: near(X[WHO], w) for w in TO}
for name, s in (('child', 'فحص الطبيب عين الطفل'), ('water', 'شرب من عين الماء')): R[name] = {w: near(look(s.split()), w) for w in TO}
[print(n, {w: round(v, 2) for w, v in R[n].items()}) for n in ('alone', 'child', 'water')]
d = 64; w = 10000. ** (-np.arange(0, d, 2) / d); g = np.random.default_rng(0)
def turn(x, t): a, b = x[0::2], x[1::2]; c, s = np.cos(w * t), np.sin(w * t); y = np.empty(d); y[0::2], y[1::2] = c * a + s * b, -s * a + c * b; return y
worst = [0, 0]
for _ in range(2000):
    q, k = g.normal(size=(2, d)); t, s, m = g.integers(0, 5000, 3); e = turn(q, t) @ turn(k, s); worst[0] = max(worst[0], abs(e - turn(q, t + m) @ turn(k, s + m)), abs(e - q @ turn(k, int(s) - int(t)))); worst[1] = max(worst[1], abs(np.linalg.norm(turn(q, t)) / np.linalg.norm(q) - 1))
R['rotary'] = dict(moved=float(worst[0]), length=float(worst[1])); print(R['rotary']); json.dump(R, open(sys.argv[1], 'w'), ensure_ascii=False)
