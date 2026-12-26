# picks.json for case 32: chosen take per line and the pause before each line
import json,os
import soundfile as sf
H='/home/user/anim/';J=json.load(open(H+'ep32/full.json'));SC=J['scene'];WP=H+'voice/ep32b/w'
tk={}
for k,v in {1: [1, 4, 11, 14, 15, 19, 20, 33, 35, 41, 44, 47, 53, 67, 74, 77, 91, 94, 102, 103, 106, 108, 118, 124, 128, 130, 134, 135, 138], 2: [0, 6, 7, 17, 23, 25, 52, 54, 79, 86, 93, 97, 100, 112, 117, 125, 126, 131, 132], 4: [55, 107], 5: [49, 65, 105, 127, 141]}.items():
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
gap.update({12:2.6,137:.9})
f=float(os.environ.get('F','1')); gap={k:round(v*f,3) if v<1.2 else v for k,v in gap.items()}
json.dump(dict(take={str(k):v for k,v in tk.items() if v},lead=-.16,g=.46,gap={str(k):v for k,v in gap.items()},tail=4.6,mus0=0),open(H+'ep32/picks.json','w'))
def dur(i):
    p=f'{WP}{tk.get(i,0)}/raw_{i:02d}.wav'; return sf.info(p).duration if os.path.exists(p) else print('missing',p) or 2.5
d=sum(dur(l[0]) for l in J['lines']);G=sum(gap.get(l[0],.46) for l in J['lines'])
print('voices',round(d,1),'pauses',round(G,1),'film',round((d+G+5.15)/60,2),'min')
