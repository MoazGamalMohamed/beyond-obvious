"""learn.py OUT.json [k seed] ... : Lecture 29, part 5. Can the check of the final answer alone repair the steps?
A careless teacher writes the places of the ball for questions of k swaps, and every step of his goes wrong with probability eps0 = 0.2 (to one of the 4 other cups, by dice).
1. Imitation: the machine learns his pages. The entropy rule of Lecture 28 says that it copies his error rate too.
2. Rounds: the machine writes a chain for each of M new questions; a chain is kept only if its LAST place is right (nobody looks at the steps); the machine learns the kept chains; again.
   Theory (notes, eq. (round)): a step keeps the place with chance lam = 1 - 5 eps/4 and otherwise forgets it (one of the 5 cups by lot), so a kept chain has the step error
   eps' = eps (1 - lam^(k-1)) / (1 + 4 lam^k)."""
import json, sys, time
from cups import *


def rule(e, k): lam = 1 - 1.25 * e; return e * (1 - lam ** (k - 1)) / (1 + 4 * lam ** k)


def wrong_steps(p0, S, A):
    """was every step obeyed? the place before it is the machine's own"""
    prev = torch.cat([p0[:, None], A[:, :-1]], 1); return MOVE[S, prev] != A


def run(k, seed, M=16000, rounds=9, eps0=.2, L=1, d=64, B=256, first=1500, again=300):
    g = torch.Generator().manual_seed(100 + seed); f = machine(k, L, seed, True, d, 4); t0 = time.time()
    def careless(i): p0 = torch.randint(0, N, (B,), generator=g); S = torch.randint(0, 10, (B, k), generator=g); return p0, S, follow(p0, S, eps0, g)
    train(f, loss_steps, careless, first, 2e-3); R = []
    def look():
        p0, S, P = questions(20000, k, g); A = write(f, p0, S, g=g); w = wrong_steps(p0, S, A); ok = A[:, -1] == P[:, -1]
        return dict(eps=float(w.float().mean()), final=float(ok.float().mean()), clean=float((~w.any(1)).float().mean()), clean_kept=float((~w.any(1))[ok].float().mean()), eps_kept=float(w[ok].float().mean()))
    R.append(look())
    for r in range(rounds):
        p0, S, P = questions(M, k, g); A = write(f, p0, S, g=g); ok = A[:, -1] == P[:, -1]; p0, S, A = p0[ok], S[ok], A[ok]
        def kept(i): j = torch.randint(0, len(p0), (B,), generator=g); return p0[j], S[j], A[j]
        train(f, loss_steps, kept, again, 1e-3, 20); R.append(look()); R[-1]['kept'] = int(ok.sum())
    return dict(k=k, seed=seed, rounds=R, seconds=time.time() - t0)


if __name__ == '__main__':
    torch.set_num_threads(int(__import__('os').environ.get('TH', 1))); out = []
    for a in sys.argv[2:]:
        k, s = map(int, a.split(':')); q = run(k, s); out.append(q); e = q['rounds'][0]['eps']; print(k, s, round(q['seconds']), 's')
        for r in q['rounds']: print('   eps %.4f  final %.3f  clean %.3f  clean among kept %.3f  eps in the kept %.4f (rule %.4f)' % (r['eps'], r['final'], r['clean'], r['clean_kept'], r['eps_kept'], rule(r['eps'], k)), flush=True)
    json.dump(out, open(sys.argv[1], 'w'))
