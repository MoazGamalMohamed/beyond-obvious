"""Write story_TNNN_publish.json for a rendered story: python make_publish.py T008 OUTDIR.
Texts come from publish_texts.json; a story with no entry falls back to its on-screen hook."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MUSIC = "🎵 Music: Darkest Child by Kevin MacLeod (incompetech.com), CC BY 4.0"
t, outdir = sys.argv[1], sys.argv[2]
texts = json.load(open(os.path.join(HERE, "publish_texts.json"), encoding="utf-8"))
e = texts.get(t)
if e is None:
    sys.path.insert(0, HERE)
    spec = __import__("st_" + t.lower()).SPEC
    e = {"title": spec["caps"][0].replace("...", "…"), "topic": "قصة_حقيقية",
         "first_comment": "لو كنت مكانهم، كنت هتعمل إيه؟ 👇"}
cap = e["title"] + "\n#فى_سبيل_العلم #حصل_فعلا #قصة_حقيقية #" + e["topic"] + "\n\n" + MUSIC
with open(os.path.join(outdir, "story_%s_publish.json" % t), "w", encoding="utf-8") as f:
    f.write(json.dumps({"caption": cap, "first_comment": e["first_comment"]}, ensure_ascii=False, indent=2))
