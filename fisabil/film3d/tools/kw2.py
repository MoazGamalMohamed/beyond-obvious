import re,html,sys
K=dict(tung='trees|megaton|1908',krak='1883|tsunami|heard|killed',kraks='miles|heard|decibel',cold='minus|degrees',lightning='.',everest='mm Hg|altitude',voy='light|billion|2026',bh='tidal|stretch|horizon',tambora2='Tambora')
for k,p in K.items():
    t=open(k+'.html',errors='ignore').read() if __import__('os').path.exists(k+'.html') else ''
    t=re.sub(r'(?s)<(script|style).*?</\1>',' ',t);t=html.unescape(re.sub(r'<[^>]+>',' ',t));t=re.sub(r'\s+',' ',t)
    s=[x for x in re.split(r'(?<=[.!?]) ',t) if re.search(p,x) and 40<len(x)<330]
    print('##',k);[print('-',x) for x in s[:7]]
