"""distill.py OUT.json : from equal lists to a secret key, and the light pulses of a real source.
   mix      the listener guesses every bit with a certain probability; k bits are added (exclusive or) into one; how often does she guess the result? Counted.
   repair   two lists with a share of errors are made equal: the lists are cut in blocks, the parity of a block is compared, a block that differs is halved until the wrong bit is found (Brassard and Salvail 1994). Counted: parities said aloud for every bit.
   pulses   weak laser pulses have 0, 1, 2 ... photons, drawn by lot; the loss of the way acts on every photon. Once nobody listens; once the listener stops all pulses with one photon and keeps one photon of every pulse with two or more, over a way without loss. Counted: clicks for bright and for weak pulses.
Change GUESS, ERRORS, MU (0.8 and 0.1 as in Liao et al., Nature 549, 43), LOSS."""
import json, sys, time
import numpy as np
GUESS, ERRORS, MU, LOSS = (.6, .75, .9), (.005, .011, .02, .03, .05, .08, .11), (.8, .1), .02
R, t0, rng = {}, time.time(), np.random.default_rng(12)
R['mix'] = {str(p): [[k, float(((rng.random((400000, k)) > p).sum(1) % 2 == 0).mean())] for k in (1, 2, 3, 4, 5, 6, 8, 10)] for p in GUESS}


def repair(a, b, e, rng, rounds=6):
    """Cascade: returns the repaired list and the number of parities said aloud"""
    n = len(a); b = b.copy(); said = 0; size = max(4, int(.73 / e)); blocks = []
    def par(v, i): return int(v[i].sum() & 1)
    def halve(i):
        nonlocal said
        while len(i) > 1:
            m = i[:len(i) // 2]; said += 1; i = m if par(a, m) != par(b, m) else i[len(i) // 2:]
        b[i[0]] ^= 1; return int(i[0])
    for r in range(rounds):
        o = rng.permutation(n) if r else np.arange(n); cut = [o[j:j + size] for j in range(0, n, size)]; where = np.empty(n, int)
        for j, c in enumerate(cut): where[c] = j
        said += len(cut); blocks.append((cut, where)); todo = [(r, j) for j, c in enumerate(cut) if par(a, c) != par(b, c)]
        while todo:
            q, j = min(todo, key=lambda z: len(blocks[z[0]][0][z[1]])); todo.remove((q, j)); c = blocks[q][0][j]
            if par(a, c) == par(b, c): continue
            w = halve(c)
            for q2, (cut2, wh2) in enumerate(blocks):
                j2 = int(wh2[w])
                if par(a, cut2[j2]) != par(b, cut2[j2]) and (q2, j2) not in todo: todo.append((q2, j2))
        size = min(2 * size, n // 2)
    return b, said


R['repair'] = []
for e in ERRORS:
    n = 20000; a = rng.integers(0, 2, n); b = a ^ (rng.random(n) < e); c, said = repair(a, b, e, rng); R['repair'].append([e, said / n, int((a != c).sum())])
n = 20000000; P = {}
for m in MU:
    k = rng.poisson(m, n); clean = float((rng.random(n) < 1 - (1 - LOSS) ** k).mean()); P[str(m)] = {'shares': [float((k == 0).mean()), float((k == 1).mean()), float((k > 1).mean())], 'clean': clean, 'one': float(((k == 1) & (rng.random(n) < LOSS)).mean() / clean), 'attack': float((k > 1).mean())}
q = P['0.8']['clean'] / P['0.8']['attack']; R['pulses'] = P; R['ratio'] = {'clean': P['0.8']['clean'] / P['0.1']['clean'], 'attack': P['0.8']['attack'] / P['0.1']['attack'], 'let_through': q}
json.dump(R, open(sys.argv[1], 'w')); print(json.dumps(R)); print('%.1f s' % (time.time() - t0))
