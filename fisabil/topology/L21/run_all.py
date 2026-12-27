"""run_all.py: the whole computer part of Lecture 21 in one run: simulations, figures, written notes.
   python run_all.py [OUT]     everything from the start
Everything lands in OUT (default: out): flow, four, flux, signs, problems, fei (.json), the seven figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


J = lambda n: os.path.join(OUT, n + '.json')
STEPS = (('flow', 'the places of the packets in half a turn, the ramp that turns them into energies, and two sheets joined into one', [J('flow')]),
         ('four', 'two hundred crystals drawn by lot; four programs, and five where there is a centre of symmetry, say odd or even', [J('four'), 100]),
         ('flux', 'a dirty sheet rolled into a tube, with a flux through its hole', [J('flux')]),
         ('signs', 'the four signs: the sandwich on a lattice, the HgTe wells, and a map without a centre of symmetry', [J('signs')]),
         ('problems', 'the theorems and the problems of the notes, checked on random crystals', [J('problems')]))
shutil.copy(os.path.join(HERE, 'sim', 'points.json'), J('fei'))      # the measured points of the first figure, read off by hand and by sim/fei.py; nothing is computed from them
for name, title, args in STEPS: run(title, sys.executable, os.path.join(HERE, 'sim', name + '.py'), *args)
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
