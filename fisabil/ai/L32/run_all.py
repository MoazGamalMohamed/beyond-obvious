"""run_all.py: the whole computer part of Lecture 32 in one run: the limit of memory bandwidth on this computer, the weights rounded to few bits,
a small model trained on the probabilities of a large one, a mixture of experts, a draft checked by the big model, figures, written notes.
   python run_all.py [OUT]            everything with the trained models kept in results/models (about an hour and a half on four cores)
   python run_all.py [OUT] models     the eight models themselves first, with the training of Lectures 24 and 27 (about two days on four cores), then everything
   python run_all.py [OUT] stored     no computing: figures and notes from the results kept in results/
Everything lands in OUT (default: out): roof, bits, teach, experts, draft (.json), the figures as PDF and PNG, notes.pdf.
The letters (Arabic Wikipedia, 1 November 2023, first file, CC BY-SA) are brought once and turned into 38 signs by sim/text.py; LETTERS=folder uses a copy that is there.
Needs Python 3 with numpy, scipy, torch, matplotlib, pyarrow. The PDF also needs XeLaTeX; without it this last step is skipped."""
import json, os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a not in ('stored', 'models')]; stored, models = 'stored' in sys.argv, 'models' in sys.argv
OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True); SIM = lambda n: os.path.join(HERE, 'sim', n); IN = lambda n: os.path.join(OUT, n); py = sys.executable
KEEP = ('roof', 'bits', 'teach', 'experts', 'draft')
TRAIN = {'small': (2, 64, 4, 16000), 'mid': (4, 128, 4, 16000), 'big': (6, 256, 8, 16000), 'c1e14_L2d64': (2, 64, 2, 32013), 'c3e14_L3d96': (3, 96, 3, 31420),
         'c1e15_L4d128': (4, 128, 4, 46232), 'c1e15_L4d192': (4, 192, 6, 21304), 'c3e15_L6d320': (6, 320, 10, 15859)}          # layers, length of a vector, heads, steps: as in Lectures 24 and 27


def run(title, *cmd, threads=4):
    t = time.time(); print('\n== ' + title, flush=True); env = {**os.environ, **{v: str(threads) for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS')}}
    subprocess.run([str(c) for c in cmd], cwd=HERE + '/sim', env=env, check=True); print('   %.0f s' % (time.time() - t), flush=True)


if stored:
    for n in KEEP: shutil.copy(os.path.join(HERE, 'results', n + '.json'), OUT)
else:
    D = os.environ.get('LETTERS') or os.path.join(HERE, 'data'); Z = os.path.join(D, 'letters.npy')
    if not os.path.exists(Z): run('the letters of Arabic Wikipedia', py, SIM('get.py'), D); run('38 signs', py, SIM('text.py'), os.path.join(D, '0.parquet'), D)
    if models:
        M = IN('models'); os.makedirs(M, exist_ok=True); os.environ['MODELS'] = M
        for name, (L, d, h, steps) in TRAIN.items(): run('training ' + name, py, SIM('train.py'), Z, os.path.join(M, name + '.pt'), L, d, h, 128, steps, '1e-3', 32, 0)
    run('the limit of memory bandwidth (needs a quiet computer)', py, SIM('roof.py'), IN('roof.json'))
    run('weights rounded to few bits', py, SIM('bits.py'), Z, IN('bits.json'))
    run('a draft checked by the big model', py, SIM('draft.py'), Z, IN('draft.json'))
    run('a teacher and a student', py, SIM('teach.py'), Z, IN('teach.json'))
    run('a mixture of experts', py, SIM('experts.py'), Z, IN('experts.json'))
run('figures', py, os.path.join(HERE, 'notes', 'figs.py'), OUT, OUT, threads=1)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2, 3): subprocess.run(['xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex'], check=True, cwd=OUT, stdout=subprocess.DEVNULL)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
