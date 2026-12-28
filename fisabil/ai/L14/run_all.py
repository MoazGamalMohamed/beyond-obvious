"""run_all.py: the whole computer part of Lecture 14 in one run: data, simulations, figures, written notes.
   python run_all.py [OUT]            everything, about fifteen minutes
   python run_all.py [OUT] stored     no simulation: figures and notes from the full results kept in the folder results
Everything lands in OUT (default: out): chain, canyon, starts, adam, dead, wake, checks, scale, drop, smooth, problems (.json), the figures as PDF and PNG, notes.pdf. The pictures of handwritten digits are brought once from their source into data/.
To change the experiment, change the numbers named in CODE_README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, matplotlib, pyarrow, pillow. The PDF also needs XeLaTeX; without it this last step is skipped."""
import glob, os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a not in ('stored',)]; stored = 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '4')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


SIM = lambda n: os.path.join(HERE, 'sim', n); IN = lambda n: os.path.join(OUT, n + '.json'); NAMES = ('chain', 'canyon', 'starts', 'adam', 'dead', 'wake', 'checks', 'scale', 'drop', 'smooth', 'problems')
if stored:
    for n in NAMES: shutil.copy(os.path.join(HERE, 'results', n + '.json'), OUT)
else:
    DATA = os.environ.get('MADBASE') or os.path.join(HERE, 'data')
    if not os.path.exists(os.path.join(DATA, 'train.npz')): run('pictures of handwritten digits', sys.executable, SIM('get.py'), DATA)
    run('every derivative against its definition', sys.executable, SIM('deep.py'))
    run('mean square of the outputs through thirty layers', sys.executable, SIM('chain.py'), IN('chain'))
    run('a loss with a large condition number, with and without momentum', sys.executable, SIM('canyon.py'), IN('canyon'))
    run('nine standard deviations of the first weights, with and without batch normalization', sys.executable, SIM('starts.py'), DATA, IN('starts'))
    run('three methods, and the loss in other units', sys.executable, SIM('adam.py'), DATA, IN('adam'))
    run('dead rectifiers; large, small and decreasing learning rate', sys.executable, SIM('dead.py'), DATA, IN('dead'))
    run('dead rectifiers with batch normalization; all the methods together', sys.executable, SIM('wake.py'), DATA, IN('wake'))
    run('the first loss; a hundred pictures only', sys.executable, SIM('checks.py'), DATA, IN('checks'))
    run('batch normalization and the length of the weight vectors', sys.executable, SIM('scale.py'), IN('scale'))
    run('dropout, 5000 pictures', sys.executable, SIM('drop.py'), DATA, IN('drop'))
    run('one step with a growing learning rate; inputs of the last hidden layer', sys.executable, SIM('smooth.py'), DATA, IN('smooth'))
    run('problems 1, 2, 4, 6, 7, 8', sys.executable, SIM('problems.py'), IN('checks'), IN('problems'))
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
