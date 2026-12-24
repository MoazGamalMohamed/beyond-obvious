# picks.json for case 12: chosen take per line and the pause before each line
import json,os
import soundfile as sf
H='/home/user/anim/';J=json.load(open(H+'ep12/full.json'));SC=J['scene'];WP=H+'voice/ep12b/w'
tk={}
for k,v in {2: [4, 5, 20, 27, 46, 47, 60, 65, 76, 89, 92, 97, 115, 121, 122, 129, 140], 1: [6, 19, 21, 34, 35, 40, 43, 63, 67, 69, 73, 78, 82, 83, 84, 91, 110, 114, 123, 124, 126, 136, 137, 139, 141], 3: [13, 31, 50, 61, 98], 5: [15, 44, 68, 71, 79, 80, 95, 109, 127, 133], 4: [25, 49, 66, 87, 102, 105, 112, 118, 132, 135]}.items():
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
gap.update({13:2.6})
f=float(os.environ.get('F','1')); gap={k:round(v*f,3) if v<1.2 else v for k,v in gap.items()}
json.dump(dict(take={str(k):v for k,v in tk.items() if v},lead=.55,g=.46,gap={str(k):v for k,v in gap.items()},tail=4.6,mus0=0),open(H+'ep12/picks.json','w'))
def dur(i):
    p=f'{WP}{tk.get(i,0)}/raw_{i:02d}.wav'; return sf.info(p).duration if os.path.exists(p) else print('missing',p) or 2.5
d=sum(dur(l[0]) for l in J['lines']);G=sum(gap.get(l[0],.46) for l in J['lines'])
print('voices',round(d,1),'pauses',round(G,1),'film',round((d+G+5.15)/60,2),'min')
