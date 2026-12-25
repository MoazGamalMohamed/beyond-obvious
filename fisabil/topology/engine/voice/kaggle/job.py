"""job.py JOB.json OUT : starts kernel.py with this job on Kaggle, waits, brings the results to OUT/. Runs on GitHub (secrets KAGGLE_API_TOKEN, KAGGLE_USERNAME, KAGGLE_KEY).
JOB.json = {"name": "l02", "lectures": ["L02"], "takes": 6, "keep": 3, "n": 16, "ids": {"L02": [..]} (optional), "first": 0, "note": "", "mode": "ref"}"""
import json, os, re, subprocess, sys, time

J = json.load(open(sys.argv[1])); OUT = sys.argv[2]; J.setdefault('repo', os.environ.get('GITHUB_REPOSITORY', '')); J.setdefault('branch', os.environ.get('GITHUB_REF_NAME', '')); H = os.path.dirname(os.path.abspath(__file__))
user, token, key = (os.environ.get(k, '').strip() for k in ('KAGGLE_USERNAME', 'KAGGLE_API_TOKEN', 'KAGGLE_KEY')); d = os.path.expanduser('~/.kaggle'); os.makedirs(d, exist_ok=True); p = d + ('/access_token' if token else '/kaggle.json')
open(p, 'w').write(token or json.dumps(dict(username=user, key=key))); os.chmod(p, 0o600)
log = lambda *a: print(time.strftime('%H:%M:%SZ', time.gmtime()), *a, flush=True)


def run(*c): r = subprocess.run(['kaggle', *c], capture_output=True, text=True); return (r.stdout + r.stderr).strip().replace(user, '***')


slug = 'topology-voice-' + re.sub('[^a-z0-9]', '', J['name'].lower()); kid = f'{user}/{slug}'; K = '/tmp/kernel'; os.makedirs(K, exist_ok=True)
open(K + '/kernel.py', 'w').write(open(H + '/kernel.py').read().replace('__JOB__', json.dumps(J)))
json.dump({'id': kid, 'title': slug.replace('-', ' '), 'code_file': 'kernel.py', 'language': 'python', 'kernel_type': 'script', 'is_private': True, 'enable_gpu': True, 'enable_internet': True, 'machine_shape': 'NvidiaTeslaT4', 'dataset_sources': []}, open(K + '/kernel-metadata.json', 'w'))
end = time.time() + 60 * J.get('wait_min', 330)
while True:                                                               # at most two sessions at a time in one account, and a weekly number of hours: wait for a free place
    o = run('kernels', 'push', '-p', K, '--accelerator', 'NvidiaTeslaT4'); log(o[-400:])
    if 'successfully pushed' in o.lower() and 'error' not in o.lower(): break
    if time.time() > end - 3600: sys.exit('no free place on the graphics cards')
    time.sleep(120)
word = last = ''
while time.time() < end:
    time.sleep(45); m = re.search(r'status\s+"?(?:kernelworkerstatus\.)?([a-z_]+)', run('kernels', 'status', kid).lower()); word = m[1] if m else word
    if word != last: log('status', word); last = word
    if word in ('complete', 'error') or word.startswith('cancel'): break
os.makedirs(OUT, exist_ok=True); log(run('kernels', 'output', kid, '-p', OUT)[-300:])
if os.path.exists(OUT + '/log.txt'): print(open(OUT + '/log.txt').read()[-6000:])
else: print('no log came back:', os.listdir(OUT))
sys.exit(0 if word == 'complete' else 1)
