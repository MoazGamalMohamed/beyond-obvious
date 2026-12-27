"""run_all.py: the whole computer part of Lecture 10 in one run: data, simulations, figures, written notes.
   python run_all.py [OUT]            everything, about a quarter of an hour (the pictures of digits take most of it)
   python run_all.py [OUT] stored     no simulation: figures and notes from the full results kept in the folder results
Everything lands in OUT (default: out): curve, luck, memory, second, problems (.json), elephant.png, the figures as PDF and PNG, notes.pdf. The pictures of handwritten digits are brought once from their source into data/.
To change the experiment, change the numbers named in CODE_README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, matplotlib, pyarrow, pillow. The PDF also needs XeLaTeX; without it this last step is skipped."""
import glob, os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a not in ('stored',)]; stored = 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '4')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


SIM = lambda n: os.path.join(HERE, 'sim', n); IN = lambda n: os.path.join(OUT, n + '.json'); NAMES = ('curve', 'luck', 'memory', 'second', 'problems')
if stored:
    for n in NAMES: shutil.copy(os.path.join(HERE, 'results', n + '.json'), OUT)
else:
    DATA = os.environ.get('MADBASE') or os.path.join(HERE, 'data')
    if not os.path.exists(os.path.join(DATA, 'train.npz')): run('pictures of handwritten digits', sys.executable, SIM('get.py'), DATA)
    run('twelve points, 1 to 12 parameters, 20000 tables, spring, early stop', sys.executable, SIM('curve.py'), IN('curve'))
    run('a thousand students and a coin', sys.executable, SIM('luck.py'), IN('luck'))
    run('problems 1, 2, 4, 5, 7 and 8', sys.executable, SIM('problems.py'), IN('problems'))
    run('double descent with random questions', sys.executable, SIM('second.py'), DATA, IN('second'))
    run('ten neurons that learn a lottery by heart', sys.executable, SIM('memory.py'), DATA, IN('memory'))
    run('one small file for the drawings', sys.executable, SIM('pack.py'), DATA, OUT, IN('sim'))
run('the elephant', sys.executable, SIM('elephant.py'), os.path.join(OUT, 'elephant.png'))
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
