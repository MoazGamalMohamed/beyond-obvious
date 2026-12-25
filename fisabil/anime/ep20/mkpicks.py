# picks.json for case 20: chosen take per line and the pause before each line
import json,os
import soundfile as sf
H='/home/user/anim/';J=json.load(open(H+'ep20/full.json'));SC=J['scene'];WP=H+'voice/ep20b/w'
tk={}
for k,v in {1: [11, 47, 48, 50, 54, 69, 73, 78, 80, 81, 88, 96, 102, 103, 106, 110, 122, 140], 2: [4, 8, 9, 15, 16, 24, 32, 41, 42, 55, 63, 72, 90, 98, 99, 100, 114, 116, 125, 127, 130, 142, 144, 147], 4: [14, 44, 46, 59, 107, 109, 113, 143], 5: [10, 27, 65, 121], 7: [37], 6: [1, 19, 39, 49, 58, 128]}.items():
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
gap.update({12:2.6,144:.9})
f=float(os.environ.get('F','1')); gap={k:round(v*f,3) if v<1.2 else v for k,v in gap.items()}
json.dump(dict(take={str(k):v for k,v in tk.items() if v},lead=.55,g=.46,gap={str(k):v for k,v in gap.items()},tail=4.6,mus0=0),open(H+'ep20/picks.json','w'))
def dur(i):
    p=f'{WP}{tk.get(i,0)}/raw_{i:02d}.wav'; return sf.info(p).duration if os.path.exists(p) else print('missing',p) or 2.5
d=sum(dur(l[0]) for l in J['lines']);G=sum(gap.get(l[0],.46) for l in J['lines'])
print('voices',round(d,1),'pauses',round(G,1),'film',round((d+G+5.15)/60,2),'min')
