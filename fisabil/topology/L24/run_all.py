"""run_all.py: the whole computer part of Lecture 24 in one run: simulations, figures, written notes.
   python run_all.py [OUT]     everything from the start
Everything lands in OUT (default: out): ladder, pump, sphere, balance, glass, wire, jet, problems (.json), the ten figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, scipy, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


J = lambda n: os.path.join(OUT, n + '.json')
STEPS = (('ladder', 'the levels of a crystal with two Weyl points in a magnetic field: which of them runs in one direction only, and how many places has it?'),
         ('pump', 'an electric field pushes every filled state of the crystal by the equation of Schroedinger: how many come out above the sea at each point?'),
         ('sphere', 'a ball of electrons round a point in weak fields, every electron moved by the two laws of the packet: how fast does their number grow?'),
         ('balance', 'pump against leak: the equation of Boltzmann on the two surfaces, solved as linear equations'),
         ('glass', 'the width of the glass in every field, with a fixed number of electrons'),
         ('wire', 'the conductance of a piece of the crystal with impurities, floor by floor'),
         ('jet', 'the jet of current in an ordinary metal, two pairs of contacts, and three measured crystals in front of them'),
         ('problems', 'the theorems and the problems of the notes, checked by programs that do not use them'))
for name, title in STEPS: run(title, sys.executable, os.path.join(HERE, 'sim', name + '.py'), J(name))
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
