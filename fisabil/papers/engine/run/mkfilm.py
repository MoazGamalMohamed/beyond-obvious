"""mkfilm.py EN : one file EN/film.txt -> script.txt, en.txt, page.txt, publish.txt, sound.json
sections start with [name]; script: '@S0 ar | en', 'id|gap|vowelled', then '= english'"""
import sys, re, json, os
E=sys.argv[1]; D=f'/home/user/work/eng/fisabil/papers/{E}'; S={}; k=None
for l in open(D+'/film.txt',encoding='utf8').read().split('\n'):
    m=re.match(r'^\[(\w+)\]$',l)
    if m: k=m[1]; S[k]=[]
    elif k and l.strip(): S[k].append(l.rstrip())
n=int(E[1:]); sc=[f'# {l}' for l in S['head']]; en=[]; ch=[]; ids=[]; firsts=[]; new=0
for l in S['script']:
    if l[0]=='@': a,b=l.split(' | '); sc.append(a); ch.append((a.split(' ',1)[1],b)); new=1
    elif l[:2]=='= ': en.append(f'{ids[-1]}|{l[2:]}')
    else:
        i=l.split('|')[0]; ids.append(i); sc.append(l)
        if new: firsts.append(i); new=0
W=lambda f,t: open(f'{D}/{f}','w',encoding='utf8').write(t)
W('script.txt','\n'.join(sc)+'\n'); W('en.txt','\n'.join(en)+'\n')
W('page.txt','\n'.join(['title | '+S['page'][0]]+[f'chapter | {a} | {b}' for a,b in ch])+'\n')
mus=[x.split() for x in S['music']]; M=[[m[0],m[1],m[2],float(m[3]),float(m[4]) if len(m)>4 else -20,.8,1.6] for m in mus]; M[0][5]=.6; M[-1][5:]=[1.2,2.4]
if M[-1][2]=='end' and len(mus[-1])<5: M[-1][4]=-19
B=[[f'{i}-.45',[293.7,440],-17] for i in firsts[1:]]+[['90-.5',[293.7,440],-16]]+[[x,[587.3,880],-18] for x in ' '.join(S['bells']).split()]
Z={'music':M,'bells':B}
if 'chirps' in S: Z['chirps']=[[a]+[float(y) for y in b] for a,*b in (x.split() for x in S['chirps'])]
W('sound.json',json.dumps(Z,indent=0))
names=[]; [names.append(m[0].replace('_',' ')) for m in M if m[0].replace('_',' ') not in names]; cr='Kevin MacLeod (incompetech.com), '+', '.join(f'"{x}"' for x in names)+', licensed under Creative Commons Attribution 4.0, https://creativecommons.org/licenses/by/4.0/'
cit,doi=S['paper']; src=[re.match(r'^(.*?) \| (.*?) \| (.*)$',x).groups() for x in S.get('sources',[])]; o=S.get('with',['','']); q=lambda x:(x+'\n\n') if x else ''
W('publish.txt',f"""# «ورقة واحدة» {n}, texts for YouTube. Chapter times: engine/chapters.py.
TITLE: {S['title'][0]}
TITLE (en): {S['title'][1]}

{chr(10).join(S['desc'])}

«ورقة واحدة»: في كلّ فيديو ورقة علميّة واحدة مهمّة، نحكي قصّتها بلغة سهلة وصور من رسمنا: ما الفكرة الذكيّة؟ ماذا وجد الباحثون؟ وأين يقف ما نعرفه؟

المحطّات:
{{CHAPTERS}}

موقعنا ودروسنا: https://fisabilalilm.com

الورقة:
{cit}
{doi}

مصادر أخرى في الفيديو:
{chr(10).join(f'{a}: {c}' for a,b,c in src)}

ملاحظات للدقّة:
{chr(10).join(S['notes'])}

الموسيقى: {cr}

{' '.join(S['hash'])}

=== EN ===
{chr(10).join(S['desc_en'])}

"One Paper": every video tells the story of one important scientific paper in plain standard Arabic, with English captions and our own pictures: the clever idea, what was found, and where our knowledge stops.

Chapters:
{{CHAPTERS_EN}}

Our website and lessons: https://fisabilalilm.com

The paper: {cit}, {doi}
{chr(10).join(f'{b}: {c}' for a,b,c in src)}

For precision: {' '.join(S['notes_en'])}

Music: {cr}

=== FIRST COMMENT (pinned) ===
{S['comment'][0]}
الورقة: {doi}

=== TAGS ===
{', '.join(S['tags'])}
""")
miss=[i for i in ids if not any(x.startswith(i+'|') for x in en)]; print(E,len(ids),'lines','no english:' if miss else '',miss or '')
