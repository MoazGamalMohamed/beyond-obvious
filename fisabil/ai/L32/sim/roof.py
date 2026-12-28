"""roof.py OUT.json [ROUNDS] : the limit of memory bandwidth, measured on this computer.
  W    : bytes per second that the processor reads from the main memory (the fastest reading of a table of 1 GB: its sum, or its product with one vector)
  F    : operations per second on numbers already near the processor (a matrix of 4096 x 4096 times another)
  t(m) : one layer of n x n weights (n = 16384: 1 GB) applied to m letters at once (m letters served by one reading)
Lower bound of the roofline model (Williams, Waterman and Patterson 2009): t(m) >= max(2 n^2 m / F, 4 n^2 / W):
the weights (4 bytes each) must come from memory once, whatever m is, and every weight costs two operations (multiply, add) for every letter.
The weights are first put in the order in which the processor reads them (the packing of the oneDNN library, as programs that serve models do);
without it the library copies the whole table again at every product, and the copy costs more than the reading.
Every time is the best of ROUNDS rounds (a second run with the same OUT.json goes on from the first): other programs only slow it down. Run it on a quiet computer."""
import json, os, sys, time, torch

N_SIDE, LETTERS = 16384, [2 ** k for k in range(10)]


def clock(fn):
    s = time.perf_counter(); fn(); return time.perf_counter() - s


if __name__ == '__main__':
    torch.set_num_threads(int(os.environ.get('OMP_NUM_THREADS', '4'))); rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    n = N_SIDE; torch.manual_seed(0); Wt = torch.rand(n, n); v = torch.rand(n); A = torch.randn(4096, 4096)
    old = json.load(open(sys.argv[1])) if os.path.exists(sys.argv[1]) else None                                                   # a second run keeps the better time of both
    read, calc, t = ([4 * n * n / old['W']], [2 * 4096 ** 3 / old['F']], {r['m']: [r['t']] for r in old['rows']}) if old else ([], [], {m: [] for m in LETTERS})
    for k in range(rounds):
        for m in LETTERS:
            x = torch.randn(m, n); pack = torch.ops.mkldnn._reorder_linear_weight(Wt, m); layer = lambda: torch.ops.mkldnn._linear_pointwise(x, pack, None, 'none', [], '')
            y = layer()
            if k == 0 and m < 4: assert torch.allclose(y, x @ Wt.T, rtol=1e-3, atol=1e-2)                                         # the same layer as the plain product
            t[m] += [clock(layer) for _ in range(5 if m < 64 else 2 if m < 256 else 1)]; read += [clock(lambda: Wt.sum()), clock(lambda: Wt @ v)]; del pack
        calc += [clock(lambda: A @ A) for _ in range(2)]; print('round %d done' % (k + 1), flush=True)
    F, W = 2 * 4096 ** 3 / min(calc), 4 * n * n / min(read + t[1]); out = dict(threads=torch.get_num_threads(), n=n, F=F, W=W, rows=[])
    for m in LETTERS:
        s, pred = min(t[m]), max(2 * n * n * m / F, 4 * n * n / W); out['rows'].append(dict(m=m, t=s, pred=pred, per_letter=s / m))
        print('m %5d  %.4f s  bound %.4f s  ratio %.2f  per letter %.2e s' % (m, s, pred, s / pred, s / m))
    out['ridge'] = F / W * 4 / 2                                                                                                    # m at which both limits meet (4 bytes, 2 operations per weight)
    print('W %.1f GB/s, F %.1f GFLOP/s, F / W %.1f operations per byte, both limits meet at m = %.0f' % (W / 1e9, F / 1e9, F / W, out['ridge'])); json.dump(out, open(sys.argv[1], 'w'), indent=1)
