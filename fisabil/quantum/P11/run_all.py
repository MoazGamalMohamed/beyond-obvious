"""run_all.py: the computer part of the eleventh problem session in one run: ten tests, one table, one figure.
   python run_all.py [OUT]     about twenty seconds on four cores; everything lands in OUT (default: out): check.json, answers.pdf, answers.png
To change the physics, change the numbers in the functions of sim/check.py (README.md says which) and run this again.
Needs Python 3 with numpy, matplotlib."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
subprocess.run([sys.executable, os.path.join(HERE, 'sim', 'check.py'), OUT + '/check.json'], check=True); subprocess.run([sys.executable, os.path.join(HERE, 'figs.py'), OUT + '/check.json', OUT], check=True)
WHAT = ['phase of 11 and of 01, divided by Jt', 'steps: simple, symmetric', 'sign of the hop: two, three passed', 'layers: 100 qubits, 200 qubits', 'lowest energy; wrong part at 90 degrees', 'error of the energy: 1.5 days, 150 days', 'value at zero noise; its error', 'score; score divided by its spread', 'years, hours, minutes', 'score of the best of four; weak strings']
f = lambda v: ', '.join(f(x) for x in v) if isinstance(v, list) else v if isinstance(v, str) else '%.5g' % v if v > 999 else '%.3g' % v
print('\n%-46s %-24s %s' % ('problem', 'our solution', 'computer')); [print('%2d  %-42s %-24s %s' % (i + 1, w, f(a), f(b))) for i, (w, (a, b)) in enumerate(zip(WHAT, json.load(open(OUT + '/check.json'))['table'].values()))]; print('\nfigure:', OUT + '/answers.pdf')
