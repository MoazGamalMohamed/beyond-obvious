import re,html,sys
K=dict(whale="beats|heart",whale2="deep|minutes|squid|feet",icecore="000 years|bubbles",icecore2="years|bubble",tambora="1815|people|killed")
for k,p in K.items():
    t=open(k+'.html',errors='ignore').read() if __import__('os').path.exists(k+'.html') else ''
    t=re.sub(r'(?s)<(script|style).*?</\1>',' ',t);t=html.unescape(re.sub(r'<[^>]+>',' ',t));t=re.sub(r'\s+',' ',t)
    s=[x for x in re.split(r'(?<=[.!?]) ',t) if re.search(p,x) and 40<len(x)<330]
    print('##',k);[print('-',x) for x in s[:7]]
