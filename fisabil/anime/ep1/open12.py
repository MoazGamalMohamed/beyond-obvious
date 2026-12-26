# open12.py N : everything the strict check says about the chosen takes of lines 0-11 (the teaser), also mild things
import ast,subprocess,sys,re
n=sys.argv[1];d=ast.literal_eval(open(f'/tmp/ch{n}.txt').read().strip().splitlines()[-1])
for k,v in d.items():
    w=[l for l in v if l<12]
    if not w: continue
    for x in subprocess.run(['python3','/tmp/strict.py',n,str(k)],capture_output=True,text=True).stdout.split('\n'):
        m=re.match(r'(-?[\d.]+) \| (\d+) ',x)
        if m and int(m[2]) in w: print('t',k,x[:230])
