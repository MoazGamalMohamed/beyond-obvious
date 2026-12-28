"""run_all.py: the whole computer part of Lecture 31 in one run: simulations, figures, written notes.
   python run_all.py [OUT]           everything from the start (about an hour on four cores; nine holes on 27 cells need 6 GB of memory)
   python run_all.py [OUT] --short   without the largest crowds: all other programs, and the crowds of 21 cells with fewer angles
Everything lands in OUT (default: out): texture, bands, ideal, big, scan, flow, chern, order, edge, problems (.json), the seven figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, scipy, numba, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(next((a for a in sys.argv[1:] if a[0] != '-'), 'out')); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


J = lambda n: os.path.join(OUT, n + '.json'); S = lambda n: os.path.join(HERE, 'sim', n + '.py'); py = sys.executable
short = '--short' in sys.argv; c = ('2',) if short else ('1.2,1.6,2,2.4,2.8', '3.2,3.6,4')
run('the Bloch vector of the two layers over one cell', py, S('texture'), J('texture'))
run('bands, Chern number and geometry for ten angles', py, S('bands'), J('bands'))
run('four holes in an ideal band with the shortest repulsion', py, S('ideal'), J('ideal'))
run('conductance between contacts on an edge', py, S('edge'), J('edge'))
run('the answers of the problems, each found in a second way', py, S('problems'), J('problems'))
crowd = lambda title, part, out, *a: run(title, py, S('runs'), part, J(out), *a)
for n in (7, 14):
    for k, x in zip('ab', c): crowd(f'{n} holes on 21 cells, angles {x}', 'scan', f'scan{n}{k}', n, x)
    crowd(f'{n} holes on 21 cells, 3.7 degrees, stronger repulsion', 'scan', f'scan{n}e', n, '3.7', 5)
crowd('three flux quanta through the hole of the torus', 'flow', 'flow')
crowd('Chern numbers of the crowd at 1/3', 'chern', 'chern7', 7, 5, '2.')
crowd('Chern numbers of the crowd at 2/3', 'chern', 'chern14', 14, 5, '2.')
crowd('Chern numbers of the crystal', 'chern', 'chern7c', 7, 5, '3.6')
crowd('Chern numbers at 3.7 degrees with a stronger repulsion', 'chern', 'chern14e', 14, 5, '3.7', 5)
crowd('structure factor: liquid against crystal', 'order', 'order', *('1.6 2 2.4 2.8 3.2 3.6'.split()))
if short: print('short run: figures and notes need the full run'); sys.exit()
for k, x in zip('abc', ((0, 9), (9, 18), (18, 27))): crowd(f'nine holes on 27 cells, groups {x[0]} to {x[1] - 1}', 'big', 'big_' + k, '2', *x)
run('figures', py, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
