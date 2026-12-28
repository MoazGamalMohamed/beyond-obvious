"""run_all.py: the whole computer part of Lecture 30 in one run: a library of the Arabic Wikipedia, the law of words, search by words, by vectors and by both, how much one vector carries,
a model that learns to read, a model that learns when to ask, the geometry of four numbers, figures, written notes.
   python run_all.py [OUT]            everything, about an hour and a half on four cores (430 MB of texts are brought once from their sources)
   python run_all.py [OUT] stored     no training: figures and notes from the full results kept in the folder results
   python sim/engine.py FOLDER "QUESTION"     the small Arabic search engine alone, on your own .txt files; it needs nothing but Python
Everything lands in OUT (default: out): law, search, ranks, merge, wall, reader, calls, curve (.json), the figures as PDF and PNG, notes.pdf.
To change the experiment, change the numbers named in CODE_README.md and run this again.
Needs Python 3 with numpy, scipy, torch, matplotlib, pyarrow. The PDF also needs XeLaTeX; without it this last step is skipped."""
import json, os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a != 'stored']; stored = 'stored' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')             # small models: one core for each program, several programs side by side
CORES, WORLDS = 4, 4                                # programs at the same time; independent data sets (seeds) for the model that learns when to ask
SIM = lambda n: os.path.join(HERE, 'sim', n); IN = lambda n: os.path.join(OUT, n); J = lambda n: json.load(open(IN(n + '.json'))); py = sys.executable; KEEP = ('law', 'search', 'ranks', 'merge', 'wall', 'reader', 'calls', 'curve')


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
    DATA = os.path.abspath(os.environ.get('WIKI') or os.path.join(HERE, 'data')); all4 = {v: '4' for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS')}; LIB, VOC, NET = IN('lib.npz'), IN('lib_vocab.json'), IN('search.pt')
    run('the texts: Arabic Wikipedia and the questions of TyDi QA', (py, SIM('get.py'), DATA))
    if not os.path.exists(DATA + '/vectors.npz'):                                                                    # the word vectors of Lecture 17, made again by its three programs
        run('words and their numbers', (py, SIM('words.py'), DATA + '/0.parquet', DATA), env=all4); run('neighbours', (py, SIM('pairs.py'), DATA), env=all4); run('word vectors (Lecture 17)', (py, SIM('vectors.py'), DATA, DATA + '/vectors.npz', '300'), env=all4)
    run('the library and its questions; one vector for many facts; four numbers for all pairs; two readers; when to ask', (py, SIM('library.py'), DATA + '/0.parquet', DATA, LIB), (py, SIM('wall.py'), IN('wall.json')), (py, SIM('curve.py'), IN('curve.json')),
        *[(py, SIM('reader.py'), IN('reader_%d.json' % L), L) for L in (1, 2)], *[(py, SIM('calls.py'), IN('calls_%d.json' % s), s) for s in range(WORLDS)])
    json.dump({**J('reader_1'), **J('reader_2')}, open(IN('reader.json'), 'w')); json.dump(dict(seeds=[J('calls_%d' % s) for s in range(WORLDS)]), open(IN('calls.json'), 'w'))
    run('the law of words', (py, SIM('law.py'), LIB, IN('law.json'))); run('search by words, by vectors, by both', (py, SIM('search.py'), LIB, VOC, DATA + '/vectors.npz', DATA + '/vocab.json', IN('search.json')), env=all4)
    run('every question in the whole library; longer and longer pieces', (py, SIM('ranks.py'), LIB, VOC, NET, DATA, IN('ranks.json')), (py, SIM('merge.py'), LIB, VOC, NET, IN('merge.json')))
run('figures', (py, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT))
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): subprocess.run(['xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex'], check=True, cwd=OUT, stdout=subprocess.DEVNULL)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
