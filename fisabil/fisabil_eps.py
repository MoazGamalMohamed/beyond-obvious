# -*- coding: utf-8 -*-
"""فى سبيل العلم — episode registry. Every episode lives in eps/FS_<set><nn>.py and defines:
  EP        dict(code, kind, title, hook, music, credit, lines=[(who, text, {"id":..., "cap":...}), ...])
  HEADER    persistent on-screen hook question (cover line, visible from frame 0)
  TAIL      seconds after the last line (room for the button gag + loop)
  CAPTION   publish description first lines + hashtags (music credit is appended automatically)
  PIN       pinned-comment hook (Egyptian Arabic)
  SCREEN_TEXT  every extra on-screen string (stickers/props) -> linted as masri
  SHOTS     one shot function per line;  TRANS  transition into each line;  SFX(tl)  sound-effect plan
Cast: Proton (P, host, deadpan, voice Mohammed) + Electron (E, over-reacts, voice Yasmin).
Write EGYPTIAN colloquial only (fisabil_masri.lint refuses MSA); tashkeel on minimal pairs (نَفَس / نَفْس);
captions/caps: Arabic, no emoji (Tajawal has none); emoji only in title/caption/pin."""
import os, sys, glob, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
VOICE = {"P": os.environ.get("FS_VOICE_P", "Mohammed"), "E": os.environ.get("FS_VOICE_E", "Mariam")}
MODS, EPS = {}, {}
for path in sorted(glob.glob(os.path.join(HERE, "eps", "FS_*.py"))):
    name = os.path.basename(path)[:-3]
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, HERE)
    spec.loader.exec_module(mod)
    code = mod.EP["code"]
    MODS[code] = mod; EPS[code] = mod.EP
    alias = code.split("-")[1]                       # "A01"
    EPS[alias] = mod.EP; MODS[alias] = mod
    if alias.endswith("01"):                         # legacy aliases for the two pilots: A, B
        EPS[alias[0]] = mod.EP; MODS[alias[0]] = mod
