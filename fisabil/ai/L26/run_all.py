"""run_all.py: the whole computer part of Lecture 26 in one run: the model of Lecture 24 is trained to answer in several ways, the harmonic approximation is checked in two weights, figures, written notes.
   python run_all.py [OUT]            everything, about an hour on four cores (needs the Lecture 24 model and text, see below)
   python run_all.py [OUT] stored     no training: figures and notes from the full results kept in the folder results
Everything lands in OUT (default: out): t26big.json, spring.json, sim.json, the figures as PDF and PNG, notes.pdf.
tune.py needs the trained model of Lecture 24 and its letters: MODEL=path/to/big.pt (made by ../L24/run_all.py) and WIKI=folder with letters.npy.
Without them the stored t26big.json is used, and the script says so.
To change the experiment, change the numbers named in CODE_README.md and run this again.
Needs Python 3 with numpy, torch, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a != 'stored']; stored = 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '4')
STEPS = 800                                         # training steps of every way (each way also tries three learning rates)


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


SIM = lambda n: os.path.join(HERE, 'sim', n); IN = lambda n: os.path.join(OUT, n); py = sys.executable; KEPT = lambda n: shutil.copy(os.path.join(HERE, 'results', n + '.json'), OUT)
M, W = os.environ.get('MODEL', ''), os.environ.get('WIKI', '')
if not stored and M and W and os.path.exists(M) and os.path.exists(os.path.join(W, 'letters.npy')):
    run('fine-tuning the Lecture 24 model in several ways', py, SIM('tune.py'), os.path.join(W, 'letters.npy'), M, IN('t26big.json'), STEPS, cwd=HERE + '/sim')
else:
    KEPT('t26big')
    if not stored: print('\nMODEL and WIKI not given: the stored results/t26big.json is used')
run('the harmonic approximation in two weights', py, SIM('spring.py'), IN('spring.json'), cwd=HERE + '/sim')
run('what the boards and the notes need, with the checks', py, SIM('pack.py'), OUT, IN('sim.json'), cwd=HERE + '/sim')
run('figures', py, os.path.join(HERE, 'notes', 'figs.py'), IN('sim.json'), OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
