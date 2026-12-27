"""queue.py JOB.json SHARD OUT : one free computer of GitHub records its share of several lectures, one lecture after the other, with record.py.
JOB.json = {"queue": [{"lecture": "L13"}, {"lecture": "L04", "ids": [..], "first": 20}, ..], "takes": 6, "keep": 3, "shards": 6, "n": 8, "half": true}
Every item of the queue takes the common settings and may change them. The results of a lecture go to OUT/LNN as soon as it is done
(OUT/TAG with "tag": "L04a", so one lecture can be cut into parts that are kept one by one),
so a computer stopped by the time limit keeps the lectures it finished. A job without "queue" goes to record.py unchanged.
   python queue.py JOB.json part N OUT   with JOB.json = {"parts": [items as above], "machines": 6, "takes": 6, ...}: only part N, on one computer
   python queue.py merge IN OUT        puts the shares of every lecture together in OUT/LNN (or in OUT, for a job without a queue)"""
import glob, json, os, shutil, subprocess, sys

D = os.path.dirname(os.path.abspath(__file__)); PY = sys.executable

if sys.argv[1] == 'merge':
    src, out = sys.argv[2:4]; lect = sorted({os.path.basename(os.path.dirname(m)) for m in glob.glob(src + '/*/*/marks.json')})
    if not lect: sys.exit(subprocess.call([PY, D + '/record.py', 'merge', src, out]))
    for L in lect:                                                           # IN/share-k/LNN/ -> a folder per share, then record.py merge
        tmp = f'/tmp/queue_{L}'; shutil.rmtree(tmp, ignore_errors=True)
        for m in glob.glob(f'{src}/*/{L}/marks.json'): shutil.copytree(os.path.dirname(m), f'{tmp}/{os.path.basename(os.path.dirname(os.path.dirname(m)))}')
        print('==', L, flush=True); subprocess.call([PY, D + '/record.py', 'merge', tmp, f'{out}/{L}'])
    sys.exit()

J = json.load(open(sys.argv[1]))
if sys.argv[2] == 'part':                                                    # JOB.json part N OUT: one part of J["parts"] on one computer (the workflow gives each part its own job, at most J["machines"] at once)
    item = J['parts'][int(sys.argv[3])]; OUT = os.path.abspath(sys.argv[4]); J = {'queue': [item], **{a: b for a, b in J.items() if a not in ('parts', 'machines')}, 'shards': 1}; k = '0'
else: k, OUT = sys.argv[2], os.path.abspath(sys.argv[3])
if 'queue' not in J: sys.exit(subprocess.call([PY, D + '/record.py', sys.argv[1], k, OUT]))
W = os.environ.get('RUNNER_TEMP', '/tmp') + '/w'; os.makedirs(W, exist_ok=True)
for item in J['queue']:
    j = {**{a: b for a, b in J.items() if a != 'queue'}, **item}; f = f'{W}/job_{item.get("tag", item["lecture"])}.json'; json.dump(j, open(f, 'w'))
    if j.get('ids') and len(j['ids']) <= int(k): print('== no line of', item.get('tag', item['lecture']), 'in share', k, flush=True); continue
    for d in ('takes', 'heard', 'emc'): shutil.rmtree(f'{W}/{d}', ignore_errors=True)        # record.py keeps its takes here: start each lecture clean
    tag = item.get('tag', item['lecture']); print('== lecture', tag, flush=True); r = subprocess.call([PY, D + '/record.py', f, k, f'{OUT}/{tag}']); print('== done', tag, r, flush=True)
