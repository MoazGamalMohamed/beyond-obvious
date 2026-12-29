"""run_all.py: the computer part of the twelfth problem session in one run: ten tests, one table, one figure.
   python run_all.py [OUT]     about ten seconds on four cores; everything lands in OUT (default: out): check.json, answers.pdf, answers.png
To change the physics, change the numbers in the functions of sim/check.py (README.md says which) and run this again.
Needs Python 3 with numpy, matplotlib."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
subprocess.run([sys.executable, os.path.join(HERE, 'sim', 'check.py'), OUT + '/check.json'], check=True); subprocess.run([sys.executable, os.path.join(HERE, 'figs.py'), OUT + '/check.json', OUT], check=True)
WHAT = ['state turned by (degrees): 3, 6 degrees', 'joint result wrong: 1, 3 readouts; q = 0.03', 'fidelity with X and Z, without', 'error once, twice; number of states', 'ratio: qubit-days, qubit-rounds', 'number of copies', 'qubits: twelve boards, one code', 'hours, years; seconds, seconds', 'mean score', 'product of X: two boxes; fidelity of mixture']
f = lambda v: ', '.join(f(x) for x in v) if isinstance(v, list) else v if isinstance(v, str) else '%.5g' % v if v > 999 else '%.3g' % v
print('\n%-46s %-24s %s' % ('problem', 'our solution', 'computer')); [print('%2d  %-42s %-24s %s' % (i + 1, w, f(a), f(b))) for i, (w, (a, b)) in enumerate(zip(WHAT, json.load(open(OUT + '/check.json'))['table'].values()))]; print('\nfigure:', OUT + '/answers.pdf')
