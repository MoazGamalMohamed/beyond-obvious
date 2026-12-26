# picks.json for case 31: chosen take per line and the pause before each line
import json,os
import soundfile as sf
H='/home/user/anim/';J=json.load(open(H+'ep31/full.json'));SC=J['scene'];WP=H+'voice/ep31b/w'
tk={}
for k,v in {1: [6, 9, 11, 13, 23, 51, 53, 69, 76, 99, 102, 104, 108, 111, 121, 125, 127, 144, 65], 2: [19, 35, 41, 55, 56, 58, 67, 68, 70, 74, 82, 91, 96, 105, 119, 129, 133, 136, 138, 140], 3: [15, 120, 124], 4: [77, 115], 6: [21, 30, 31, 34, 45, 90, 92, 116, 135], 7: [27, 38, 52, 114], 8: [4, 39, 62]}.items():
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
gap.update({12:2.6,140:.9})
f=float(os.environ.get('F','1')); gap={k:round(v*f,3) if v<1.2 else v for k,v in gap.items()}
json.dump(dict(take={str(k):v for k,v in tk.items() if v},lead=-.16,g=.46,gap={str(k):v for k,v in gap.items()},tail=4.6,mus0=0),open(H+'ep31/picks.json','w'))
def dur(i):
    p=f'{WP}{tk.get(i,0)}/raw_{i:02d}.wav'; return sf.info(p).duration if os.path.exists(p) else print('missing',p) or 2.5
d=sum(dur(l[0]) for l in J['lines']);G=sum(gap.get(l[0],.46) for l in J['lines'])
print('voices',round(d,1),'pauses',round(G,1),'film',round((d+G+5.15)/60,2),'min')
