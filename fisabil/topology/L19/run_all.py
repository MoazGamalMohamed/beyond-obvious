"""run_all.py: the whole computer part of Lecture 19 in one run: simulations, figures, written notes.
   python run_all.py [OUT]     everything from the start
Everything lands in OUT (default: out): pairs, copies, strip, walk, road, problems (.json), the eight figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, scipy, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '2')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


J = lambda n: os.path.join(OUT, n + '.json')
STEPS = (('pairs', 'islands made by dice: all their levels, with and without the arrow of the electron, with a magnet, and with many electrons that repel one another', [J('pairs')]),
         ('copies', 'the two copies of the sheet: their Chern numbers, and the tube through which one flux quantum passes', [J('copies')]),
         ('strip', 'the levels of a strip: the two lines of the border, turning bridges, a magnet across and along the axis of the arrows', [J('strip')]),
         ('walk', 'packets that walk along the border: round an island, past a bite with hills, into a magnet', [J('walk')]),
         ('road', "Schroedinger's equation on an endless strip with a rough piece: hills, magnets, one to four sheets", [J('road')]),
         ('problems', 'the theorems and the problems of the notes, checked with random numbers', [J('problems')]))
for name, title, files in STEPS: run(title, sys.executable, os.path.join(HERE, 'sim', name + '.py'), *files)
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
