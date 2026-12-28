"""run_all.py: the whole computer part of Lecture 3 in one run: simulations, figures, written notes.
   python run_all.py [OUT]            full resolution, about 5 minutes
   python run_all.py [OUT] quick      the same steps on small samples, about 1 minute (for a first look)
   python run_all.py [OUT] stored     no simulation: figures and notes from the full results kept in the folder results, about 20 seconds
Everything lands in OUT (default: out): count, profile, bound, relax, phases, death, turn, kick, look_minus, look_plus, look_ring, move (.json, films as .npz), the figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in CODE_README.md in the files in sim/ (screw, field, sizes, damping, push) and run this again.
Needs Python 3 with numpy, scipy, matplotlib, numba. The PDF also needs XeLaTeX; without it this last step is skipped."""
import glob, os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a not in ('quick', 'stored')]; quick, stored = 'quick' in sys.argv, 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMBA_NUM_THREADS'): os.environ.setdefault(v, '1')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


sim = lambda name: os.path.join(HERE, 'sim', name); q = ['quick'] if quick else []; to = lambda name: os.path.join(OUT, name)
if stored:
    for f in glob.glob(os.path.join(HERE, 'results', '*')): shutil.copy(f, OUT)
else:
    for mode, title in (('count', 'the covering number is an integer: random arrows, polynomials, half a ball'), ('profile', 'one skyrmion: radius and energy against the field'), ('bound', 'only the stiffness: energy against 4 pi J |Q|'),
                        ('relax', 'random arrows cool to a lattice of skyrmions'), ('phases', 'screw, lattice of skyrmions, arrows all up: which one has the lowest energy'), ('death', 'the field on one skyrmion grows until it dies')): run(title, sys.executable, sim('magnet.py'), mode, to(mode), *q)
    for mode, title in (('turn', 'the phase of a spin that is carried round a path'), ('kick', 'a wave of electrons crosses a knot')): run(title, sys.executable, sim('electron.py'), mode, to(mode), *q)
    for name in ('minus', 'plus', 'ring'): run('picture of a narrow wave on a knot: ' + name, sys.executable, sim('electron.py'), 'look', to('look_' + name), name, *q)
    run('a knot is pushed: one layer, two layers, and the rest left by a mesh', sys.executable, sim('move.py'), to('move'), *q)
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
