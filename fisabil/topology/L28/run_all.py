"""run_all.py: the whole computer part of Lecture 28 in one run: simulations, figures, written notes.
   python run_all.py [OUT]     everything from the start
Everything lands in OUT (default: out): mirror, axis, hour, corner, cat, problems (.json), the five figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, scipy, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


J = lambda n: os.path.join(OUT, n + '.json'); S = lambda n: os.path.join(HERE, 'sim', n + '.py'); py = sys.executable
run('the face of a crystal: eight random crystals with a mirror, eight without', py, S('mirror'), J('mirror'))
run('sodium bismuth: the crossing on the axis, the flux around it, twenty random terms', py, S('axis'), J('axis'))
run('hourglass: twelve random chains with a glide, twelve without', py, S('hourglass'), J('hour'))
run('a sheet with corners: missing states, charge of the quarters, nested loop', py, S('corner'), J('corner'))
run('four hundred random crystals, each judged twice', py, S('catalogue'), J('cat'), '400')
run('the answers of the problems, each found a second time without its formula', py, S('problems'), J('problems'))
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
