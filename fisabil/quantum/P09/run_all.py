"""run_all.py: the computer part of the ninth problem session in one run: ten tests, one table, one figure.
   python run_all.py [OUT]     a few seconds; everything lands in OUT (default: out): check.json, answers.pdf, answers.png
To change the physics, change the numbers in the functions of sim/check.py (README.md says which) and run this again.
Needs Python 3 with numpy, matplotlib."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
subprocess.run([sys.executable, os.path.join(HERE, 'sim', 'check.py'), OUT + '/check.json'], check=True); subprocess.run([sys.executable, os.path.join(HERE, 'figs.py'), OUT + '/check.json', OUT], check=True)
WHAT = ['state lost, five qubits, p=0.1, 0.01', 'outcomes differ: code, copies', 'ratio of the two explanations; wrong', 'outcomes 00, 11; state lost', 'lost in 6 us: T=1, T=3, no code', 'syndrome of Y on qubit 8', 'pairs repaired: X1X4, X1X2, Z1X9, Z1Z4', 'single error that gives 1110', 'recovered: 12, 123, 124; of 84 triples', 'lost in a million: nine, seven, five']
f = lambda v: ', '.join(f(x) for x in v) if isinstance(v, list) else v if isinstance(v, str) else '%.4g' % (0 if abs(v) < 1e-12 else v)
print('\n%-46s %-24s %s' % ('problem', 'our solution', 'computer')); [print('%2d  %-42s %-24s %s' % (i + 1, w, f(a), f(b))) for i, (w, (a, b)) in enumerate(zip(WHAT, json.load(open(OUT + '/check.json'))['table'].values()))]; print('\nfigure:', OUT + '/answers.pdf')
