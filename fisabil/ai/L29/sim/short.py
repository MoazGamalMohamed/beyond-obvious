"""short.py OUT.json [seed] : Lecture 29, part 5. Start with the short questions (curriculum learning).
The same model, the same careless teacher and the same questions of K = 32 swaps with which learn.py learns nothing, because the last place has forgotten the steps (lam^32 = 1e-4).
One thing changes: the verifier looks early. The model writes all its 32 places, but at first the verifier lifts the cup after the 4th swap. When 4 of 5 attempts are right there, it looks after the 8th, then the 16th, and at last the 32nd.
An attempt is kept, whole, if the place written for that moment is right. The places after it are not judged: there the model only copies itself (entropy rule of Lecture 28).
After every round: the error of every one of the 32 steps (e[t]), and the share of right places after 4, 8, 16, 32 steps."""
import json, sys, time
from cups import *
from learn import wrong_steps


def run(seed=0, K=32, ladder=(4, 8, 16, 32), goal=.8, most=12, M=16000, eps0=.2, L=1, d=64, B=256, first=1500, again=300):
    g = torch.Generator().manual_seed(100 + seed); f = model(K, L, seed, True, d, 4); t0 = time.time(); R = []
    def careless(i): p0 = torch.randint(0, N, (B,), generator=g); S = torch.randint(0, 10, (B, K), generator=g); return p0, S, follow(p0, S, eps0, g)
    def look(k):
        p0, S, P = questions(20000, K, g); A = write(f, p0, S, g=g); e = wrong_steps(p0, S, A).float().mean(0).tolist(); right = [float((A[:, j - 1] == P[:, j - 1]).float().mean()) for j in ladder]
        R.append(dict(k=k, e=e, eps=sum(e) / K, right=right)); print(f'{time.time() - t0:5.0f} s  k {k:2d}  eps {R[-1]["eps"]:.4f}  right after {ladder}:', *('%.3f' % a for a in right), flush=True)
    train(f, loss_steps, careless, first, 2e-3); look(0)
    for k in ladder:
        for r in range(most):
            p0, S, P = questions(M, K, g); A = write(f, p0, S, g=g); ok = A[:, k - 1] == P[:, k - 1]; p0, S, A = p0[ok], S[ok], A[ok]
            def kept(i): j = torch.randint(0, len(p0), (B,), generator=g); return p0[j], S[j], A[j]
            train(f, loss_steps, kept, again, 1e-3, 20); look(k); R[-1]['kept'] = int(ok.sum())
            if R[-1]['right'][ladder.index(k)] >= goal and k < K or R[-1]['right'][-1] >= .99: break                        # high enough here: one rung up
    return dict(K=K, seed=seed, ladder=list(ladder), goal=goal, rounds=R, seconds=time.time() - t0)


if __name__ == '__main__': torch.set_num_threads(1); json.dump(run(int(sys.argv[2]) if len(sys.argv) > 2 else 0), open(sys.argv[1], 'w'))
