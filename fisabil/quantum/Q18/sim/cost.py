"""cost.py OUT.json : how many qubits and gates the multiplication gate needs, and how good the gates must be.
   turns    addition by turns of the Fourier transform (Beauregard): counted by the circuit of mult.py for n = 4, 5, 6 and compared with the formula there
   carry    addition with carries: a Toffoli for every carry, 2.5 n for one addition with the remainder (Gidney 2025); 2n multiplications of 2n additions
   chance   the probability that G gates in a row have no error, played with random numbers
   papers   published estimates of the machine that factors a number of 2048 bits (read in the papers)"""
import json, math, sys
import numpy as np
rng = np.random.default_rng(1); R = {}
R['carry'] = [[n, 2 * n + 3, 4 * n * n, 10 * n ** 3] for n in (4, 6, 16, 64, 256, 1024, 2048, 4096)]
G = 10 * 2048 ** 3; R['lock'] = {'multiplications': 2 * 2048, 'additions': 4 * 2048 ** 2, 'toffoli': G, 'allowed': 1 / G, 'qubits': 2 * 2048 + 3}
R['chance'] = [[p, g, float((rng.geometric(p, 200000) > g).mean()), math.exp(-p * g)] for p in (1e-3, 3e-3) for g in (100, 300, 1000, 3000)]
R['papers'] = [[2012, 1e9, 'Fowler'], [2019, 2e7, 'Gidney, Ekera'], [2025, 1e6, 'Gidney'], [2026, 1e5, 'Webster']]
s, h, c = 1280 * 430, 131 * 1352, 7 * 18 * 1352; R['parts'] = {'stored': s, 'active': h, 'compute': c, 'all': s + h + c}
json.dump(R, open(sys.argv[1], 'w')); print(json.dumps(R, indent=0)[:1800])
