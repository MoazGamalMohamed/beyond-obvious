"""run_all.py: the computer part of the eighth problem session in one run: ten tests, one table, one figure.
   python run_all.py [OUT]     about half a minute; everything lands in OUT (default: out): check.json, answers.pdf, answers.png
To change the physics, change the numbers in the functions of sim/check.py (README.md says which) and run this again.
Needs Python 3 with numpy, matplotlib."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
subprocess.run([sys.executable, os.path.join(HERE, 'sim', 'check.py'), OUT + '/check.json'], check=True); subprocess.run([sys.executable, os.path.join(HERE, 'figs.py'), OUT + '/check.json', OUT], check=True)
WHAT = ['f01 and anharmonicity (GHz)', 'P1/P0 at 4 K and 20 mK; P1 at 63 mK', 'frequency (GHz), time (ns), leakage', 'T1 (us), spread, ones after 40 us', 'fringes from above and below (MHz)', 'T2 (us): now, T1 doubled, no noise', 'gate error caused by time', 'gate error; worse detector after 300', 'extra angle (deg), error, ones after 450', 'errors in 10 000 after repairs; lifetimes']
f = lambda v: ', '.join(f(x) for x in v) if isinstance(v, list) else '%.4g' % (0 if abs(v) < 1e-12 else v)
print('\n%-46s %-24s %s' % ('problem', 'our solution', 'computer')); [print('%2d  %-42s %-24s %s' % (i + 1, w, f(a), f(b))) for i, (w, (a, b)) in enumerate(zip(WHAT, json.load(open(OUT + '/check.json'))['table'].values()))]; print('\nfigure:', OUT + '/answers.pdf')
