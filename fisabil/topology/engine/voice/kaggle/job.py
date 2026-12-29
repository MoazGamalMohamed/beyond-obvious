"""job.py JOB.json OUT : starts kernel.py with this job on Kaggle, waits, brings the results to OUT/. Runs on GitHub (secrets KAGGLE_API_TOKEN, KAGGLE_USERNAME, KAGGLE_KEY).
JOB.json = {"name": "l02", "lectures": ["L02"], "takes": 6, "keep": 3, "n": 16, "ids": {"L02": [..]} (optional), "first": 0, "note": "", "mode": "ref",
"list": true (starts nothing: shows which kernels of the account hold a graphics card),
"chain": [job, job, ..] (one kernel after the other in the same run; the results of a finished one can be fetched at once by a second run with "attach"),
"any": true (in a chain: go on even if the lines of this job are not good), "rest": true (in a chain: record only the lines that the jobs before it did not bring with all their takes),
"after": "l02" (optional: waits until the job of that name has ended, and goes on only if its lines are good), "attach": true (optional: starts nothing, only waits for the kernel of this name and brings its results)}"""
import json, os, re, subprocess, sys, time

J = json.load(open(sys.argv[1])); OUT = sys.argv[2]; H = os.path.dirname(os.path.abspath(__file__))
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
end = time.time() + 60 * J.get('wait_min', 330)
state = lambda k: (re.search(r'status\s+"?(?:kernelworkerstatus\.)?([a-z_]+)', run('kernels', 'status', k).lower()) or [0, ''])[1]
ended = lambda w: w in ('complete', 'error') or w.startswith('cancel')


def good(name, T):
    """are the lines of a finished job good enough to go on with the next one?"""
    R = [[int(x) for x in m] for m in re.findall(r'(\d+) lines; best takes: words mark above 2: (\d+) \| narrator below \.84: (\d+)', T)]; n, a, b = (sum(c) for c in zip(*R)) if R else (0, 0, 0); log(name, 'has ended:', n, 'lines,', a, 'with doubtful words,', b, 'away from the narrator')
    return n and a <= .45 * n and b <= .4 * n                                                  # foreign names and spoken case endings are marked too: they are looked at by hand


def kernel(J, out):
    """one job: start its kernel when a place is free, wait, bring the results to out/"""
    J.setdefault('repo', os.environ.get('GITHUB_REPOSITORY', '')); J.setdefault('branch', os.environ.get('GITHUB_REF_NAME', '')); slug = 'topology-voice-' + re.sub('[^a-z0-9]', '', J['name'].lower()); kid = f'{user}/{slug}'; K = f'/tmp/kernel_{slug}'; os.makedirs(K, exist_ok=True)
    open(K + '/kernel.py', 'w').write(open(H + '/kernel.py').read().replace('__JOB__', json.dumps(J)))
    json.dump({'id': kid, 'title': slug.replace('-', ' '), 'code_file': 'kernel.py', 'language': 'python', 'kernel_type': 'script', 'is_private': True, 'enable_gpu': True, 'enable_internet': True, 'machine_shape': 'NvidiaTeslaT4', 'dataset_sources': []}, open(K + '/kernel-metadata.json', 'w'))
    if J.get('after') and not J.get('attach'):                                                    # one job after the other: only one of the two sessions of the account is used
        prev = f"{user}/topology-voice-{J['after']}"; log('waits for', J['after']); t0 = time.time()
        while not ended(state(prev)):
            if time.time() > end - 3600: sys.exit('the job before this one has not ended')
            if not state(prev) and time.time() - t0 > 5400: who(); sys.exit('the job before this one was never started')
            time.sleep(120)
        run('kernels', 'output', prev, '-p', '/tmp/prev')
        if not good(J['after'], open('/tmp/prev/log.txt').read() if os.path.exists('/tmp/prev/log.txt') else ''): sys.exit('the lines of the job before this one are not good enough: look at them first')
    n = 0
    while not J.get('attach'):                                            # at most two sessions at a time in one account, and a weekly number of hours: wait for a free place
        o = run('kernels', 'push', '-p', K, '--accelerator', 'NvidiaTeslaT4'); log(o[-400:])
        if 'successfully pushed' in o.lower() and 'error' not in o.lower(): break
        if n % 15 == 0: who()                                                                     # who holds the places?
        if time.time() > end - 3600: sys.exit('no free place on the graphics cards')
        n += 1; time.sleep(120)
    word = last = ''
    while time.time() < end:
        time.sleep(45); word = state(kid) or word
        if word != last: log('status', word); last = word
        if ended(word): break
    os.makedirs(out, exist_ok=True); log(run('kernels', 'output', kid, '-p', out)[-300:])
    if not os.path.exists(out + '/log.txt'): print('no log came back:', os.listdir(out)); return False
    T = open(out + '/log.txt').read(); print(T[-6000:], flush=True); return good(J['name'], T) and word == 'complete'


def rest(j, done):
    """the lines of a job that no finished job of this chain has brought with all takes; done = folders of their results"""
    import tarfile
    have = {}
    for d in done:
        for l in j['lectures']:
            if os.path.exists(f'{d}/{l}.tar'):
                for i, r in json.load(tarfile.open(f'{d}/{l}.tar').extractfile(f'{l}/marks.json')).items(): have[l, int(i)] = max(have.get((l, int(i)), 0), len(r))
    ids = {}
    for l in j['lectures']:
        text = open(f'{H}/../../../{l}/script.txt', encoding='utf-8').read()
        ids[l] = [int(i) for i in re.findall(r'^(\d+)\|', text, flags=re.M) if have.get((l, int(i)), 0) < j['takes'] and (l not in j.get('ids', {}) or int(i) in j['ids'][l])]
    j['ids'] = ids; j['lectures'] = [l for l in j['lectures'] if ids[l]]; log(j['name'], 'still needs', {l: len(v) for l, v in ids.items()}); return j


def start(J):
    """a session without a graphics card (four processors, at most 12 hours, no weekly limit): only started here; its results are fetched later with "attach"."""
    J.setdefault('repo', os.environ.get('GITHUB_REPOSITORY', '')); J.setdefault('branch', os.environ.get('GITHUB_REF_NAME', '')); J['cpu'] = True; J['sha'] = os.environ.get('GITHUB_SHA', ''); slug = 'topology-voice-' + re.sub('[^a-z0-9]', '', J['name'].lower()); K = f'/tmp/kernel_{slug}'; os.makedirs(K, exist_ok=True)
    open(K + '/kernel.py', 'w').write(open(H + ('/../../draw_kaggle.py' if J.get('draw') else '/kernel.py')).read().replace('__JOB__', json.dumps(J)))
    json.dump({'id': f'{user}/{slug}', 'title': slug.replace('-', ' '), 'code_file': 'kernel.py', 'language': 'python', 'kernel_type': 'script', 'is_private': True, 'enable_gpu': False, 'enable_internet': True, 'dataset_sources': []}, open(K + '/kernel-metadata.json', 'w'))
    log(J['name'], run('kernels', 'push', '-p', K)[-300:])


if 'start' in J:
    who(); [start(j) for j in J['start']]; time.sleep(J.get('look', 60)); who(); os.makedirs(OUT, exist_ok=True); sys.exit(0)
if 'fetch' in J:                                                          # brings the results of sessions that have ended; the others are only named
    for name in J['fetch']:
        kid = f'{user}/topology-voice-{name}'; w = state(kid); log(name, w)
        t0 = time.time()
        while not ended(w) and time.time() - t0 < 60 * J.get('wait', 0): time.sleep(30); w = state(kid) or w
        log(name, w)
        if ended(w): os.makedirs(f'{OUT}/{name}', exist_ok=True); log(run('kernels', 'output', kid, '-p', f'{OUT}/{name}')[-200:]); T = f'{OUT}/{name}/log.txt'; print(open(T).read()[-1500:] if os.path.exists(T) else 'no log', flush=True)
    sys.exit(0)
if 'chain' in J:
    for n, j in enumerate(J['chain']):
        if j.get('rest') and not rest(j, [f"{OUT}/{a['name']}" for a in J['chain'][:n]])['lectures']: continue
        if not kernel(j, f"{OUT}/{j['name']}") and not j.get('any'): sys.exit('stopped after ' + j['name'])
    sys.exit(0)
sys.exit(0 if kernel(J, OUT) else 1)
