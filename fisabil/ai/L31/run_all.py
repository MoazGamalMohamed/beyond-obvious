"""run_all.py: the whole computer part of Lecture 31 in one run: ink that comes back, one step back counted, two pictures and the moment of choice, the cloud of the digits, a network that reads in noise,
a diffusion model, its six questions, the optimal estimate that copies, the two halves of the writers, figures, written notes.
   python run_all.py [OUT]            everything, about four hours on four cores (the pictures of digits are downloaded once from their source)
   python run_all.py [OUT] short      the same without the ten networks of the two halves: about an hour
   python run_all.py [OUT] stored     no training: figures and notes from the full results kept in the folder results
Everything lands in OUT (default: out): ink, step, cloud, reader, draw, see, new, decide, wish, bayes, fool, exact, halves (.json), draw.pt and reader.pt (the trained networks), the figures as PDF and PNG, notes.pdf.
To change the experiment, change the numbers named in CODE_README.md and run this again.
Needs Python 3 with numpy, torch, matplotlib, pillow. The PDF also needs XeLaTeX; without it this last step is skipped."""
import os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a not in ('stored', 'short')]; stored, short = 'stored' in sys.argv, 'short' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
CORES, SIZES, STEPS = 4, (10, 100, 1000, 10000, 30000), 6000                                   # programs at the same time; training pictures and training steps of the two halves
SIM = lambda n: os.path.join(HERE, 'sim', n); IN = lambda n: os.path.join(OUT, n); py = sys.executable; KEEP = ('ink', 'step', 'cloud', 'reader', 'draw', 'see', 'new', 'decide', 'wish', 'bayes', 'fool', 'exact', 'halves')


def run(title, *jobs, threads=1):
    """jobs = [(script, arguments ...), ...]: run them, at most CORES at the same time, each with this number of threads"""
    t = time.time(); print('\n== ' + title, flush=True); left, on = list(jobs), []; env = {**os.environ, **{v: str(threads) for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS')}}
    while left or on:
        while left and len(on) * threads < CORES: on.append(subprocess.Popen([str(c) for c in left.pop(0)], cwd=HERE + '/sim', env=env))
        for p in [p for p in on if p.poll() is not None]:
            on.remove(p); assert p.returncode == 0, 'a program stopped with an error'
        time.sleep(.2)
    print('   %.0f s' % (time.time() - t), flush=True)


if stored:
    for n in KEEP: shutil.copy(os.path.join(HERE, 'results', n + '.json'), OUT)
else:
    DATA = os.environ.get('MADBASE') or os.path.join(HERE, 'data'); DRAW, READ, H = IN('draw.pt'), IN('reader.pt'), IN('halves')
    if not os.path.exists(os.path.join(DATA, 'train.npz')): run('pictures of handwritten digits', (py, SIM('get.py'), DATA))
    run('no network yet: ink, one step back, the cloud', (py, SIM('ink.py'), IN('ink.json')), (py, SIM('step.py'), IN('step.json')), (py, SIM('cloud.py'), DATA, IN('cloud.json')))
    run('a network that reads in noise', (py, SIM('reader.py'), DATA, READ, IN('reader.json')), threads=4); run('the diffusion model', (py, SIM('draw.py'), DATA, DRAW, IN('draw.json')), threads=4)
    run('its questions, and the optimal estimate', *[(py, SIM('roads.py'), w, DRAW, READ, DATA, IN(w + '.json')) for w in ('decide', 'wish', 'new', 'see', 'bayes', 'fool')], (py, SIM('exact.py'), DRAW, DATA, IN('exact.json')))
    if short: shutil.copy(os.path.join(HERE, 'results', 'halves.json'), OUT)
    else:
        os.makedirs(H, exist_ok=True); run('two halves of the writers', *[(py, SIM('halves.py'), 'train', DATA, H, N, half, STEPS) for N in SIZES[::-1] for half in (0, 1)]); run('do they draw the same?', (py, SIM('halves.py'), 'compare', DATA, H, IN('halves.json')), threads=4)
run('figures', (py, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT))
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): subprocess.run(['xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex'], check=True, cwd=OUT, stdout=subprocess.DEVNULL)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
