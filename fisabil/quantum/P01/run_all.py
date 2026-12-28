"""run_all.py: the computer part of the first problem session in one run: ten tests, one table, one figure.
   python run_all.py [OUT]     about twenty seconds; everything lands in OUT (default: out): check.json, answers.pdf, answers.png
To change the physics, change the numbers in the functions of sim/check.py (README.md says which) and run this again.
Needs Python 3 with numpy, scipy, matplotlib."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
subprocess.run([sys.executable, os.path.join(HERE, 'sim', 'check.py'), OUT + '/check.json'], check=True); subprocess.run([sys.executable, os.path.join(HERE, 'figs.py'), OUT + '/check.json', OUT], check=True)
WHAT = ['cooling: P(1) at 0.015 K', 'pulse 1 % too long: P(0)', 'state after the pulse: Bloch vector', '900 measurements: standard deviation', 'fault: length of the Bloch vector', 'readout of 81 ns: probability of an error', 'splitter 90 : 10: visibility V', 'S, then H: angle in degrees', 'electron: P(E=1), P(E=3)', 'N = 2, 10, 100 measurements: success']
f = lambda v: ', '.join(f(x) for x in v) if isinstance(v, list) else '%.4g' % (0 if abs(v) < 1e-12 else v)
print('\n%-46s %-24s %s' % ('problem', 'our solution', 'computer')); [print('%2d  %-42s %-24s %s' % (i + 1, w, f(a), f(b))) for i, (w, (a, b)) in enumerate(zip(WHAT, json.load(open(OUT + '/check.json'))['table'].values()))]; print('\nfigure:', OUT + '/answers.pdf')
