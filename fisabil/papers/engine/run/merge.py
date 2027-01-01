import json,sys,shutil,subprocess,os
e=sys.argv[1]; a,b=f'tmp{e}',f'tmp{e}x'; A=json.load(open(a+'/lines/lines.json')); N=json.load(open(b+'/lines/lines.json')); ids=[str(l[0]) for l in json.load(open(b+'/full.json'))['lines']]
assert all(i in N for i in ids),[i for i in ids if i not in N]
for i in ids: A[i]=N[i]; shutil.copy(f'{b}/lines/{i}.wav',f'{a}/lines/{i}.wav')
json.dump(A,open(a+'/lines/lines.json','w'),ensure_ascii=False)
print(subprocess.run(['python3','fisabil/papers/engine/tl.py',a+'/full.json',a+'/tl.json',a+'/lines/lines.json'],env=dict(os.environ,HEAD='.45'),capture_output=True,text=True).stdout[-60:])
