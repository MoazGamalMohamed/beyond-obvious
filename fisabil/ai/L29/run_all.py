"""run_all.py: the whole computer part of Lecture 29 in one run: the game of the cups, the step-by-step version and the direct-answer versions, votes, learning from the last answer alone,
the steps changed by hand, the formulas checked without any network, figures, written notes.
   python run_all.py [OUT]            everything, about an hour on four cores
   python run_all.py [OUT] stored     no training: figures and notes from the full results kept in the folder results
Everything lands in OUT (default: out): theory.json, steps.json, direct_1..4.json, votes.json, learn.json, touch.json, the figures as PDF and PNG, notes.pdf.
To change the experiment, change the numbers named in CODE_README.md and run this again.
Needs Python 3 with numpy, torch, matplotlib. The PDF also needs XeLaTeX; without it this last step is skipped."""
import json, os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a != 'stored']; stored = 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')             # small models: one core for each training, several trainings side by side
CORES = 4                                           # how many trainings run at the same time
LAYERS = (1, 2, 3, 4)                               # layers of the direct-answer version
ROADS = ('8:0', '8:1', '8:2', '16:0', '32:0')       # learning from the last answer alone, k:seed
SIM = lambda n: os.path.join(HERE, 'sim', n); IN = lambda n: os.path.join(OUT, n); py = sys.executable; KEEP = ['theory', 'steps', 'votes', 'learn', 'touch'] + ['direct_%d' % L for L in LAYERS]


def run(title, *jobs, env=None):
    """jobs = [(script, arguments ...), ...]: run them, at most CORES at the same time"""
    t = time.time(); print('\n== ' + title, flush=True); left, on = list(jobs), []
    while left or on:
        while left and len(on) < CORES: on.append(subprocess.Popen([str(c) for c in left.pop(0)], cwd=HERE + '/sim', env={**os.environ, **(env or {})}))
        for p in [p for p in on if p.poll() is not None]:
            on.remove(p); assert p.returncode == 0, 'a program stopped with an error'
        time.sleep(.2)
    print('   %.0f s' % (time.time() - t), flush=True)


if stored:
    for n in KEEP: shutil.copy(os.path.join(HERE, 'results', n + '.json'), OUT)
else:
    run('the formulas, checked without any network', (py, SIM('theory.py'), IN('theory.json')))
    run('the step-by-step version (1 layer, 1500 training steps) and the direct-answer versions (%s layers, 6000 training steps)' % ', '.join(map(str, LAYERS)), (py, SIM('direct.py'), IN('steps.json'), 'steps', 1, 0), *[(py, SIM('direct.py'), IN('direct_%d.json' % L), 'direct', L, 0) for L in LAYERS[::-1]])
    run('steps changed by hand, votes, learning from the last answer alone', (py, SIM('touch.py'), IN('touch.json'), IN('steps.pt')), (py, SIM('votes.py'), IN('votes.json'), IN('direct_1.pt')), *[(py, SIM('learn.py'), IN('learn_%s.json' % r.replace(':', '_')), r) for r in ROADS[::-1]])
    L = {}
    for r in ROADS: L.setdefault(r.split(':')[0], []).append(json.load(open(IN('learn_%s.json' % r.replace(':', '_'))))[0]['rounds'])
    json.dump(L, open(IN('learn.json'), 'w'))
run('figures', (py, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT))
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2): subprocess.run(['xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex'], check=True, cwd=OUT, stdout=subprocess.DEVNULL)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
