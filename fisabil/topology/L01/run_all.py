"""run_all.py: the whole computer part of Lecture 1 in one run: simulations, figures, written notes.
   python run_all.py [OUT]            full resolution, about 2 minutes on 4 cores
   python run_all.py [OUT] quick      the same steps with fewer electron energies in the Hall curve, about 1 minute
   python run_all.py [OUT] stored     no simulation: figures and notes from the full results kept in the folder results, about 15 seconds
Everything lands in OUT (default: out): gate.npz, winding.json, ring.json, the figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers at the top of the files in sim/ (grid, field, dirt, ring length, noise) and run this again.
Needs Python 3 with numpy, scipy, matplotlib. The PDF also needs XeLaTeX and pdfseparate; without them this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a not in ('quick', 'stored')]; quick, stored = 'quick' in sys.argv, 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')      # hallbar.py starts four processes of its own; more threads in each of them would only get in the way


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


sim = lambda name: os.path.join(HERE, 'sim', name)
if stored:
    for f in ('winding.json', 'ring.json', 'gate.npz'): shutil.copy(os.path.join(HERE, 'results', f), OUT)
else:
    run('curves around a point: noise, shifted circle, polynomial', sys.executable, sim('winding.py'), OUT + '/winding.json')
    run('superconducting ring (Ginzburg-Landau)', sys.executable, sim('ring.py'), OUT + '/ring.json')
    run('checks of the Hall bar: current conservation, clean and dirty chips', sys.executable, sim('hallbar.py'), 'check')
    run('Hall resistance of three dirty chips (Schroedinger)', sys.executable, sim('hallbar.py'), 'gate', OUT + '/gate.npz', *(['1.0'] if quick else []))
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex') and shutil.which('pdfseparate'):
    for f in ('notes.tex', 'sketch.tex'): shutil.copy(os.path.join(HERE, 'notes', f), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    tex = ('xelatex', '-interaction=batchmode', '-halt-on-error')
    run('sketches', *tex, 'sketch.tex', cwd=OUT); run('one file for every sketch', 'pdfseparate', 'sketch.pdf', 'sketch%d.pdf', cwd=OUT)
    for k in (1, 2, 3): run('written notes, pass %d' % k, *tex, 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
