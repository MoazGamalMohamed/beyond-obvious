"""roof.py OUT.json : the wall of memory, measured on this computer.
  W    : bytes per second that the processor reads from the main memory (the sum of a table of 512 MB)
  F    : operations per second on numbers already near the processor (a matrix of 4096 x 4096 times another)
  t(B) : one layer of n x n weights (n = 8192: 256 MB, larger than every cache) applied to B letters at once
Prediction of the roofline model (Williams, Waterman and Patterson 2009): t(B) = max(2 n^2 B / F, 4 n^2 / W):
the weights must come from memory once, whatever B is, and every weight costs two operations (multiply, add) for every letter.
Run it on a quiet computer: other programs take its memory and its cores."""
import json, sys, time, torch


def best(fn, k=5):
    fn(); t = []
    for _ in range(k): s = time.perf_counter(); fn(); t.append(time.perf_counter() - s)
    return min(t)


if __name__ == '__main__':
    torch.set_num_threads(int(__import__('os').environ.get('OMP_NUM_THREADS', '4'))); out = dict(threads=torch.get_num_threads())
    a = torch.rand(128 * 2 ** 20); out['W'] = a.numel() * 4 / best(lambda: a.sum()); del a                                   # bytes per second
    A = torch.randn(4096, 4096); out['F'] = 2 * 4096 ** 3 / best(lambda: A @ A, 3); del A                                     # operations per second
    n = 8192; Wt = torch.randn(n, n); out['n'] = n; out['rows'] = []
    for Bt in [2 ** k for k in range(12)]:
        x = torch.randn(Bt, n); t = best(lambda: x @ Wt.T, 7 if Bt < 64 else 3); pred = max(2 * n * n * Bt / out['F'], 4 * n * n / out['W'])
        out['rows'].append(dict(B=Bt, t=t, pred=pred, per_letter=t / Bt)); print('B %5d  %.4f s  prediction %.4f s  per letter %.2e s' % (Bt, t, pred, t / Bt), flush=True)
    Wb = Wt.to(torch.bfloat16); xb = torch.randn(1, n, dtype=torch.bfloat16); out['bf16_B1'] = best(lambda: xb @ Wb.T, 7)
    out['ridge'] = out['F'] / out['W'] * 4 / 2                                                                                   # letters at which both limits meet (4 bytes, 2 operations per weight)
    print('W %.1f GB/s, F %.1f GFLOP/s, ridge at B = %.0f; 16-bit weights, one letter: %.4f s' % (out['W'] / 1e9, out['F'] / 1e9, out['ridge'], out['bf16_B1']))
    json.dump(out, open(sys.argv[1], 'w'), indent=1)
