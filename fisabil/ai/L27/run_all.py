"""run_all.py: the whole computer part of Lecture 27 in one run: the 22 trainings, the two independent analyses of how the best size grows with compute, the checks, figures, written notes.
   python run_all.py [OUT]             analysis from the 22 training logs kept in results/runs (a few minutes on four cores)
   python run_all.py [OUT] full        first the 22 trainings themselves, one after another (about a day on four cores; a finished training is kept
                                      in OUT/runs and skipped if the run is started again), then the same analysis on them
Everything lands in OUT (default: out): fit.json, law.json, sim.json, the figures as PDF and PNG, notes.pdf.
The trainings can also go to GitHub, one computer each: python sim/jobs.py writes fisabil/ai/sim_job.json for the ai_sim workflow.
To change the experiment (shapes, budgets, learning rate, warm-up), change the numbers named in CODE_README.md and run this again with full.
Needs Python 3 with numpy, scipy, torch, matplotlib (full also pyarrow and the internet once, for the Wikipedia file). The PDF also needs XeLaTeX."""
import json, os, shutil, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); args = [a for a in sys.argv[1:] if a != 'full']; full = 'full' in sys.argv; OUT = os.path.abspath(args[0] if args else 'out'); os.makedirs(OUT, exist_ok=True)
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '4')
NBOOT = 200                                         # bootstrap redraws of the surface fit (sim/law.py)


def run(title, *cmd, cwd=None):
    t = time.time(); print('\n== ' + title, flush=True); subprocess.run([str(c) for c in cmd], check=True, cwd=cwd); print('   %.0f s' % (time.time() - t), flush=True)


SIM = lambda n: os.path.join(HERE, 'sim', n); IN = lambda n: os.path.join(OUT, n); py = sys.executable
if full:
    RUNS, DATA = IN('runs'), IN('data'); os.makedirs(RUNS, exist_ok=True)
    run('the text: Arabic Wikipedia as one line of 38 signs', py, SIM('get.py'), DATA, cwd=HERE + '/sim')
    if not os.path.exists(os.path.join(DATA, 'letters.npy')): run('letters', py, SIM('text.py'), os.path.join(DATA, '0.parquet'), DATA, cwd=HERE + '/sim')
    run('the list of trainings', py, SIM('jobs.py'), IN('jobs.json'), cwd=HERE + '/sim')
    for j in json.load(open(IN('jobs.json')))['jobs']:
        L, d, h, T, steps, B = j['shape']; log = os.path.join(RUNS, j['name'] + '.json')
        if os.path.exists(log) and json.load(open(log))['log'][-1]['step'] == steps: print('kept:', j['name']); continue
        run('training ' + j['name'], py, SIM('train.py'), os.path.join(DATA, 'letters.npy'), os.path.join(RUNS, j['name'] + '.pt'), L, d, h, T, steps, 1e-3, B, 0, cwd=HERE + '/sim')
else:
    RUNS = os.path.join(HERE, 'results', 'runs')
run('approach 2: a parabola for every budget, its vertex, the power law', py, SIM('fit.py'), RUNS, IN('fit.json'), cwd=HERE + '/sim')
run('approach 3: one surface through all trainings; counting the operations; the abilities', py, SIM('law.py'), IN('fit.json'), RUNS, IN('law.json'), NBOOT, cwd=HERE + '/sim')
run('what the boards and the notes need, with the checks', py, SIM('pack.py'), OUT, IN('sim.json'), cwd=HERE + '/sim')
run('figures', py, os.path.join(HERE, 'notes', 'figs.py'), IN('sim.json'), OUT)
if shutil.which('xelatex'):
    shutil.copy(os.path.join(HERE, 'notes', 'notes.tex'), OUT)
    if os.path.isdir(os.path.join(HERE, 'notes', 'fonts')): shutil.copytree(os.path.join(HERE, 'notes', 'fonts'), OUT + '/fonts', dirs_exist_ok=True)
    for k in (1, 2): run('written notes, pass %d' % k, 'xelatex', '-interaction=batchmode', '-halt-on-error', 'notes.tex', cwd=OUT)
    print('\nnotes:', OUT + '/notes.pdf')
else: print('\nXeLaTeX not found: figures are ready in', OUT)
