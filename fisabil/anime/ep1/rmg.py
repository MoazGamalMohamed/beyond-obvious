# rmg.py SEGDIR epN/tl.json "lines" : deletes the drawn groups that show these lines (they are hard links to the cut film), so render3.js draws them again
import sys,json,os,re
d,t,L=sys.argv[1:4];T={l['i']:l for l in json.load(open(t))['lines']};g=sorted(int(x) for x in re.findall(r'g_(\d+)\.mp4',open(d+'/list.txt').read()));E=g[1:]+[10**9];n=[]
for i in map(int,L.split()):
    for a,b in zip(g,E):
        if T[i]['t0']*24<b-2 and T[i]['t1']*24>a+2:
            f=f'{d}/g_{a:05d}.mp4'
            if os.path.exists(f): os.remove(f)
            if a not in n: n.append(a)
print('to draw',n)
