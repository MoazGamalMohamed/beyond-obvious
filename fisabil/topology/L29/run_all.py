"""run_all.py: the whole computer part of Lecture 29 in one run: simulations, figures, written notes.
   python run_all.py [OUT]     everything from the start
Everything lands in OUT (default: out): ground, hole, p10 to p32, rain, weigh, family, problems (.json), the four figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, scipy, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


J = lambda n: os.path.join(OUT, n + '.json'); S = lambda n: os.path.join(HERE, 'sim', n + '.py'); py = sys.executable
run('three to nine electrons that repel each other on a sphere: lowest state, gap, overlap', py, S('ground'), J('ground'))
run('one flux quantum more: the charge that is missing around it', py, S('hole'), J('hole'))
for n in ('10', '11', '30', '31', '32'): run('fifty electrons moved by random numbers: exponent %s, new zeros at the centre: %s' % tuple(n), py, S('plasma'), J('p' + n), n)
run('charges that cross a barrier at random moments: current and noise', py, S('rain'), J('rain'))
run('the charge from the measured points of 1997', py, S('weigh'), J('weigh'))
run('six, seven and eight electrons at every flux, against composite fermions', py, S('family'), J('family'))
run('the answers of the problems, each found a second time without its formula', py, S('problems'), J('problems'))
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT, os.path.join(HERE, 'sim', 'measured.json'))
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
