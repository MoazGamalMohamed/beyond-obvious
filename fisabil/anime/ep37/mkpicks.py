# picks.json for case 37: chosen take per line and the pause before each line
import json,os
import soundfile as sf
H='/home/user/anim/';J=json.load(open(H+'ep37/full.json'));SC=J['scene'];WP=H+'voice/ep37b/w'
tk={}
for k,v in {1: [2, 3, 11, 22, 25, 34, 37, 40, 46, 52, 55, 58, 63, 70, 76, 77, 85, 96, 98, 103, 104, 109, 110, 111, 116, 121, 123, 138], 2: [0, 1, 5, 9, 16, 36, 47, 56, 57, 64, 66, 68, 75, 79, 81, 89, 100, 106, 128, 131, 24], 4: [20, 45, 59, 60, 65, 118], 5: [7, 41, 71, 119], 6: [30, 61], 7: [33, 90, 91, 122]}.items():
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
gap.update({12:2.6,138:.9})
f=float(os.environ.get('F','1')); gap={k:round(v*f,3) if v<1.2 else v for k,v in gap.items()}
json.dump(dict(take={str(k):v for k,v in tk.items() if v},lead=-.16,g=.46,gap={str(k):v for k,v in gap.items()},tail=4.6,mus0=0),open(H+'ep37/picks.json','w'))
def dur(i):
    p=f'{WP}{tk.get(i,0)}/raw_{i:02d}.wav'; return sf.info(p).duration if os.path.exists(p) else print('missing',p) or 2.5
d=sum(dur(l[0]) for l in J['lines']);G=sum(gap.get(l[0],.46) for l in J['lines'])
print('voices',round(d,1),'pauses',round(G,1),'film',round((d+G+5.15)/60,2),'min')
