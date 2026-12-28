"""rain.py OUT.json : charges q that cross a narrow place at random moments, to the right with the rate a, to the left with the rate a exp(-q V / kT) (detailed balance). The program counts the charge that arrives in many equal time windows.
Current I = mean charge / time, noise S = 2 variance / time. Two charges: q = 1 and q = 1/3 (in units of e). Nothing else is known to the program: the slope of S against I is what weighs the drop."""
import json
import sys
import numpy as np

if __name__ == '__main__':
    rng = np.random.default_rng(29); R = {'runs': [], 'trace': {}}; T, windows = 200., 40000
    for name, q in (('one', 1.), ('third', 1 / 3)):
        for u in (.5, 1, 2, 4, 6, 9, 12, 16, 20, 25, 30):                        # u = V in units of kT / e; conductance G = I / V kept at 1 for every charge and voltage
            a = u / q / (1 - np.exp(-q * u)); b = a * np.exp(-q * u); n = q * (rng.poisson(a * T, windows) - rng.poisson(b * T, windows)); R['runs'].append(dict(name=name, q=q, V=u, I=float(n.mean() / T), S=float(2 * n.var() / T), theory=float(2 * q * u / np.tanh(q * u / 2))))
        hot = [x for x in R['runs'] if x['name'] == name and x['V'] * q > 5]; I, S = (np.array([x[k] for x in hot]) for k in 'IS'); R[name + '_slope'] = float(np.polyfit(I, S, 1)[0] / 2) if len(hot) > 1 else None
        t = np.sort(rng.random(rng.poisson(6 / q)) * 6); R['trace'][name] = t.round(4).tolist()
    print({k: v for k, v in R.items() if 'slope' in k}, 'largest difference to 2 q I coth(q V / 2 k T):', max(abs(x['S'] / x['theory'] - 1) for x in R['runs'])); json.dump(R, open(sys.argv[1], 'w'))
