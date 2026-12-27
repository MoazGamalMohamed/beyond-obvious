"""run_all.py: the whole computer part of Lecture 28 in one run: the world of invented facts, the honesty of the Lecture 24 model, the preference world, figures, written notes.
   python run_all.py [OUT]            everything, about an hour on four cores (needs the Lecture 24 model and text, see below)
   python run_all.py [OUT] stored     no training: figures and notes from the full results kept in the folder results
Everything lands in OUT (default: out): facts.json, calib.json, align.json, the figures as PDF and PNG, notes.pdf.
calib.py needs the trained model of Lecture 24 and its letters: MODEL=path/to/big.pt (made by ../L24/run_all.py) and WIKI=folder with letters.npy.
Without them the stored calib.json is used, and the script says so.
To change the experiment, change the numbers named in CODE_README.md and run this again.
Needs Python 3 with numpy, torch, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a != 'stored']; stored = 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '4')
FACT_STEPS = 8000                                   # training steps of the machine on the invented facts (8000 = about a hundred passes over the text)


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


SIM = lambda n: os.path.join(HERE, 'sim', n); IN = lambda n: os.path.join(OUT, n); py = sys.executable; KEPT = lambda n: shutil.copy(os.path.join(HERE, 'results', n + '.json'), OUT)
if stored:
    for n in ('facts', 'calib', 'align'): KEPT(n)
else:
    run('invented facts: Good-Turing, error by mentions, grading', py, SIM('facts.py'), IN('facts.json'), FACT_STEPS, cwd=HERE + '/sim')
    run('preferences: Boltzmann optimum, DPO, Goodhart', py, SIM('align.py'), IN('align.json'), cwd=HERE + '/sim')
    M, W = os.environ.get('MODEL', ''), os.environ.get('WIKI', '')
    if M and W and os.path.exists(M) and os.path.exists(os.path.join(W, 'letters.npy')):
        run('honesty of the Lecture 24 model', py, SIM('calib.py'), os.path.join(W, 'letters.npy'), M, IN('calib.json'), cwd=HERE + '/sim')
    else: KEPT('calib'); print('\nMODEL and WIKI not given: the stored results/calib.json is used for the calibration figure')
run('figures', py, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
