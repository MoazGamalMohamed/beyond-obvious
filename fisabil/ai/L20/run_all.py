"""run_all.py: the whole computer part of Lecture 20 in one run: data, simulations, figures, written notes.
   python run_all.py [OUT]            everything, about twenty minutes
   python run_all.py [OUT] stored     no simulation: figures and notes from the full results kept in the folder results
Everything lands in OUT (default: out): scale, look, pairs, many, problems (.json), the figures as PDF and PNG, notes.pdf.
To change the experiment, change the numbers named in CODE_README.md in the files in sim/ and run this again.
Needs Python 3 with numpy, torch, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import glob, json, os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a not in ('stored',)]; stored = 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '4')


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


SIM = lambda n: os.path.join(HERE, 'sim', n); IN = lambda n: os.path.join(OUT, n + '.json'); NAMES = ('scale', 'look', 'pairs', 'many', 'problems')
if stored:
    for n in NAMES: shutil.copy(os.path.join(HERE, 'results', n + '.json'), OUT)
else:
    for n, t in (('scale', 'why divide by the root of d'), ('look', 'the letter to remember, with one attention step'), ('many', 'how many pictures can be restored')): run(t, sys.executable, SIM(n + '.py'), IN(n))
    P = []
    for kind in ('look', 'bag'):
        for seed in '012': f = os.path.join(OUT, kind + seed + '.json'); run('numbers in words: %s, start %s' % (kind, seed), sys.executable, SIM('pairs.py'), f, kind, seed); P.append(json.load(open(f)))
    json.dump(P, open(IN('pairs'), 'w'), ensure_ascii=False); run('numbers of the solved problems', sys.executable, SIM('problems.py'), IN('problems'), OUT)
run('figures', sys.executable, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
