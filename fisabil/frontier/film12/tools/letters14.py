exec(open('/tmp/w/sim/letters.py').read().split('O={}')[0]); O={}
C='Cairo%5Bslnt,wght%5D.ttf'
for k,t,h in (('title','نجم في حبة',2.6),('kan2','كان مستحيلًا',3.),('imp','مستحيل',2.4)): O[k]=dump(norm(word(t,C,1000),h))
json.dump(O,open('/tmp/w/r14/letters2.json','w')); print({k:len(v) for k,v in O.items()})
O['hat']=json.load(open('/tmp/w/sim/hat.json')); json.dump(O,open('/tmp/w/r14/letters2.json','w'))   # the tiling for the last scene (hat.py)
