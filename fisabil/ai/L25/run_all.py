"""run_all.py: the whole computer part of Lecture 25 in one run: the model of Lecture 24 generates text in fourteen ways (temperature, top-k, top-p),
its next-letter distribution is measured on the test text, the puzzle of the lecture, the coin (exact), figures, written notes.
   python run_all.py [OUT]            everything, about two hours on four cores (needs the Lecture 24 model and text, see below)
   python run_all.py [OUT] stored     no model runs: figures and notes from the full results kept in the folder results
Everything lands in OUT (default: out): s25big.json, dist.json, puzzle.json, coin.json, sim.json, the figures as PDF and PNG, notes.pdf.
sample.py, dist.py and puzzle.py need the trained model of Lecture 24 and its letters: MODEL=path/to/big.pt (made by ../L24/run_all.py) and WIKI=folder with letters.npy.
Without them the stored results are used, and the script says so. coin.py needs nothing and always runs.
To change the experiment, change the numbers named in CODE_README.md and run this again.
Needs Python 3 with numpy, torch, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a != 'stored']; stored = 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '4')
BEGINNINGS = 200                                    # beginnings of the test text for every way of choosing (300 letters each)
WINDOWS = 400                                       # windows of 128 letters for the next-letter distribution (dist.py)


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


SIM = lambda n: os.path.join(HERE, 'sim', n); IN = lambda n: os.path.join(OUT, n); py = sys.executable; KEPT = lambda n: shutil.copy(os.path.join(HERE, 'results', n + '.json'), OUT)
M, W = os.environ.get('MODEL', ''), os.environ.get('WIKI', '')
if not stored and M and W and os.path.exists(M) and os.path.exists(os.path.join(W, 'letters.npy')):
    L = os.path.join(W, 'letters.npy')
    run('the puzzle: one beginning, five texts at tau = 1 and the greedy text', py, SIM('puzzle.py'), L, M, IN('puzzle.json'), 1, cwd=HERE + '/sim')
    run('the next-letter distribution on the test text: loss, entropy and its derivative, tail, nucleus', py, SIM('dist.py'), L, M, IN('dist.json'), WINDOWS, cwd=HERE + '/sim')
    run('fourteen ways of choosing, the same model', py, SIM('sample.py'), L, M, IN('s25big.json'), 8, BEGINNINGS, cwd=HERE + '/sim')
else:
    for n in ('puzzle', 'dist', 's25big'): KEPT(n)
    if not stored: print('\nMODEL and WIKI not given: the stored results are used')
run('the coin, exactly', py, SIM('coin.py'), IN('coin.json'), cwd=HERE + '/sim')
run('what the boards and the notes need, with the checks', py, SIM('pack.py'), OUT, IN('sim.json'), cwd=HERE + '/sim')
run('figures', py, os.path.join(HERE, 'notes', 'figs.py'), IN('sim.json'), OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
