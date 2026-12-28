"""run_all.py: the whole computer part of Lecture 2 in one run: simulations, figures, written notes.
   python run_all.py [OUT]            full resolution, about 20 minutes on 4 cores (the Monte Carlo part is 12 of them)
   python run_all.py [OUT] quick      the same steps on small samples, about 3 minutes (the points scatter more, the figures are for a first look)
   python run_all.py [OUT] stored     no simulation: figures and notes from the full results kept in the folder results, about 20 seconds
Everything lands in OUT (default: out): vortex.json, mc.json, corr.json, warm.npz, sheet.npz, the figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers at the top of the files in sim/ (sizes, temperatures, kappa, field) and run this again.
Needs Python 3 with numpy, scipy, matplotlib, numba. The PDF also needs XeLaTeX; without it this last step is skipped."""
import glob, os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a not in ('quick', 'stored')]; quick, stored = 'quick' in sys.argv, 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMBA_NUM_THREADS'): os.environ.setdefault(v, '1')      # xy.py starts four processes of its own


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


sim = lambda name: os.path.join(HERE, 'sim', name); q = ['quick'] if quick else []
if stored:
    for f in glob.glob(os.path.join(HERE, 'results', '*')): shutil.copy(f, OUT)
else:
    run('one vortex: energy, double vortex, flow of Kosterlitz, vortex in a superconductor', sys.executable, sim('vortex.py'), OUT + '/vortex.json')
    run('arrows at many temperatures and sizes: energy, stiffness, vortices (Monte Carlo)', sys.executable, sim('xy.py'), 'mc', OUT + '/mc.json', *q)
    run('agreement of two arrows at a distance', sys.executable, sim('xy.py'), 'corr', OUT + '/corr.json', *q)
    run('one sample warmed slowly', sys.executable, sim('xy.py'), 'warm', OUT + '/warm.json', *q)
    run('a square superconductor in a rising field', sys.executable, sim('sheet.py'), OUT + '/sheet.npz', *q)
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
