"""pauses.py LINES_DIR : the silence at every punctuation mark inside the lines (from the word times of lines.py), and long silences where the text has none"""
import json, re, sys
L=json.load(open(sys.argv[1]+'/lines.json')); T={int(l.split('|')[0]):l.strip().split('|',2)[2] for l in open('Q01/script.txt',encoding='utf-8') if re.match(r'\d+\|',l)}
full=[];rows=[]
for i,r in L.items():
    S=T[int(i)]
    if S.startswith('en:'): continue
    W=S.split(); w=r['w']
    if len(W)!=len(w): print('words differ',i,len(W),len(w)); continue
    for k in range(len(W)-1):
        g=w[k+1][0]-w[k][1]; m=re.search(r'[،.:؟!؛]$',W[k])
        if m: rows.append((m[0],g,i,W[k],W[k+1]))
        elif g>.30: print('silence without a mark: %s %.2f %s | %s'%(i,g,W[k],W[k+1]))
import collections
for c in '.؟!:،؛':
    g=sorted(x[1] for x in rows if x[0]==c)
    if g: print(c,len(g),'median %.2f'%g[len(g)//2],'min %.2f'%g[0])
print('short pauses after a full stop, question, colon:')
for c,g,i,a,b in sorted(rows,key=lambda x:x[1]):
    if c in '.؟!:' and g<.22: print('  %.2f %s %s | %s'%(g,i,a,b))
