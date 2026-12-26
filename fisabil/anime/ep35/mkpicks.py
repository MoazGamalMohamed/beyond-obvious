# picks.json for case 35: chosen take per line and the pause before each line
import json,os
import soundfile as sf
H='/home/user/anim/';J=json.load(open(H+'ep35/full.json'));SC=J['scene'];WP=H+'voice/ep35b/w'
tk={}
for k,v in {1: [2, 11, 14, 16, 17, 26, 41, 43, 45, 47, 56, 62, 70, 75, 76, 79, 80, 82, 89, 90, 92, 95, 101, 108, 125, 128, 33], 2: [0, 3, 5, 6, 8, 10, 25, 30, 32, 37, 51, 60, 63, 67, 71, 73, 74, 77, 78, 84, 86, 96, 97, 102, 104, 109, 115, 129, 7], 3: [1, 21, 111, 118], 4: [9], 7: [48, 66]}.items():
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
gap.update({12:2.6,132:.9})
f=float(os.environ.get('F','1')); gap={k:round(v*f,3) if v<1.2 else v for k,v in gap.items()}
json.dump(dict(take={str(k):v for k,v in tk.items() if v},lead=-.16,g=.46,gap={str(k):v for k,v in gap.items()},tail=4.6,mus0=0),open(H+'ep35/picks.json','w'))
def dur(i):
    p=f'{WP}{tk.get(i,0)}/raw_{i:02d}.wav'; return sf.info(p).duration if os.path.exists(p) else print('missing',p) or 2.5
d=sum(dur(l[0]) for l in J['lines']);G=sum(gap.get(l[0],.46) for l in J['lines'])
print('voices',round(d,1),'pauses',round(G,1),'film',round((d+G+5.15)/60,2),'min')
