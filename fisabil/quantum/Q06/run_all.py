"""run_all.py: the whole computer part of Lecture 6 in one run: simulations, figures, written notes.
   python run_all.py [OUT]            everything from the beginning (about one minute)
   python run_all.py [OUT] stored     no simulation: figures and notes from the results kept in the folder results
Everything lands in OUT (default: out): gate.json, ions.json, pairs.json, message.json, the figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers at the top of sim/gate.py (two electrons in silicon), sim/ions.py (ions in a trap), sim/pairs.py (random pairs), or the picture in sim/picture.txt, and run this again.
Needs Python 3 with numpy and matplotlib. The PDF also needs XeLaTeX and pdfseparate; without them this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a != 'stored']; stored = 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
SIM = {'gate': 'two electrons in silicon and microwaves: the Schrödinger equation alone', 'ions': 'two and four ions, one shared vibration, one pulse', 'pairs': 'a map of random pairs, and a third qubit', 'message': 'a word that appears in neither list'}
INPUT = {'ions': 'nist2000.json', 'message': 'picture.txt'}                       # points of the Boulder paper; the word


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


for name, title in SIM.items():
    if stored: shutil.copy(os.path.join(HERE, 'results', name + '.json'), OUT)
    else: run(title, sys.executable, os.path.join(HERE, 'sim', name + '.py'), *([os.path.join(HERE, 'sim', INPUT[name])] if name in INPUT else []), f'{OUT}/{name}.json')
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), *(f'{OUT}/{n}.json' for n in SIM), OUT)
if shutil.which('xelatex') and shutil.which('pdfseparate'):
    for f in ('notes.tex', 'sketch.tex'): shutil.copy(os.path.join(HERE, 'notes', f), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    tex = ('xelatex', '-interaction=batchmode', '-halt-on-error')
    run('sketches', *tex, 'sketch.tex', cwd=OUT); run('one file for every sketch', 'pdfseparate', 'sketch.pdf', 'sketch%d.pdf', cwd=OUT)
    for k in (1, 2, 3): run('written notes, pass %d' % k, *tex, 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
