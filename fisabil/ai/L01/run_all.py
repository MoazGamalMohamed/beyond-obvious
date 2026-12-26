"""run_all.py: the whole computer part of Lecture 1 in one run: simulations, figures, written notes.
   python run_all.py [OUT]            full resolution
   python run_all.py [OUT] quick      the same steps on small samples (for a first look)
   python run_all.py [OUT] stored     no simulation: figures and notes from the full results kept in the folder results
Everything lands in OUT (default: out): leftright, forever, converge, hand, letters4, letters6, letters8, limits (.json), the figures as PDF and PNG, notes.pdf.
To change the experiment, change the numbers named in CODE_README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, scipy, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import glob, os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a not in ('quick', 'stored')]; quick, stored = 'quick' in sys.argv, 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


SIM = lambda n: os.path.join(HERE, 'sim', n); Q = ['quick'] if quick else []
STEPS = (('leftright', 'squares on the left, squares on the right: Washington, 1958', []), ('forever', 'twenty long examinations, and the ceiling', []), ('converge', 'the theorem: advance, distance, ceiling', []), ('hand', 'three evenings by hand; the lamp on the stairs; three neurons', []),
         ('letters', 'the next letter of Kalila wa-Dimna, four letters seen', [4]), ('letters', 'the same, six letters seen', [6]), ('letters', 'the same, eight letters seen', [8]), ('limits', 'the experiments of the problems: one lamp each, ants, square sizes, a teacher who lies, the size of a correction', []))
if stored:
    for f in glob.glob(os.path.join(HERE, 'results', '*')): shutil.copy(f, OUT)
else:
    for name, title, k in STEPS: run(title, sys.executable, SIM(name + '.py'), *([SIM('kalila.txt')] if k else []), os.path.join(OUT, name + ''.join(map(str, k)) + '.json'), *k, *Q)
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
