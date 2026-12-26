"""hand.py OUT.json : the small examples of the lecture, whole numbers only: (1) the football friends, three evenings solved by hand on the board, (2) the lamp on the stairs (exclusive or), where the rule goes
round for ever, (3) three neurons that solve the lamp.   x = (x1, x2, 1); answer +1 if w.x > 0, else -1; after a wrong answer w <- w + y x."""
import json, sys, numpy as np

sign = lambda s: 1 if s > 0 else -1


def run(P, y, n):
    """rows: example, s, answer, wrong?, w1, w2, b after the look, number of examples that are now wrong; stops after one clean round"""
    w = np.zeros(3, int); H = []; still = 0
    for t in range(n):
        i = t % len(y); x = np.array([*P[i], 1]); s = int(w @ x); a = sign(s); still = still + 1 if a == y[i] else 0
        if a != y[i]: w = w + y[i] * x
        H.append((i, s, a, int(a != y[i]), *w.tolist(), sum(sign(w @ [*q, 1]) != v for q, v in zip(P, y))))
        if still >= len(y): break
    return H


if __name__ == '__main__':
    P, y = [(0, 0), (1, 1), (1, 0)], [1, -1, 1]; H = run(P, y, 60)                                  # x1 = rain, x2 = exam tomorrow; y = +1 they played
    for h in H: print('football: evening', h[0] + 1, 'x', P[h[0]], 's', h[1], 'answer', h[2], 'WRONG' if h[3] else 'right', '-> rain', h[4], 'exam', h[5], 'b', h[6], '| wrong of three now', h[7])
    w = H[-1][4:7]; print('never seen, exam without rain: s =', w[1] + w[2], '-> answer', sign(w[1] + w[2]))
    X, yx = [(0, 0), (1, 0), (0, 1), (1, 1)], [-1, 1, 1, -1]; L = run(X, yx, 60); ends = [h[4:7] for h in L][3::4]
    k = next((i, j) for j in range(len(ends)) for i in range(j) if ends[i] == ends[j]); print('lamp: weights after each round', ends[:k[1] + 1], '-> the same weights at the same place of the round: periodic for ever; corrections in 60 looks', sum(h[3] for h in L), 'fewest wrong', min(h[7] for h in L))
    for (a, b), v in zip(X, yx): h1, h2 = sign(2 * a + 2 * b - 1), sign(2 * a + 2 * b - 3); o = sign(h1 - h2 - 1); print('three neurons', (a, b), 'h1', h1, 'h2', h2, 'out', o, 'right' if o == v else 'WRONG')
    json.dump(dict(P=P, y=y, H=H, lamp=L), open(sys.argv[1], 'w'), default=int)
