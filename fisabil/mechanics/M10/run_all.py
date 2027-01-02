"""run_all.py: the whole computer part of Lecture 10 in one run: simulations, figures, written notes.
   python run_all.py [OUT]            everything from the beginning, less than a minute
   python run_all.py [OUT] stored     no simulation: figures and notes from the results kept in the folder results
Everything lands in OUT (default: out): turning.json, the figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers in sim/turning.py (the first speeds, the power of the law of the force, the bodies and their first places in sim/data, the numbers of the star S2) and run this again.
Needs Python 3 with numpy (2.0 or newer), scipy, matplotlib. The PDF also needs XeLaTeX and pdfseparate; without them this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a != 'stored']; stored = 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
SIMS = (('turning', 'circle of the velocity, hidden sphere, powers of the force, Sun and planets for 200 years, free fall near a mass, the star S2'),)


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


for name, title in SIMS:
    if stored: shutil.copy(os.path.join(HERE, 'results', name + '.json'), OUT)
    else: run(title, sys.executable, os.path.join(HERE, 'sim', name + '.py'), f'{OUT}/{name}.json')
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT)
if shutil.which('xelatex') and shutil.which('pdfseparate'):
    for f in ('notes.tex', 'sketch.tex'): shutil.copy(os.path.join(HERE, 'notes', f), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    tex = ('xelatex', '-interaction=batchmode', '-halt-on-error')
    run('sketches', *tex, 'sketch.tex', cwd=OUT); run('one file for every sketch', 'pdfseparate', 'sketch.pdf', 'sketch%d.pdf', cwd=OUT)
    for k in (1, 2, 3): run('written notes, pass %d' % k, *tex, 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
