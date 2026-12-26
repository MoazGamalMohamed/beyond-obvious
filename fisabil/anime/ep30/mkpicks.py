# picks.json for case 30: chosen take per line and the pause before each line
import json,os
import soundfile as sf
H='/home/user/anim/';J=json.load(open(H+'ep30/full.json'));SC=J['scene'];WP=H+'voice/ep30b/w'
tk={}
for k,v in {1: [0, 4, 13, 17, 23, 24, 35, 47, 49, 50, 51, 73, 74, 76, 83, 85, 94, 103, 104, 111, 112, 114, 117, 140, 141, 144, 145, 149], 2: [1, 11, 12, 15, 18, 19, 28, 32, 44, 55, 71, 77, 79, 89, 96, 98, 100, 101, 102, 108, 110, 115, 139, 142], 3: [33, 118, 122], 5: [21, 34, 87]}.items():
    for i in v: tk[i]=k
gap={};prev=None
for l in [J['lines'][q] for q in J['order']]:
    i=l[0];w=l[1]
    if prev is not None:
        g=.46
        if SC[i]!=SC[prev[0]]: g=.72
        elif w!=prev[1]: g=.54 if w=='T' or prev[1]=='T' else .5
        if prev[3].endswith('؟'): g+=.06
        gap[i]=g
    prev=l
gap.update({12:2.6,145:.9})
f=float(os.environ.get('F','1')); gap={k:round(v*f,3) if v<1.2 else v for k,v in gap.items()}
json.dump(dict(take={str(k):v for k,v in tk.items() if v},lead=-.16,g=.46,gap={str(k):v for k,v in gap.items()},tail=4.6,mus0=0),open(H+'ep30/picks.json','w'))
def dur(i):
    p=f'{WP}{tk.get(i,0)}/raw_{i:02d}.wav'; return sf.info(p).duration if os.path.exists(p) else print('missing',p) or 2.5
d=sum(dur(l[0]) for l in J['lines']);G=sum(gap.get(l[0],.46) for l in J['lines'])
print('voices',round(d,1),'pauses',round(G,1),'film',round((d+G+5.15)/60,2),'min')
