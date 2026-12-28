"""run_all.py: the whole computer part of Lecture 5 in one run: simulations, figures, written notes.
   python run_all.py [OUT]            everything from the beginning, about three minutes on four cores
   python run_all.py [OUT] stored     no simulation: figures and notes from the results kept in the folder results
Everything lands in OUT (default: out): pair.json, tables.json, grow.json, geneva.json, the figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers at the top of sim/pair.py (two particles, barrier, phases), sim/tables.py (random states), sim/geneva.py (the experiment of 1998), or the largest number of qubits in LARGEST below, and run this again.
Needs Python 3 with numpy, scipy, matplotlib. The PDF also needs XeLaTeX and pdfseparate; without them this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a != 'stored']; stored = 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
LARGEST = 27                                                                 # grow.py: the list of 27 qubits takes 2 GiB
SIM = {'pair': 'two particles, two beam splitters: the Schrödinger equation alone', 'tables': 'random states of two qubits: what one qubit alone shows, and the concurrence', 'grow': 'memory and time of a simulation, one more qubit at a time', 'geneva': 'the Geneva experiment pair by pair'}


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


for name, title in SIM.items():
    if stored: shutil.copy(os.path.join(HERE, 'results', name + '.json'), OUT)
    else: run(title, sys.executable, os.path.join(HERE, 'sim', name + '.py'), f'{OUT}/{name}.json', *([LARGEST] if name == 'grow' else []))
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), *(f'{OUT}/{n}.json' for n in SIM), OUT)
if shutil.which('xelatex') and shutil.which('pdfseparate'):
    for f in ('notes.tex', 'sketch.tex'): shutil.copy(os.path.join(HERE, 'notes', f), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    tex = ('xelatex', '-interaction=batchmode', '-halt-on-error')
    run('sketches', *tex, 'sketch.tex', cwd=OUT); run('one file for every sketch', 'pdfseparate', 'sketch.pdf', 'sketch%d.pdf', cwd=OUT)
    for k in (1, 2, 3): run('written notes, pass %d' % k, *tex, 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
