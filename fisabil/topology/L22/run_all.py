"""run_all.py: the whole computer part of Lecture 22 in one run: simulations, figures, written notes.
   python run_all.py [OUT]     everything from the start
Everything lands in OUT (default: out): cube, wrap, face, splash, half, problems (.json), the ten figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


J = lambda n: os.path.join(OUT, n + '.json')
STEPS = (('cube', 'six slices of the cube: the way from the lower to the upper one, and crystals drawn by lot', [J('cube'), 100]),
         ('wrap', 'a block with six faces, the same block broken in two, and a pile of sheets: where the states of the gap live', [J('wrap')]),
         ('face', 'the fence on three faces of thirty crystals, and the resident of the top face: energy and arrow', [J('face'), 30]),
         ('splash', 'a wave of the face and an ordinary wave run into the same rock', [J('splash')]),
         ('half', 'a slab with a magnet on each face in a magnetic field: the electrons of every layer are counted', [J('half')]),
         ('problems', 'the theorems and the problems of the notes, checked by programs that do not use them', [J('problems'), 24]))
for name, title, args in STEPS: run(title, sys.executable, os.path.join(HERE, 'sim', name + '.py'), *args)
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
