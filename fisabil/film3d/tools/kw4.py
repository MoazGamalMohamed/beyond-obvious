import re,html,os
K=dict(nekton='1960|hours|crack|minutes|fish',hgram='crack|minutes|hours|bottom',ieee='crack|minutes|hours|bottom|chocolate|cold',fish='8,?336|pressure|metres|deepest',uwa='8,?336|limit|metres',noise='heard|whale|earthquake|decibel|hydrophone',noise2='titanium|hydrophone|seconds|whale',amph='aluminum|10,9|gel',cnn='pressure|people|tons|Cameron|Vescovo',plastic='bag|depth',snow='weeks|snow',squishy='pressure|elephant|bones',press='pressure|33 feet',trench='trench|plate')
for k,p in K.items():
    if not os.path.exists(k+'.html'): continue
    t=open(k+'.html',errors='ignore').read()
    t=re.sub(r'(?s)<(script|style).*?</\1>',' ',t);t=html.unescape(re.sub(r'<[^>]+>',' ',t));t=re.sub(r'\s+',' ',t)
    s=[x for x in re.split(r'(?<=[.!?]) ',t) if re.search(p,x) and 40<len(x)<420]
    print('##',k);[print('-',x) for x in dict.fromkeys(s[:11])]
