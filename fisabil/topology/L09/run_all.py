"""run_all.py: the whole computer part of Lecture 9 in one run: simulations, figures, written notes.
   python run_all.py [OUT]     everything from the start, about one minute
Everything lands in OUT (default: out): edge, plastic, charge (.json), the figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in CODE_README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, scipy, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


STEPS = (('edge', 'chains with two ends: the resident, the dice, the count from the ring and from the end, the wall between two patterns'),
         ('plastic', 'a ring of atoms on springs gets two electrons too many: does it make solitons?'), ('charge', 'the charge around a soliton in a window, its spread, two kinds of atoms, the numbers of the experiment'))
for name, title in STEPS: run(title, sys.executable, os.path.join(HERE, 'sim', name + '.py'), os.path.join(OUT, name + '.json'))
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
