# mkpub.py XNN : publish.txt of a film from XNN/pub.py (only what is new) + the standing parts
import sys,os,importlib.util as iu
X=sys.argv[1]; R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',X); s=iu.spec_from_file_location('p',R+'/pub.py'); p=iu.module_from_spec(s); s.loader.exec_module(p)
T=[l.strip().split(' | ')[1:] for l in open(R+'/page.txt') if l.startswith('title')][0]
M='Kevin MacLeod (incompetech.com), '+', '.join(f'"{m}"' for m in getattr(p,'music',["Meditation Impromptu 02","Long Note Two","Dreams Become Real"]))+', licensed under Creative Commons Attribution 4.0, https://creativecommons.org/licenses/by/4.0/'
o=f'''# «ماذا قال الجهاز؟» {int(X[1:])}, texts for YouTube. Chapter times: fisabil/papers/engine/chapters.py.
TITLE: {T[0]}
TITLE (en): {T[1]}

{p.ar.strip()}

«ماذا قال الجهاز؟»: في كلّ فيلم تجربة فيزيائيّة حقيقيّة. نبني الجهاز، ونرى القياس كما نُشر، ونعرف أين تعيش التجربة في حياتنا اليوم.

المحطّات:
{{CHAPTERS}}

موقعنا ودروسنا: https://fisabilalilm.com

الورقة:
{p.paper.strip()}

مصادر أخرى في الفيديو:
{p.src.strip()}

ملاحظات للدقّة:
{p.notes.strip()}
على المشاهد الرئيسيّة علامة: قياس حقيقيّ، أو محاكاة، أو رسم توضيحيّ.

الموسيقى: {M}

#ماذا_قال_الجهاز #فيزياء {p.hash}

=== EN ===
{p.en.strip()}

"What did the instrument say?": every film is one real physics experiment in standard Arabic, with English captions. We build the instrument, see the measurement as it was published, and find where the experiment lives in our world today.

Chapters:
{{CHAPTERS_EN}}

Our website and lessons: https://fisabilalilm.com

The paper: {p.paper.strip()}
{getattr(p,'src_en',p.src).strip()}

For precision: {p.notes_en.strip()} The main scenes are marked: real measurement, simulation or illustration.

Music: {M}

=== FIRST COMMENT (pinned) ===
{p.comment.strip()}

=== TAGS ===
ماذا قال الجهاز, {p.tags.strip()}, تجارب فيزيائية, فيزياء, في سبيل العلم, experimental physics
'''
open(R+'/publish.txt','w').write(o); a,b=o.split('=== EN ==='); print(X,'bytes ar',len(a.encode()),'en',len(b.split('=== FIRST')[0].encode()),'(limit 5000, chapters add about 400); tags',len(p.tags)+80,'(limit 500); title',len(T[0]))
