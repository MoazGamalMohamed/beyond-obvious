"""detcue.py N : cues of the detective Shorts. (line, word, what) with what: c = chime, h = hit, p = pop, t = ticks, r = rise into a chime, b = funny spring"""
import sys
C={120:"1:0p 1:1h 1:8r 2:3b 3:2p 3:4p 3:9h 4:1p 4:6b 5:2p 5:4h 6:3h 6:7r 7:2c 8:0h 8:4r 9:1c 9:4p 10:2b 11:1c 11:3b 11:5p 12:1c 12:3p",
129:"1:1c 1:3r 2:2b 3:1p 3:6p 3:8p 4:2b 5:0c 5:4h 6:4t 6:7p 7:3p 7:5r 8:0c 8:2p 9:0c 9:5r 10:3p 10:8h 11:1b 12:1c 12:3p",
138:"1:1p 1:3r 1:10p 2:4b 3:4t 3:7p 4:2b 5:1h 5:8r 6:1h 6:5h 7:4p 8:0p 8:6c 8:9c 9:3c 9:6p 10:2c 11:2h 11:7r 12:1c 12:3p",
144:"1:1p 1:3h 1:5r 2:2b 3:2c 3:3p 3:4p 3:9t 4:1h 4:4c 5:2b 6:2c 6:7p 6:10p 7:2b 8:0c 8:2p 8:6p 9:3r 10:1p 10:5t 10:7h 11:3r 11:6p 12:1c 12:3p"}
n=int(sys.argv[1]);b=(n-100)*100;o=['hit(.02,.35)'];F=[(523.3,784,1046.5),(440,659.3,880),(659.3,987.8),(587.3,880,1174.7)];c=0
for l in range(2,13): o.append(f'wh(A({b+l})-.1,.27,{(-1)**l*.35})')
for x in C[n].split():
    l,w=x[:-1].split(':');q=f'w({b+int(l)},{w})';k=x[-1]
    if k in 'cr': o.append((f'put(riser(.5),{q}-.55,.15);' if k=='r' else '')+f'chime({q},{F[c%4]},.12)');c+=1
    else: o.append({'h':f'hit({q}-.05,.38)','p':f'pop({q},.26)','t':f'[tick({q}+.12*k,.14) for k in range(6)]','b':f'put(boing(.28,280),{q},.11)'}[k])
open(f'cue{n}.py','w').write('\n'.join(o))
