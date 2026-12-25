"""run_all.py: the whole computer part of Lecture 8 in one run: simulations, figures, written notes.
   python run_all.py [OUT]            full resolution, about 3 minutes
   python run_all.py [OUT] quick      the same steps on small samples, about half a minute (for a first look)
   python run_all.py [OUT] stored     no simulation: figures and notes from the full results kept in the folder results, about 20 seconds
Everything lands in OUT (default: out): pairs, number, ends, walker, problems (.json), the figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in CODE_README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import glob, os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a not in ('quick', 'stored')]; quick, stored = 'quick' in sys.argv, 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


STEPS = (('pairs', 'atoms on springs with one electron each: do they pair?'), ('number', 'two rows with the same energies; the number from the states; 300 ways from one row to the other'),
         ('ends', 'rows with two ends; a ring with an odd number of atoms'), ('walker', 'an electron let go in the middle of a row; the experiment of 2019; bridges by dice'), ('problems', 'the answers of the six problems'))
if stored:
    for f in glob.glob(os.path.join(HERE, 'results', '*')): shutil.copy(f, OUT)
else:
    for name, title in STEPS: run(title, sys.executable, os.path.join(HERE, 'sim', name + '.py'), os.path.join(OUT, name), *(['quick'] if quick else []))
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
