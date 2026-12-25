exec(open('/tmp/w/sim/letters.py').read().split('O={}')[0]); O={}
C='Cairo%5Bslnt,wght%5D.ttf'
for k,t,h in (('title','من لمس الشمس؟',2.3),('kan2','كان مستحيلًا',3.)): O[k]=dump(norm(word(t,C,1000),h))
json.dump(O,open('/tmp/w/r11/letters2.json','w')); print({k:len(v) for k,v in O.items()})
