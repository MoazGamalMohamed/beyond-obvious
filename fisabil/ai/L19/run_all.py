"""run_all.py: the whole computer part of Lecture 19 in one run: data, simulations, figures, written notes.
   python run_all.py [OUT]            everything, about three and a half hours
   python run_all.py [OUT] stored     no simulation: figures and notes from the full results kept in the folder results
Everything lands in OUT (default: out): count, cut, write, facts, probe, code, problems (.json) and the networks (window.pt, door.pt), the figures as PDF and PNG, notes.pdf. The text (Arabic Wikipedia) is brought once from its source into data/.
To change the experiment, change the numbers named in CODE_README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, torch, matplotlib, pyarrow. The PDF also needs XeLaTeX; without it this last step is skipped."""
import glob, os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a not in ('stored',)]; stored = 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '4')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


SIM = lambda n: os.path.join(HERE, 'sim', n); IN = lambda n: os.path.join(OUT, n + '.json'); NAMES = ('count', 'cut', 'write', 'facts', 'probe', 'code', 'problems')
if stored:
    for n in NAMES: shutil.copy(os.path.join(HERE, 'results', n + '.json'), OUT)
else:
    DATA = os.environ.get('WIKI') or os.path.join(HERE, 'data'); L = os.path.join(DATA, 'letters.npy'); W, D = os.path.join(OUT, 'window.pt'), os.path.join(OUT, 'door.pt')
    if not os.path.exists(os.path.join(DATA, '0.parquet')): run('the text', sys.executable, SIM('get.py'), DATA)
    if not os.path.exists(L): run('letters', sys.executable, SIM('text.py'), os.path.join(DATA, '0.parquet'), DATA)
    for n in ('count', 'cut', 'write', 'facts'): run(n, sys.executable, SIM(n + '.py'), IN(n), L)
    run('the window network learns', sys.executable, SIM('net.py'), W, L, 'window', '45', '4')
    run('the door network learns', sys.executable, SIM('net.py'), D, L, 'door', '75', '4')
    run('both networks are asked', sys.executable, SIM('probe.py'), IN('probe'), L, W, D)
    run('one number and back', sys.executable, SIM('code.py'), IN('code'), L, D)
    run('problems', sys.executable, SIM('problems.py'), IN('problems'), OUT)
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
