"""run_all.py: the whole computer part of Lecture 24 in one run: data, four trainings, the counting models, the benchmark, the checks, the solved problems, figures, written notes.
   python run_all.py [OUT]            everything, about four and a half hours on four cores (the text is fetched once, 260 MB; WIKI=folder uses a copy that is already there)
   python run_all.py [OUT] stored     no training: problems, figures and notes from the full results kept in the folder results
Everything lands in OUT (default: out): big, mid, small, little (.json and the trained models .pt), tables, bench, checks, problems (.json), the figures as PDF and PNG, notes.pdf.
To change the experiment, change the numbers named in CODE_README.md and run this again.
Needs Python 3 with numpy, torch, matplotlib, pyarrow. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a != 'stored']; stored = 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '4')
# the four models: layers L, vector length d, heads h, context window T, steps, largest learning rate, batch size, letters in the training text (0 = all but the test)
RUNS = dict(big=(6, 256, 8, 128, 16000, 1e-3, 32, 0), mid=(4, 128, 4, 128, 16000, 1e-3, 32, 0), small=(2, 64, 4, 128, 16000, 1e-3, 32, 0), little=(6, 256, 8, 128, 8000, 1e-3, 32, 1_000_000))


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


SIM = lambda n: os.path.join(HERE, 'sim', n); IN = lambda n: os.path.join(OUT, n); py = sys.executable
if stored:
    for n in ('big', 'mid', 'small', 'little', 'tables', 'bench', 'checks'): shutil.copy(os.path.join(HERE, 'results', n + '.json'), OUT)
else:
    DATA = os.environ.get('WIKI') or os.path.join(HERE, 'data'); L = os.path.join(DATA, 'letters.npy')
    if not os.path.exists(L):
        if not os.path.exists(os.path.join(DATA, '0.parquet')): run('the text', py, SIM('get.py'), DATA)
        run('letters', py, SIM('text.py'), os.path.join(DATA, '0.parquet'), DATA)
    for n, c in RUNS.items(): run('training: ' + n, py, SIM('train.py'), L, IN(n + '.pt'), *c)
    run('the counting models on the same test', py, SIM('tables.py'), L, IN('tables.json'))
    run('the test of Lecture 19', py, SIM('bench.py'), L, IN('bench.json'), *[f'{n}={IN(n + ".pt")}' for n in RUNS])
    run('the theorems against numbers', py, SIM('checks.py'), L, IN('checks.json'), OUT)
run('the solved problems', py, SIM('problems.py'), IN('problems.json'))
run('figures', py, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
