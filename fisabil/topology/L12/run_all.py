"""run_all.py: the whole computer part of Lecture 12 in one run: simulations, figures, written notes.
   python run_all.py [OUT] [SHEETS]     everything from the start, SHEETS = number of dirty sheets in the last program (48)
Everything lands in OUT (default: out): walk, hills, lakes, ring, bar, dust (.json, .npz), the figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in CODE_README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, scipy, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
SHEETS = sys.argv[2] if len(sys.argv) > 2 else '48'
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


STEPS = (('walk', 'three electrons as waves: round a hill, round a valley, along the wall', ()), ('hills', 'all states of the lowest step on a landscape', ()),
         ('lakes', '9200 landscapes: at which level does the water cross?', ()), ('ring', 'the ring of Laughlin, one flux quantum in time', ()),
         ('bar', 'eight bars with six contacts', ()), ('dust', 'how many impurities: %s sheets' % SHEETS, (SHEETS,)))
for name, title, more in STEPS: run(title, sys.executable, os.path.join(HERE, 'sim', name + '.py'), os.path.join(OUT, name + '.json'), *more)
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
