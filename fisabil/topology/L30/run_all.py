"""run_all.py: the whole computer part of Lecture 30 in one run: simulations, figures, written notes.
   python run_all.py [OUT]     everything from the start
Everything lands in OUT (default: out): a_alone to a_cluster, telegraph, torus, toric, decoder, haldane, fibonacci, problems (.json), the seven figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, scipy, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


J = lambda n: os.path.join(OUT, n + '.json'); S = lambda n: os.path.join(HERE, 'sim', n + '.py'); py = sys.executable
for c in ('alone', 'around', 'outside', 'cluster', 'half', 'exchange'): run('a quasihole that goes round among forty electrons: ' + c, py, S('angle'), J('a_' + c), c)
run('quasiholes that enter and leave the area of an interferometer', py, S('telegraph'), J('telegraph'))
run('electrons that repel each other on a torus, with and without impurities', py, S('torus'), J('torus'))
run('the toric code on eighteen qubits', py, S('toric'), J('toric'))
run('errors and their repair', py, S('decoder'), J('decoder'), 10000)
run('the Haldane chain', py, S('haldane'), J('haldane'))
run('all braids of three particles', py, S('fibonacci'), J('fibonacci'))
run('the answers of the problems, each found a second time without its formula', py, S('problems'), J('problems'))
run('figures', py, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
