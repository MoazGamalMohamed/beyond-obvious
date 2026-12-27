"""run_all.py: the whole computer part of Lecture 23 in one run: simulations, figures, written notes.
   python run_all.py [OUT]     everything from the start
Everything lands in OUT (default: out): corner, taps, arc, trip, knob, problems (.json), the ten figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, scipy, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


J = lambda n: os.path.join(OUT, n + '.json')
STEPS = (('corner', 'a hundred sheets and a hundred crystals get a perturbation drawn by lot: does the touching point survive, and where does it go?', [J('corner')]),
         ('taps', 'all touching points of 240 crystals drawn by lot, found in two ways; the flux out of a cube that grows; the lines of the curvature', [J('taps')]),
         ('arc', 'the number of every slice, the line on the wall from shadow to shadow, paths round the shadows, the fence that breaks', [J('arc')]),
         ('trip', 'an electron in a magnetic field goes through the crystal and comes back; the levels of plates of different thickness', [J('trip')]),
         ('knob', 'the arrow of the magnet is turned up: the places of the points and the Hall conductivity of one floor', [J('knob')]),
         ('problems', 'the theorems and the problems of the notes, checked by programs that do not use them', [J('problems')]))
for name, title, args in STEPS: run(title, sys.executable, os.path.join(HERE, 'sim', name + '.py'), *args)
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
