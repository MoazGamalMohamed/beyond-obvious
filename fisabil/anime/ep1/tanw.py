import json,re
W=set("أبدا أكياسا ثقبا واحدا أيضا جدّا خيوطا أهلا شرّيرا تماما وداعا مبكّرا كثيرا متأخّرا نمشا جالسا شيئا وفشارا شكرا وكوزا صفّا مخطئا فعلا عاما حسنا أوّلا تقريبا حجرا قليلا ورقا رقيقا بعيدا نجوما غريبا وقتا طويلا جديدا يوما بخارا وبعيدا دائما نائما لعبا إبرا أسبوعا كاملا مغناطيسا قويّا محرّكا صغيرا بابا كبيرا ثابتا مترا خطّا أحدا مكانا دافئا أسطرلابا أخيرا وأخيرا غدا حقّا أصلا هبوطا جيّدا مجّانا ثقيلا خبيرا ذيلا عريضا شاهدا سيّئا حاسوبا سهما لذيذا قلقا مجرما أقراصا حرّا مريضا فحصا مثلا هادئا دليلا اعتذارا غازا فندقا مرحبا".split())
R=re.compile(r'[\u0621-\u0652]+')
def fix(s,skip=()):
    def f(m):
        w=m[0]
        return (w[:-2]+'\u064b\u0651ا' if w[-2]=='\u0651' else w[:-1]+'\u064bا') if w in W and w not in skip else w
    return R.sub(f,s)
if __name__=='__main__':
    import sys
    seen={}
    for n in range(32,38):
        p=f'ep{n}/full.json';J=json.load(open(p));c=0
        for l in J['lines']:
            sk=('فحصا',) if (n,l[0])==(37,46) else ()
            x=fix(l[3],sk)
            if x!=l[3]:
                c+=1
                for a,b in zip(l[3].split(),x.split()):
                    if a!=b: seen.setdefault(re.sub('[!،؟.]','',a),[]).append((n,l[0]))
                l[3]=x
        if len(sys.argv)>1: json.dump(J,open(p,'w'),ensure_ascii=False,indent=0)
        print(n,c)
    print({k:v for k,v in seen.items() if k in('فعلا','صفّا','فحصا','حجرا','نمشا','لعبا','وفشارا','وكوزا','أصلا','شاهدا','بابا')})
