"""run_all.py: the whole computer part of Lecture 3 in one run: simulations, figures, written notes.
   python run_all.py [OUT]            everything from the beginning, about ten minutes on four cores
   python run_all.py [OUT] stored     no simulation: figures and notes from the results kept in the folder results
Everything lands in OUT (default: out): neutron.json, chips.json, the figures as PDF and PNG, notes.pdf.
To change the physics, change the numbers at the top of sim/neutron.py (beam, crystal, magnet) and sim/chips.py (light channels), or, in their last parts, the strengths of the field, the start directions, the number of states and gates, and run this again.
Needs Python 3 with numpy, scipy, matplotlib, pillow. The PDF also needs XeLaTeX and pdfseparate; without them this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a != 'stored']; stored = 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


if stored: [shutil.copy(os.path.join(HERE, 'results', f), OUT) for f in ('neutron.json', 'chips.json')]
else:
    run('neutrons in a crystal with three plates and a magnet: the Schrödinger equation alone', sys.executable, os.path.join(HERE, 'sim', 'neutron.py'), OUT + '/neutron.json', OUT + '/film')
    run('12 gates of light on a chip, 24 states each: the wave equation alone', sys.executable, os.path.join(HERE, 'sim', 'chips.py'), OUT + '/chips.json')
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT + '/neutron.json', OUT + '/chips.json', OUT)
if shutil.which('xelatex') and shutil.which('pdfseparate'):
    for f in ('notes.tex', 'sketch.tex'): shutil.copy(os.path.join(HERE, 'notes', f), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    tex = ('xelatex', '-interaction=batchmode', '-halt-on-error')
    run('sketches', *tex, 'sketch.tex', cwd=OUT); run('one file for every sketch', 'pdfseparate', 'sketch.pdf', 'sketch%d.pdf', cwd=OUT)
    for k in (1, 2, 3): run('written notes, pass %d' % k, *tex, 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
