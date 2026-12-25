exec(open('/tmp/w/sim/letters.py').read().split('O={}')[0]); O={}
C='Cairo%5Bslnt,wght%5D.ttf'
for k,t,h in (('title','حرف واحد',2.6),('kan2','كان مستحيلًا',3.),('akmil','أكمل',2.4),('ahmil','أهمل',2.4),('g0','أ',1.),('g1','ث',.8),('g2','غ',1.),('g3','س',.8),('bad','هـ',.9)): O[k]=dump(norm(word(t,C,1000),h))
json.dump(O,open('/tmp/w/r13/letters2.json','w')); print({k:len(v) for k,v in O.items()})
