"""ground.py OUT.json : N electrons that repel each other by 1/r, on a sphere with 2Q = 3 (N - 1) flux quanta. The program knows only the repulsion.
Question 1: is there one lowest state with L = 0 and a gap above it?   Question 2: how near is it to Laughlin's state (the state in which no pair has relative angular momentum one)?
Question 3: is there a gap at other numbers of flux quanta?   Question 4: the levels above it, for every L (the magnetoroton)."""
import json
import sys
from sphere import coulomb, contact, levels

if __name__ == '__main__':
    R = {'size': [], 'scan': []}
    for N in (3, 4, 5, 6, 7, 8, 9):
        Q2 = 3 * (N - 1); e, L, u, B = levels(N, Q2, coulomb(Q2), 5); e1, L1, u1, _ = levels(N, Q2, contact(Q2), 3); R['size'].append(dict(N=N, Q2=Q2, states=len(B), L=L[0], gap=float(e[1] - e[0]), overlap=float(abs(u[:, 0] @ u1[:, 0])), contact=[float(e1[0]), float(e1[1])])); print({k: (round(v, 5) if isinstance(v, float) else v) for k, v in R['size'][-1].items()})
    N, Q2 = 8, 21; e, L, _, _ = levels(N, Q2, coulomb(Q2), 60); R['levels'] = [[round(float(b), 3), float(a - e[0])] for a, b in zip(e, L)]
    print('lowest level above the ground state for every L:', {l: round(min(a for b, a in R['levels'][1:] if round(b) == l), 4) for l in range(2, 10) if any(round(b) == l for b, _ in R['levels'][1:])})
    json.dump(R, open(sys.argv[1], 'w'))
