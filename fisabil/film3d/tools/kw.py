import re,html,sys
K=dict(vents='1977|degrees|chemosyn',mapped='percent|%',deep='feet|meters',blackhole='spaghett|event horizon',mars='thin|temperature|gravity',marsrad='radiation|gravity',chicx2='million years|kilomet|75%|tsunami',everest='death zone|8848|oxygen',anesth='1846|scientists|how',tambora='1815|deaths|killed',tambora2='1816|summer|killed|people',carr='1859|telegraph|fire',octo='hearts|neurons|brain',jelly='immortal|polyp|cell',penguin='days|−|minus|huddle',iss='orbits|17,500|sunrise|16 ',chunnel='km|metres|under',voy='golden|battery|power|billion|light')
for k,p in K.items():
    t=open(k+'.html',errors='ignore').read()
    t=re.sub(r'(?s)<(script|style).*?</\1>',' ',t);t=html.unescape(re.sub(r'<[^>]+>',' ',t));t=re.sub(r'\s+',' ',t)
    s=[x for x in re.split(r'(?<=[.!?]) ',t) if re.search(p,x) and 40<len(x)<330]
    print('##',k);[print('-',x) for x in s[:6]]
