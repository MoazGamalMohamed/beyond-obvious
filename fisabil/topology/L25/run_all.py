"""run_all.py: the whole computer part of Lecture 25 in one run: simulations, figures, written notes.
   python run_all.py [OUT]     everything from the start
Everything lands in OUT (default: out): cooper, core, grain, lead, dots, knob, peak, chain, ring, wire, josephson, problems (.json), the ten figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers named in README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, scipy, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


J = lambda n: os.path.join(OUT, n + '.json')
STEPS = (('cooper', 'two electrons with a weak attraction, above a full sea and in empty space: is there a bound pair? Then the gap of all pairs together'),
         ('core', 'the free energy of the pairs, at rest and in motion: what is left of it near the critical temperature?'),
         ('grain', 'a piece of metal with a fixed number of electrons, solved with all its states: how much energy does one more electron need?'),
         ('lead', 'the lead crystal of Paris: the free energy of the lonely electron at every temperature, beside the measured voltages'),
         ('dots', 'two rooms with a bridge and a bank between them, for all heights of the two rooms'),
         ('knob', 'three rooms, the middle one on a superconductor: one knob that makes the bridge and the bank equal'),
         ('peak', 'the current that a wire at each room measures, from the matrix of the whole device'),
         ('chain', 'twelve rooms with random heights and all their 4096 states: does any room know whether the number is even or odd?'),
         ('ring', 'the chain closed to a ring: is the number of electrons in its lowest state even or odd?'),
         ('wire', 'a semiconductor wire on a superconductor in a magnetic field, touched at both ends; one of its ends is smooth'),
         ('josephson', 'two superconductors joined by a weak bridge, with halves at the bridge and without: after how many turns of the phase is the state back?'),
         ('problems', 'the theorems and the problems of the notes, checked by programs that do not use them'))
for name, title in STEPS: run(title, sys.executable, os.path.join(HERE, 'sim', name + '.py'), J(name))
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
