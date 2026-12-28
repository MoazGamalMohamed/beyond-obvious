"""run_all.py: the whole computer part of Lecture 23 in one run: simulations, figures, written notes.
   python run_all.py [OUT]            everything from the beginning (a few minutes)
   python run_all.py [OUT] stored     no simulation: figures and notes from the results kept in the folder results
Everything lands in OUT (default: out): one.json, two.json, replay.json, the figures as PDF and PNG, notes.pdf.
To change the physics, change the errors of one gate and the detectors in sim/one.py, the times and the extra phase of the controlled Z in sim/two.py, and the number of repeated experiments in sim/replay.py, and run this again.
Needs Python 3 with numpy, scipy and matplotlib. The PDF also needs XeLaTeX and pdfseparate; without them this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a != 'stored']; stored = 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
SIM = {'one': 'one qubit: the same gate, random gates, five errors, three detectors', 'two': 'two qubits: 11520 Clifford gates, with and without a controlled Z between them', 'replay': 'the Oxford experiment 600 times'}; DATA = os.path.join(HERE, 'sim', 'measured.json')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


for name, title in SIM.items():
    if stored: shutil.copy(os.path.join(HERE, 'results', name + '.json'), OUT)
    else: run(title, sys.executable, os.path.join(HERE, 'sim', name + '.py'), *([DATA] if name == 'replay' else []), f'{OUT}/{name}.json')
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), *(f'{OUT}/{n}.json' for n in SIM), DATA, OUT)
if shutil.which('xelatex') and shutil.which('pdfseparate'):
    for f in ('notes.tex', 'sketch.tex'): shutil.copy(os.path.join(HERE, 'notes', f), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    tex = ('xelatex', '-interaction=batchmode', '-halt-on-error')
    run('sketches', *tex, 'sketch.tex', cwd=OUT); run('one file for every sketch', 'pdfseparate', 'sketch.pdf', 'sketch%d.pdf', cwd=OUT)
    for k in (1, 2, 3): run('written notes, pass %d' % k, *tex, 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
