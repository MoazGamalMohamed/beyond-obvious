# fv.py 120 : guessed clock of a detective Short in the other engine's format
import json,sys
n=sys.argv[1];a=json.load(open(f'tl{n}.json'));json.dump(dict(end=a['dur'],lines=[dict(i=int(i),who=l['who'],show=l['show'],t0=l['s'],t1=l['e'],words=l['w']) for i,l in a['lines'].items()],env={},vis={}),open(f'/home/user/anim/tlv{n}f.json','w'),ensure_ascii=False)
