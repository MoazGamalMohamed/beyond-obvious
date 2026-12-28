"""run_all.py: the whole computer part of Lecture 23 in one run: data, simulations, figures, written notes.
   python run_all.py [OUT]            everything, about forty minutes on four cores (the text is fetched once, 260 MB; WIKI=folder uses a copy that is already there)
   python run_all.py [OUT] stored     no simulation: figures and notes from the full results kept in the folder results
Everything lands in OUT (default: out): count, pieces, cheat, look, checks (.json), the trained network (cheat.pt), the figures as PDF and PNG, notes.pdf.
To change the experiment, change the numbers named in CODE_README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, torch, matplotlib, pyarrow. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a not in ('stored',)]; stored = 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '2')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


SIM = lambda n: os.path.join(HERE, 'sim', n); IN = lambda n: os.path.join(OUT, n + '.json'); NAMES = ('count', 'pieces', 'cheat', 'look', 'checks'); py = sys.executable
if stored:
    for n in NAMES: shutil.copy(os.path.join(HERE, 'results', n + '.json'), OUT)
else:
    DATA = os.environ.get('WIKI') or os.path.join(HERE, 'data'); L = os.path.join(DATA, 'letters.npy')
    if not os.path.exists(L):
        if not os.path.exists(os.path.join(DATA, '0.parquet')): run('the text', py, SIM('get.py'), DATA)
        run('letters', py, SIM('text.py'), os.path.join(DATA, '0.parquet'), DATA)
    run('the weights of GPT-2 and GPT-3, counted', py, SIM('count.py'), IN('count')); run('byte pair encoding', py, SIM('pieces.py'), L, IN('pieces')); run('with the causal mask and without it', py, SIM('cheat.py'), L, IN('cheat'))
    run('the trained network, examined', py, SIM('look.py'), L, IN('cheat'), IN('look')); run('the theorems against numbers', py, SIM('checks.py'), L, IN('checks'))
run('figures', py, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
