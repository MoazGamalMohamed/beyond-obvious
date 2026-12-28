"""run_all.py: the computer part of the fourth problem session in one run: ten tests, one table, one figure.
   python run_all.py [OUT]     under one minute; everything lands in OUT (default: out): check.json, answers.pdf, answers.png
To change the physics, change the numbers in the functions of sim/check.py (README.md says which) and run this again.
Needs Python 3 with numpy, matplotlib, mpmath."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
subprocess.run([sys.executable, os.path.join(HERE, 'sim', 'check.py'), OUT + '/check.json'], check=True); subprocess.run([sys.executable, os.path.join(HERE, 'figs.py'), OUT + '/check.json', OUT], check=True)
WHAT = ['T gates for a rotation, error 1e-7', 'controlled S: phase of 11 (degrees)', 'eighty magic states: attempts', 'mixture, best direction: probability', 'which of the four matrices are states', 'third qubit lost: average of x times x', 'coherence after 100 particles', 'imprecise minus: errors in 1000 runs', 'P(11) for the two functions of two bits', '21 looks: probability of an error']
f = lambda v: ', '.join(f(x) for x in v) if isinstance(v, list) else '%.4g' % (0 if abs(v) < 1e-12 else v)
print('\n%-46s %-24s %s' % ('problem', 'our solution', 'computer')); [print('%2d  %-42s %-24s %s' % (i + 1, w, f(a), f(b))) for i, (w, (a, b)) in enumerate(zip(WHAT, json.load(open(OUT + '/check.json'))['table'].values()))]; print('\nfigure:', OUT + '/answers.pdf')
