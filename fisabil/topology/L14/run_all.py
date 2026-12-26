"""run_all.py: the whole computer part of Lecture 14 in one run: simulations, figures, written notes.
   python run_all.py [OUT]     everything from the start
Everything lands in OUT (default: out): butterfly, gaps, dust, bragg, zoom, combs, sheet, contest (.json), the eleven figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, scipy, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '2')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


STEPS = (('butterfly', 'the allowed energies of a crystal in a field, for every fraction with q up to 47', ()), ('gaps', 'two whole numbers for every gap, found in three ways', ('butterfly',)),
         ('dust', 'what is left when the big house grows without end', ()), ('bragg', 'what does the first whole number count?', ()), ('zoom', 'the butterfly inside the butterfly', ()),
         ('combs', 'two combs are slid past a gate: Schroedinger\'s equation in time', ()), ('sheet', 'which way does an electron turn, and how many come in with the flux? Schroedinger\'s equation in time', ()),
         ('contest', 'the field against a crystal that grows from nothing', ()))
for name, title, needs in STEPS: run(title, sys.executable, os.path.join(HERE, 'sim', name + '.py'), *[os.path.join(OUT, n + '.json') for n in needs], os.path.join(OUT, name + '.json'))
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
