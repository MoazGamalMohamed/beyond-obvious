"""run_all.py: the computer part of the seventh problem session in one run: ten tests, one table, one figure.
   python run_all.py [OUT]     a few seconds; everything lands in OUT (default: out): check.json, answers.pdf, answers.png
To change the physics, change the numbers in the functions of sim/check.py (README.md says which) and run this again.
Needs Python 3 with numpy, matplotlib."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
subprocess.run([sys.executable, os.path.join(HERE, 'sim', 'check.py'), OUT + '/check.json'], check=True); subprocess.run([sys.executable, os.path.join(HERE, 'figs.py'), OUT + '/check.json', OUT], check=True)
WHAT = ['3, 5, 6 drawers opened, then a guess', '16 drawers: amplitude, success, best steps', 'keys in 1/4, 1/2, 3/4; 3/4 with empty ones', 'unknown number: success, mean steps', 'the company: success, uses for certainty', 'counting: two nearest (T=16), nearest (128)', 'error of polls with 1000 and 250 000', 'the walk after four steps', 'from the middle to the exit, n = 3 and 30', 'the new qubit, success after two steps']
f = lambda v: ', '.join(f(x) for x in v) if isinstance(v, list) else '%.4g' % (0 if abs(v) < 1e-12 else v)
print('\n%-46s %-24s %s' % ('problem', 'our solution', 'computer')); [print('%2d  %-42s %-24s %s' % (i + 1, w, f(a), f(b))) for i, (w, (a, b)) in enumerate(zip(WHAT, json.load(open(OUT + '/check.json'))['table'].values()))]; print('\nfigure:', OUT + '/answers.pdf')
