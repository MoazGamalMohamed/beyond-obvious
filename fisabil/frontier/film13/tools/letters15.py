exec(open('/tmp/w/sim/letters.py').read().split('O={}')[0]); O={}
C='Cairo%5Bslnt,wght%5D.ttf'
for k,t,h in (('title','الشكل الذي لا يتكرر',2.6),('kan2','كان مستحيلًا',3.),('imp','مستحيل',2.4)): O[k]=dump(norm(word(t,C,1000),h))
H=json.load(open('/tmp/w/sim/hat2.json')); T=H['turtle']; H['tc']=[round((min(p[i] for p in T)+max(p[i] for p in T))/2,4) for i in (0,1)]; O['hat']=H
json.dump(O,open('/tmp/w/r15/letters2.json','w')); print({k:len(v) for k,v in O.items()}, H['tc'], T)
