# picks.json for case 11: chosen take per line and the pause before each line
import json,os
import soundfile as sf
H='/home/user/anim/';J=json.load(open(H+'ep11/full.json'));SC=J['scene'];WP=H+'voice/ep11b/w'
tk={}
for k,v in {1: [6, 8, 10, 14, 18, 23, 32, 35, 39, 43, 44, 47, 49, 52, 55, 56, 61, 64, 67, 71, 72, 73, 74, 82, 85, 87, 88, 96, 101, 106, 109, 110, 119, 121, 122, 125, 141, 143], 2: [15, 16, 38, 77, 78, 93, 95, 100, 108, 114, 116, 127, 146], 4: [29, 30, 103], 3: [41, 59, 136]}.items():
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
gap.update({14:2.6,141:.9})
f=float(os.environ.get('F','1')); gap={k:round(v*f,3) if v<1.2 else v for k,v in gap.items()}
json.dump(dict(take={str(k):v for k,v in tk.items() if v},lead=.55,g=.46,gap={str(k):v for k,v in gap.items()},tail=4.6,mus0=0),open(H+'ep11/picks.json','w'))
def dur(i):
    p=f'{WP}{tk.get(i,0)}/raw_{i:02d}.wav'; return sf.info(p).duration if os.path.exists(p) else print('missing',p) or 2.5
d=sum(dur(l[0]) for l in J['lines']);G=sum(gap.get(l[0],.46) for l in J['lines'])
print('voices',round(d,1),'pauses',round(G,1),'film',round((d+G+5.15)/60,2),'min')
