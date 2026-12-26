"""run_all.py: the whole computer part of Lecture 15 in one run: simulations, figures, written notes.
   python run_all.py [OUT]     everything from the start
Everything lands in OUT (default: out): cones, packets, wall, border, loops, steps, halves, light, pictures (.json), the eleven figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, scipy, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '2')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


STEPS = (('cones', 'where the two energies touch, how steep they are there, and the mass that a turning electron shows'), ('packets', 'three pushes on two sheets: Schroedinger\'s equation in time'),
         ('wall', 'can a wall of voltage stop these electrons?'), ('border', 'what lives on the line between two sheets?'), ('loops', 'which phase does a state bring home from a turn around the tip?'),
         ('steps', 'the honeycomb in a magnetic field'), ('halves', 'one cone carries one half: three separate tests'), ('light', 'which part of the light does one sheet swallow?'), ('pictures', 'lines and maps for the figures'))
for name, title in STEPS: run(title, sys.executable, os.path.join(HERE, 'sim', name + '.py'), os.path.join(OUT, name + '.json'))
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
