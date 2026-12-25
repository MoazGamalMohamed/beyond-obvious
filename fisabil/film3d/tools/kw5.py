import re,html,os
K=dict(cups="cup|Styrofoam|styrofoam",cups2="cup",geo="old|plate|trench",whoitr="plate|oldest|degrees|million",bio="red|blue|light",biom="percent|76|three-quarters|light",bios="blue|red light|percent|lure|escape",titanic="feet|meters|1985",cam="hours|sphere|cold|shrink|bottom",cam2="hours|bottom|desolate|cold",squid="eye|soccer|basketball",temp="degrees|°")
for k,p in K.items():
    if not os.path.exists(k+'.html'): continue
    t=open(k+'.html',errors='ignore').read()
    t=re.sub(r'(?s)<(script|style).*?</\1>',' ',t);t=html.unescape(re.sub(r'<[^>]+>',' ',t));t=re.sub(r'\s+',' ',t)
    s=[x for x in re.split(r'(?<=[.!?]) ',t) if re.search(p,x) and 40<len(x)<420]
    print('##',k);[print('-',x) for x in dict.fromkeys(s[:11])]
