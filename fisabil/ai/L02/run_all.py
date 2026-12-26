"""run_all.py: the whole computer part of Lecture 2 in one run: data, simulations, figures, written notes.
   python run_all.py [OUT]            full resolution
   python run_all.py [OUT] quick      the same steps on smaller samples (for a first look)
   python run_all.py [OUT] stored     no simulation: figures and notes from the full results kept in the folder results
Everything lands in OUT (default: out): colour, space, digits, limits, sim (.json), the figures as PDF and PNG, notes.pdf. The pictures of handwritten digits are brought once from their source into data/.
To change the experiment, change the numbers named in CODE_README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, matplotlib, pyarrow, pillow. The PDF also needs XeLaTeX; without it this last step is skipped."""
import glob, os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a not in ('quick', 'stored')]; quick, stored = 'quick' in sys.argv, 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


DATA = os.path.join(HERE, 'data'); SIM = lambda n: os.path.join(HERE, 'sim', n); Q = ['quick'] if quick else []
STEPS = (('colour', 'three lamps, three cones: who makes the yellow', []), ('space', 'random arrows in 2 to 784 dimensions', []), ('digits', 'ten averages of handwritten Arabic digits, and the neuron inside', [DATA]), ('limits', 'the experiments of the problems: moved and centred pictures, a stroke, sums of random arrows', [DATA]))
if stored:
    for f in glob.glob(os.path.join(HERE, 'results', '*')): shutil.copy(f, OUT)
else:
    if not os.path.exists(os.path.join(DATA, 'test.npz')): run('the pictures of MADBase from their source', sys.executable, SIM('get.py'), DATA)
    for name, title, k in STEPS: run(title, sys.executable, SIM(name + '.py'), *k, os.path.join(OUT, name + '.json'), *(Q if name in ('space', 'digits') else []))
    run('one small file for the drawings', sys.executable, SIM('pack.py'), OUT, DATA, os.path.join(OUT, 'sim.json'))
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
