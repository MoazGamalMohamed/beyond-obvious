"""run_all.py: the computer part of the tenth problem session in one run: ten tests, one table, one figure.
   python run_all.py [OUT]     about ten seconds on four cores; everything lands in OUT (default: out): check.json, answers.pdf, answers.png
To change the physics, change the numbers in the functions of sim/check.py (README.md says which) and run this again.
Needs Python 3 with numpy, matplotlib, pymatching."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
subprocess.run([sys.executable, os.path.join(HERE, 'sim', 'check.py'), OUT + '/check.json'], check=True); subprocess.run([sys.executable, os.path.join(HERE, 'figs.py'), OUT + '/check.json', OUT], check=True)
WHAT = ['repaired: X5X6, X5X8', 'same change; chains of three qubits', 'state lost at p=0.01; break-even p', 'repaired: order 4 5 7 8, order 4 7 5 8', 'first explanation right: q=p, q=4p', 'state lost: d=11, p=0.1; d=51, p=0.5', 'Lambda at p=0.00625, 0.0025', 'delay after 1 s: one, two programs (s)', 'smallest error of a round; side', 'transmons: today, half the error']
f = lambda v: ', '.join(f(x) for x in v) if isinstance(v, list) else v if isinstance(v, str) else '%.4g' % v
print('\n%-46s %-24s %s' % ('problem', 'our solution', 'computer')); [print('%2d  %-42s %-24s %s' % (i + 1, w, f(a), f(b))) for i, (w, (a, b)) in enumerate(zip(WHAT, json.load(open(OUT + '/check.json'))['table'].values()))]; print('\nfigure:', OUT + '/answers.pdf')
