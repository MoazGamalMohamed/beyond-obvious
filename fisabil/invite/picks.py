import json,os
b={}
for d in('best0','best1','best2'):
    f=d+'/best.json'
    if os.path.exists(f): b.update(json.load(open(f)))
# lines whose words changed after best0/best1 only count from best2
if not os.path.exists('best2/best.json'): [b.pop(k,None) for k in('105','112')]
else:
    o=json.load(open('best1/best.json'));n=json.load(open('best2/best.json'));b['210']=o['210']
json.dump({k:v[0] for k,v in b.items() if k[0]=='1'},open('p1.json','w'));json.dump({k:v[0] for k,v in b.items() if k[0]=='2'},open('p2.json','w'));print({k:(os.path.basename(v[0]),v[1]) for k,v in b.items() if v[1]>.6})
