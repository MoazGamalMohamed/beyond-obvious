"""run_all.py: the whole computer part of Lecture 10 in one run: simulations, figures, written notes.
   python run_all.py [OUT]     everything from the start, about three minutes
Everything lands in OUT (default: out): pump, drive, ends, repel6, repel8 (.json), the figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in CODE_README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, scipy, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


STEPS = (('pump', 'packets of a full band, their place, the walk round the well, dice on every bridge and atom', ()),
         ('drive', "Schroedinger's equation in time: the current, the electrons that have crossed, haste, the experiment", ()), ('ends', 'the chain with two ends; light that slides one way and electrons that go the other', ()),
         ('repel6', 'repulsion: exact states of all electrons together, ring of 6 atoms', ('6',)), ('repel8', 'the same, ring of 8 atoms', ('8',)))
for name, title, more in STEPS: run(title, sys.executable, os.path.join(HERE, 'sim', name.rstrip('68') + '.py'), os.path.join(OUT, name + '.json'), *more)
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
