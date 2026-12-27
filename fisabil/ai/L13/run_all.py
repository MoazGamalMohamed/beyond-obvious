"""run_all.py: the whole computer part of Lecture 13 in one run: data, simulations, figures, written notes.
   python run_all.py [OUT]            everything, about three minutes
   python run_all.py [OUT] stored     no simulation: figures and notes from the full results kept in the folder results
Everything lands in OUT (default: out): read, batch, inside, maps, fool, trust, eleven, problems (.json), net.npz, the figures as PDF and PNG, notes.pdf. The pictures of handwritten digits are brought once from their source into data/.
To change the experiment, change the numbers named in CODE_README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, matplotlib, pyarrow, pillow. The PDF also needs XeLaTeX; without it this last step is skipped."""
import glob, os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a not in ('stored',)]; stored = 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '4')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


SIM = lambda n: os.path.join(HERE, 'sim', n); IN = lambda n: os.path.join(OUT, n + '.json'); NAMES = ('read', 'batch', 'inside', 'maps', 'fool', 'trust', 'eleven', 'problems'); NET = os.path.join(OUT, 'net.npz')
if stored:
    for n in NAMES: shutil.copy(os.path.join(HERE, 'results', n + '.json'), OUT)
else:
    DATA = os.environ.get('MADBASE') or os.path.join(HERE, 'data')
    if not os.path.exists(os.path.join(DATA, 'train.npz')): run('pictures of handwritten digits', sys.executable, SIM('get.py'), DATA)
    run('training, the choice of width and epoch, the test', sys.executable, SIM('read.py'), DATA, IN('read'), NET)
    run('the noise of the slope and the ball in the valley', sys.executable, SIM('batch.py'), DATA, IN('batch'))
    run('what the neurons learned', sys.executable, SIM('inside.py'), DATA, NET, IN('inside'), IN('maps'))
    run('fooling the network, moved digits, noise, silence', sys.executable, SIM('fool.py'), DATA, NET, IN('fool'))
    run('is its confidence honest: calibration, one temperature', sys.executable, SIM('trust.py'), DATA, NET, IN('trust'))
    run('problem 8: an eleventh answer', sys.executable, SIM('eleven.py'), DATA, IN('eleven'))
    run('problems 1 to 7', sys.executable, SIM('problems.py'), IN('read'), IN('batch'), IN('problems'))
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
