"""common.py: what the programs of Lecture 32 share.
The letters of Arabic Wikipedia (38 signs, made by text.py exactly as in Lectures 24 and 27), the 200 test windows that those lectures used,
the trained models (results/models: the models of Lecture 24 and the best model of each size of Lecture 27), and the loss in bits per letter."""
import json, math, os, numpy as np, torch, torch.nn.functional as F
from gpt import GPT

HERE = os.path.dirname(os.path.abspath(__file__)); MODELS = os.environ.get('MODELS') or os.path.join(os.path.dirname(HERE), 'results', 'models')
ABC = ' .' + 'ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىي'; V, T = len(ABC), 128
FAMILY = ['c1e14_L2d64', 'c3e14_L3d96', 'c1e15_L4d128', 'c1e15_L4d192', 'big', 'c3e15_L6d320']      # six sizes, 0.11 to 7.5 million weights (Lectures 27 and 24)
enc = lambda s: [ABC.index(c) for c in s]; dec = lambda v: ''.join(ABC[i] for i in v)


def letters(path): return np.load(path, mmap_mode='r')


def windows(Z, n, lo, hi, seed):
    """n windows of T + 1 letters from Z[lo:hi], with random starts (the same rule as train.py)"""
    g = np.random.default_rng(seed); return torch.from_numpy(np.stack([Z[i:i + T + 1] for i in g.integers(lo, hi - T - 1, n)]).astype(np.int64))


def test_text(Z, n=200): return windows(Z, n, len(Z) - 3_000_000, len(Z), 7)          # the 200 test windows of Lectures 24 and 27: text that no model read


def load(name, folder=MODELS):
    """a trained model and its record (shape, steps, log of its training)"""
    r = json.load(open(f'{folder}/{name}.json')); f = GPT(V, r['T'], r['d'], r['h'], r['L']); f.load_state_dict(torch.load(f'{folder}/{name}.pt', map_location='cpu')); f.eval()
    for p in f.parameters(): p.requires_grad_(False)
    return f, r


def size(f): return sum(p.numel() for p in f.parameters())


@torch.no_grad()
def test_loss(f, X, B=25):
    """test loss: mean of -log2 of the probability given to the true next letter, over every position of the windows X (the test text of Lectures 24 and 27)"""
    s = 0.
    for x in X.split(B): s += float(F.cross_entropy(f(x[:, :-1]).flatten(0, 1), x[:, 1:].flatten(), reduction='sum'))
    return s / (X[:, 1:].numel() * math.log(2))


def probs(f, x):
    """next-letter probabilities at every position of the windows x"""
    with torch.no_grad(): return torch.softmax(f(x[:, :-1]).float(), -1)
