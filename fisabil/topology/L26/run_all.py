"""run_all.py: the whole computer part of Lecture 26 in one run: simulations, figures, written notes.
   python run_all.py [OUT]     everything from the start
Everything lands in OUT (default: out): dance, count, vortex, ladder, gates, group, readings, judge, problems (.json), the seven figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, scipy, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


J = lambda n: os.path.join(OUT, n + '.json')
STEPS = (('dance', 'two thousand random dances of two equal particles: by how many half turns has the arrow between them turned?'),
         ('count', 'a flat superconductor whose pairs turn with the direction: how often does its arrow cover the ball, for every height of the sea?'),
         ('ladder', 'the levels in the core of a vortex, when the phase of the pairs turns 0, 1 or 2 times round it'),
         ('vortex', 'two vortices in a sheet of rooms: where are the levels, and what becomes of the two halves when one vortex is carried round the other?'),
         ('gates', 'four halves in thirty-six rooms that open and close one after the other, first with a steady hand, then with a trembling one'),
         ('group', 'all maps that exchanges can make, all positions of the arrow, and what an eighth of a turn adds'),
         ('readings', 'an exchange without any motion: four thousand random states and random readings'),
         ('judge', 'the statements about interferometers, magic states and repeated readings, tested with plain matrices'),
         ('problems', 'the answers of the eleven problems, each found a second time without its formula'))
for name, title in STEPS: run(title, sys.executable, os.path.join(HERE, 'sim', name + '.py'), J(name))
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
