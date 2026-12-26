# picks.json for case 33: chosen take per line and the pause before each line
import json,os
import soundfile as sf
H='/home/user/anim/';J=json.load(open(H+'ep33/full.json'));SC=J['scene'];WP=H+'voice/ep33b/w'
tk={}
for k,v in {1: [4, 11, 16, 17, 20, 21, 23, 24, 29, 34, 37, 40, 45, 50, 52, 54, 58, 62, 66, 70, 76, 80, 87, 93, 95, 104, 106, 107, 117, 122, 126, 133, 137], 2: [0, 13, 14, 33, 35, 36, 42, 57, 67, 69, 72, 79, 84, 96, 99, 109, 119, 125, 131, 132, 136], 3: [53, 75], 4: [73], 5: [60, 64], 10: [], 7: [3, 82]}.items():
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
gap.update({12:2.6,136:.9})
f=float(os.environ.get('F','1')); gap={k:round(v*f,3) if v<1.2 else v for k,v in gap.items()}
json.dump(dict(take={str(k):v for k,v in tk.items() if v},lead=-.16,g=.46,gap={str(k):v for k,v in gap.items()},tail=4.6,mus0=0),open(H+'ep33/picks.json','w'))
def dur(i):
    p=f'{WP}{tk.get(i,0)}/raw_{i:02d}.wav'; return sf.info(p).duration if os.path.exists(p) else print('missing',p) or 2.5
d=sum(dur(l[0]) for l in J['lines']);G=sum(gap.get(l[0],.46) for l in J['lines'])
print('voices',round(d,1),'pauses',round(G,1),'film',round((d+G+5.15)/60,2),'min')
