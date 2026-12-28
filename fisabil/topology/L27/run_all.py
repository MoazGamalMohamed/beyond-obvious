"""run_all.py: the whole computer part of Lecture 27 in one run: simulations, figures, written notes.
   python run_all.py [OUT]     everything from the start
Everything lands in OUT (default: out): levels, zero, rooms, table, chains, helium, eight, clock, problems (.json), the ten figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, scipy, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


J = lambda n: os.path.join(OUT, n + '.json'); S = lambda n: os.path.join(HERE, 'sim', n + '.py'); py = sys.executable
run('distances between the levels of 24 nuclei, and of random matrices with three kinds of symmetry', py, S('levels'), J('levels'))
run('how near does a level come to zero, 400000 random systems for each of the ten classes', py, S('zero'), J('zero'))
run('three small systems whose parameters change slowly', py, S('rooms'), J('rooms'))
P = ['A,AIII,AI,BDI,D', 'DIII,AII,CII,C,CI']; T = [subprocess.Popen([py, S('masses'), J(f'masses{i}'), '7', p], stdout=open(os.path.join(OUT, f'masses{i}.log'), 'w')) for i, p in enumerate(P)]
print('\n== the eighty boxes: smallest matrices, allowed masses, number of pieces (two programs side by side)', flush=True)
if any([t.wait() for t in T]): sys.exit('masses.py failed')
run('the table, compared with the printed one', py, S('table'), J('table'), J('masses0'), J('masses1'))
run('ten chains with impurities, one to four copies', py, S('chains'), J('chains'))
run('the measured heat of superfluid helium three', py, S('helium'), J('helium'))
run('eight halves and an interaction that leaves one lowest state', py, S('eight'), J('eight'))
run('4 to 24 halves joined four at a time by random numbers', py, S('clock'), J('clock'), ','.join(str(n) for n in range(4, 25)), '12000')
run('the answers of the eleven problems, each found a second time without its formula', py, S('problems'), J('problems'))
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
