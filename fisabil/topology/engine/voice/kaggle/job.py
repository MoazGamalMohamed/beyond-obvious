"""job.py JOB.json OUT : starts kernel.py with this job on Kaggle, waits, brings the results to OUT/. Runs on GitHub (secrets KAGGLE_API_TOKEN, KAGGLE_USERNAME, KAGGLE_KEY).
JOB.json = {"name": "l02", "lectures": ["L02"], "takes": 6, "keep": 3, "n": 16, "ids": {"L02": [..]} (optional), "first": 0, "note": "", "mode": "ref",
"list": true (starts nothing: shows which kernels of the account hold a graphics card),
"after": "l02" (optional: waits until the job of that name has ended, and goes on only if its lines are good), "attach": true (optional: starts nothing, only waits for the kernel of this name and brings its results)}"""
import json, os, re, subprocess, sys, time

J = json.load(open(sys.argv[1])); OUT = sys.argv[2]; J.setdefault('repo', os.environ.get('GITHUB_REPOSITORY', '')); J.setdefault('branch', os.environ.get('GITHUB_REF_NAME', '')); H = os.path.dirname(os.path.abspath(__file__))
user, token, key = (os.environ.get(k, '').strip() for k in ('KAGGLE_USERNAME', 'KAGGLE_API_TOKEN', 'KAGGLE_KEY')); d = os.path.expanduser('~/.kaggle'); os.makedirs(d, exist_ok=True); p = d + ('/access_token' if token else '/kaggle.json')
open(p, 'w').write(token or json.dumps(dict(username=user, key=key))); os.chmod(p, 0o600)
log = lambda *a: print(time.strftime('%H:%M:%SZ', time.gmtime()), *a, flush=True)


def run(*c): r = subprocess.run(['kaggle', *c], capture_output=True, text=True); return (r.stdout + r.stderr).strip().replace(user, '***')


def who():
    """the latest kernels of the account and their states: who holds the two places on the graphics cards"""
    import csv, io
    L = [r for r in csv.reader(io.StringIO(run('kernels', 'list', '--mine', '--sort-by', 'dateRun', '--page-size', '24', '--csv'))) if r and '/' in r[0]]
    for r in L: s = (re.search(r'status\s+"?(?:kernelworkerstatus\.)?([a-z_]+)', run('kernels', 'status', r[0].replace('***', user)).lower()) or [0, '?'])[1]; log('%-12s' % s, r[0].split('/')[1], '| last run', *r[3:4])


if J.get('list'): who(); sys.exit(0)
slug = 'topology-voice-' + re.sub('[^a-z0-9]', '', J['name'].lower()); kid = f'{user}/{slug}'; K = '/tmp/kernel'; os.makedirs(K, exist_ok=True)
open(K + '/kernel.py', 'w').write(open(H + '/kernel.py').read().replace('__JOB__', json.dumps(J)))
json.dump({'id': kid, 'title': slug.replace('-', ' '), 'code_file': 'kernel.py', 'language': 'python', 'kernel_type': 'script', 'is_private': True, 'enable_gpu': True, 'enable_internet': True, 'machine_shape': 'NvidiaTeslaT4', 'dataset_sources': []}, open(K + '/kernel-metadata.json', 'w'))
end = time.time() + 60 * J.get('wait_min', 330)
state = lambda k: (re.search(r'status\s+"?(?:kernelworkerstatus\.)?([a-z_]+)', run('kernels', 'status', k).lower()) or [0, ''])[1]
if J.get('after') and not J.get('attach'):                                                        # one job after the other: only one of the two sessions of the account is used
    prev = f"{user}/topology-voice-{J['after']}"; log('waits for', J['after'])
    while not (state(prev) in ('complete', 'error') or state(prev).startswith('cancel')):
        if time.time() > end - 3600: sys.exit('the job before this one has not ended')
        time.sleep(120)
    run('kernels', 'output', prev, '-p', '/tmp/prev'); T = open('/tmp/prev/log.txt').read() if os.path.exists('/tmp/prev/log.txt') else ''
    R = [[int(x) for x in m] for m in re.findall(r'(\d+) lines; best takes: words mark above 2: (\d+) \| narrator below \.84: (\d+)', T)]; n, a, b = (sum(c) for c in zip(*R)) if R else (0, 0, 0); log(J['after'], 'has ended:', n, 'lines,', a, 'with doubtful words,', b, 'away from the narrator')
    if not n or a > .25 * n or b > .4 * n: sys.exit('the lines of the job before this one are not good enough: look at them first')
while not J.get('attach'):                                                # at most two sessions at a time in one account, and a weekly number of hours: wait for a free place
    o = run('kernels', 'push', '-p', K, '--accelerator', 'NvidiaTeslaT4'); log(o[-400:])
    if 'successfully pushed' in o.lower() and 'error' not in o.lower(): break
    if time.time() > end - 3600: sys.exit('no free place on the graphics cards')
    time.sleep(120)
word = last = ''
while time.time() < end:
    time.sleep(45); word = state(kid) or word
    if word != last: log('status', word); last = word
    if word in ('complete', 'error') or word.startswith('cancel'): break
os.makedirs(OUT, exist_ok=True); log(run('kernels', 'output', kid, '-p', OUT)[-300:])
if os.path.exists(OUT + '/log.txt'): print(open(OUT + '/log.txt').read()[-6000:])
else: print('no log came back:', os.listdir(OUT))
sys.exit(0 if word == 'complete' else 1)
