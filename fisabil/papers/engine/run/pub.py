# writes en.txt, page.txt, sound.json, publish.txt of a film from one dictionary
import json,re
MI,LN,DR,FW="Meditation_Impromptu_02","Long_Note_Two","Dreams_Become_Real","Frost_Waltz"
LIC='licensed under Creative Commons Attribution 4.0, https://creativecommons.org/licenses/by/4.0/'
def film(e,n,T,Ten,t,ten,hook,hook_en,paper,doi,other,notes,notes_en,tags_h,com,tags,en,ch,mus,main,ends):
    L=[l.split('|')[0] for l in open(e+'/script.txt') if re.match(r'\d+\|',l)]; last="This was one paper. Which paper would you like us to understand together next time?"
    en=en.strip().split('\n'); en=en+[last] if len(en)==len(L)-1 else en; assert len(en)==len(L),(len(en),len(L))
    open(e+'/en.txt','w').write(''.join(f'{i}|{x}\n' for i,x in zip(L,en)))
    S=[l.strip().split(' ',1)[1] for l in open(e+'/script.txt') if l.startswith('@S')]; assert len(S)==len(ch),(S,ch)
    open(e+'/page.txt','w').write(f'title | {t} | {ten}\n'+''.join(f'chapter | {a} | {b}\n' for a,b in zip(S,ch)))
    for x in ends+main: assert x.split(':')[0] in L,x
    json.dump({'music':mus,'bells':[[x+'-.45',[293.7,440],-17] for x in main]+[[x,[587.3,880],-18] for x in ends]},open(e+'/sound.json','w'),indent=0)
    M=', '.join('"%s"'%m for m in dict.fromkeys(x[0].replace('_',' ') for x in mus)); M=f'Kevin MacLeod (incompetech.com), {M}, {LIC}'
    assert len(T)<=100 and len(tags)<490,(len(T),len(tags))
    open(e+'/publish.txt','w').write(f"""# «ورقة واحدة» {n}, texts for YouTube. Chapter times: engine/chapters.py.
TITLE: {T}
TITLE (en): {Ten}

{hook}

«ورقة واحدة»: في كلّ فيديو ورقة علميّة واحدة مهمّة، نحكي قصّتها بلغة سهلة وصور من رسمنا: ما الفكرة الذكيّة؟ ماذا وجد الباحثون؟ وأين يقف ما نعرفه؟

المحطّات:
{{CHAPTERS}}

موقعنا ودروسنا: https://fisabilalilm.com

الورقة:
{paper}
{doi}

مصادر أخرى في الفيديو:
"""+'\n'.join(f'{a}: {b}' for a,_,b in other)+f"""

ملاحظات للدقّة:
{notes}

الموسيقى: {M}

{tags_h}

=== EN ===
{hook_en}

"One Paper": every video tells the story of one important scientific paper in plain standard Arabic, with English captions and our own pictures: the clever idea, what was found, and where our knowledge stops.

Chapters:
{{CHAPTERS_EN}}

Our website and lessons: https://fisabilalilm.com

The paper: {paper}, {doi}
"""+'\n'.join(f'{a}: {b}' for _,a,b in other)+f"""

For precision: {notes_en}

Music: {M}

=== FIRST COMMENT (pinned) ===
{com}
الورقة: {doi}

=== TAGS ===
{tags}
""")
    print(e,'ok')
