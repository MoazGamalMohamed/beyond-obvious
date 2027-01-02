python3 -c "
import json,glob
r={}
for f in sorted(glob.glob('taa?.json')): r.update(json.load(open(f)))
json.dump(r,open('taa.json','w'))
print('LOST:',[(k.split('/')[-1],[w for w in v['in'] if w[2]<0]) for k,v in r.items() if any(w[2]<0 for w in v['in'])])"
$P $V/choose.py $X picks.json $PWD/m ta=$PWD/taa.json $@ && $P $E/lines.py full.json picks.json lines && HEAD=.45 python3 $E/tl.py full.json tl.json lines/lines.json
