import re,sys
t=open(sys.argv[1]).read();n=0
for l in t.split('\n'):
    if l[:3] in('B |','Z |'):
        n+=1;x=l.split('|')[1].strip()
        f=[]
        if 'ةُ' in x:f.append('ta-damma')
        if re.search('[\u064b\u064c\u064d]',x):f.append('tanween')
        if re.match('ا[^ًُِْ]?ل|ٱ',x) or re.match('ال',x):f.append('starts al')
        if 'مِنَ ال' in x:f.append('mina al')
        if len(x.split())<2:f.append('short')
        for b in('طالبان','عبقر','اللغز','ضوء','ثالثا'):
            if b in re.sub('[\u064b-\u0652]','',x):f.append(b)
        if f:print(n,x,f)
print(n)
