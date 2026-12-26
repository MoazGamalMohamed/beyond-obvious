"""run_all.py: the whole computer part of Lecture 11 in one run: data, simulations, figures, written notes.
   python run_all.py [OUT]            everything, about ten minutes
   python run_all.py [OUT] stored     no simulation: figures and notes from the full results kept in the folder results
Everything lands in OUT (default: out): stairs, ring, folds, problems, annulus, digits (.json), the figures as PDF and PNG, notes.pdf. The pictures of handwritten digits are brought once from their source into data/.
To change the experiment, change the numbers named in CODE_README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, matplotlib, pyarrow, pillow. The PDF also needs XeLaTeX; without it this last step is skipped."""
import glob, os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a not in ('stored',)]; stored = 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '4')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


SIM = lambda n: os.path.join(HERE, 'sim', n); IN = lambda n: os.path.join(OUT, n + '.json'); NAMES = ('stairs', 'ring', 'folds', 'problems', 'annulus', 'digits')
if stored:
    for n in NAMES: shutil.copy(os.path.join(HERE, 'results', n + '.json'), OUT)
else:
    DATA = os.environ.get('MADBASE') or os.path.join(HERE, 'data')
    if not os.path.exists(os.path.join(DATA, 'train.npz')): run('pictures of handwritten digits', sys.executable, SIM('get.py'), DATA)
    run('the lamp of the stairs from a thousand starts', sys.executable, SIM('stairs.py'), IN('stairs'))
    run('a fence around a circle', sys.executable, SIM('ring.py'), IN('ring'))
    run('a curve built from folds, and depth', sys.executable, SIM('folds.py'), IN('folds'))
    run('problems 1, 2, 3, 5, 6 and 7', sys.executable, SIM('problems.py'), IN('problems'))
    run('problem 8, a ring', sys.executable, SIM('annulus.py'), IN('annulus'))
    run('random questions on 60000 digits, and the price of the slope', sys.executable, SIM('digits.py'), DATA, IN('digits'))
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
