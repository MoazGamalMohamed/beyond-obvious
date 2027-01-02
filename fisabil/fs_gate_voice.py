"""voice an episode through fs_gate: python voice.py CODE K OUTDIR [lines]"""
import sys, os, json, time, re
FS=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,FS); os.chdir(FS)
import numpy as np, soundfile as sf, torch; torch.set_num_threads(int(os.environ.get("FS_THREADS","4")))
# Dec 17: on some GitHub runners one synthesis took 780-1400 s instead of 50-80 s (same code, same line). Subnormal
# floats are a classic 10-30x CPU slowdown on some processors: flush them, and log the CPU so slow runners can be told apart
torch.set_flush_denormal(True)
try:
    print("CPU:", next(l.split(":",1)[1].strip() for l in open("/proc/cpuinfo") if l.startswith("model name")), "| cores", os.cpu_count(), "| threads", torch.get_num_threads(), flush=True)
except Exception: pass
from fisabil_eps import EPS, VOICE
import fisabil_tts as FT, fs_ear, fs_sound, fs_gate, fs_second, fs_words as FW, fs_pause_audit as PA, fs_prosody as P
from voicetut_tts import VoiceTutTTS, GenerationParams
code=sys.argv[1]; K=int(sys.argv[2]); OUT=sys.argv[3]; os.makedirs(OUT,exist_ok=True)
EP=EPS[code]; idx=[int(x) for a in sys.argv[4:] for x in a.split(",") if x.strip()] if len(sys.argv)>4 else range(len(EP["lines"]))   # "1,2" or "1 2"
MODEL=os.environ.get("FS_VOICE_MODEL")       # retrained voice (private, see VOICE_FIX_ROUTE.md); None = stock VoiceTut
# moaz Dec 14 17:01Z "are you sure this is a trained voice": never voice on the stock model by accident, and log it
if not MODEL and not os.environ.get("FS_ALLOW_STOCK"):
    sys.exit("FS_VOICE_MODEL is not set: refusing to voice with the stock model (set FS_ALLOW_STOCK=1 to override)")
print("VOICE MODEL P:", MODEL, "| E:", os.environ.get("FS_VOICE_MODEL_E"), flush=True)
DEV=os.environ.get("FS_DEVICE","cpu"); DT="float32" if DEV=="cuda" else "bfloat16"     # Kaggle T4: no fast bf16
tts=VoiceTutTTS.from_pretrained(MODEL,device=DEV,dtype=DT,language="arz") if MODEL else VoiceTutTTS.from_pretrained(device=DEV,dtype=DT,language="arz")
# Dec 13: with r5 Mariam slid to a deeper voice in 61% of takes (Mohammed 10%; stock VoiceTut 0 of 4 on the same line):
# the retraining on moaz's (male) reading pulled the female speaker down. FS_VOICE_MODEL_E=stock voices Mariam's lines
# with the stock model (the one his accepted B03 «المية» take came from); Mohammed keeps the retrained voice.
ME=os.environ.get("FS_VOICE_MODEL_E")
# moaz Dec 14 17:09Z: ONLY the trained, corrected voices, everywhere. Mariam = her pronunciation-trained model (mergedM*)
if (not ME or ME=="stock" or ME==MODEL) and not os.environ.get("FS_ALLOW_STOCK"):
    sys.exit("FS_VOICE_MODEL_E must be Mariam's trained model (mergedM3); stock or unset is refused")
TTS_E=tts if not ME or ME==MODEL else (VoiceTutTTS.from_pretrained(device=DEV,dtype=DT,language="arz") if ME=="stock" else VoiceTutTTS.from_pretrained(ME,device=DEV,dtype=DT,language="arz"))
VARIANTS=json.load(open(os.environ["FS_VARIANTS"])) if os.environ.get("FS_VARIANTS") else {}
PLAIN=os.environ.get("FS_PLAIN")=="1"          # Dec 13: plain script text; only moaz-source words keep their vowels; no spelling flips
SSL=None
if os.environ.get("FS_SSL_REF")=="1":          # moaz's reading of this exact line (private native index): per-word SSL distance
    import fs_ssl; SSL=fs_ssl.Judge()
ear=fs_ear.Ear(); S=fs_sound.Sound(); NAT=fs_gate.Native()
TREF=json.load(open(os.environ["FS_TWIN_REF"])) if os.environ.get("FS_TWIN_REF") else None
if TREF:
    import fs_twin; TWIN=fs_twin.Twin(S)
ABANK=None
if os.environ.get("FS_AUDIO_BANK"):          # moaz's own word recordings (private): the vowel listener judges against them
    import fs_formant; _b=json.load(open(os.environ["FS_AUDIO_BANK"])); ABANK=fs_formant.Listener(_b["bank"],_b["stats"])
LREF=json.load(open(os.environ["FS_LINE_REF"])) if os.environ.get("FS_LINE_REF") else None
HARD=("heavy_light","light_heavy","qaf_hard","qaf_soft","geem","unlike_moaz")
# moaz Dec 17 07:05Z: «وقعت» was fed as ALTS «وِءَعِت» (fatha) although LEX had his sukun -> never voice while any
# spelling the voice can be fed contradicts one of his rulings
import fs_rules_check as _RC
import fs_word_rules as _WR
if _RC.check(True) and not os.environ.get("FS_ALLOW_RULE_CONFLICT"):
    raise SystemExit("spellings contradict moaz's rulings: run fs_rules_check.py --moaz")
PAUSE_AFTER={"بجد":0.18}
# moaz Dec 14 17:06Z: «غاز سام» = a tiny gap between the two words (no punctuation in the script)
PAUSE_PAIR={("غاز","سام"):0.07}
LOCKED={"الكوباية","كوباية"}   # words whose accepted spoken form must never be swapped by the retry cycle
MOAZ_VOWEL={"فراخ":("r",("aa","a","ae")),"سبعمية":("s",("u","U","uu")),"نشف":("$$",("i","I","ii")),"بتدمع":("d",("a","A","aa")),"تنقذ":("t",("i","I","ii")),"تخنق":("t",("u","U","uu")),"تخلطش":("l",("i","I","ii"))}
MOAZ_VOWEL2={"فراخ":("f",("i","I")),
             # moaz Dec 14 23:51Z (FS-T001): فيه/فيها kasra on ف (never fee-), وِسط, خِلِص (never khallas), بُكرة
             "فيها":("f",("i","I","ii")),"فيه":("f",("i","I","ii")),"وسط":("w",("i","I")),"خلص":("x",("i","I")),
             "بكرة":("b",("u","U")),"افتكرت":("k",("a","A","aa","AA"))}
LIGHT_S={"رسمي","ورسمي","رسميا"}   # moaz Dec17: light seen, reject ص (S)
# moaz Dec 17 15:41Z (T003): the ر of «رسمي» is LIGHT. A heavy ر backs the fatha after it (F2 0.6 x the voice's
# plain /a/ in the rejected take; light ر + fatha in this voice: 0.9, e.g. «الكبرى»): the fatha must reach LIGHT_MIN
LIGHT_R={"رسمي","ورسمي","رسميا"}|__import__("fs_word_rules").LIGHT_WORDS   # + الجزاير (moaz 17:52Z "light"): every fatha of the word
LIGHT_MIN=float(os.environ.get("FS_LIGHT_MIN","0.78"))   # heavy ر fathas measured 0.60-0.76 (رسمي T003 v3 0.61, راجل, مرة, اتعرضوا)
# moaz Dec 17 23:00Z (P015) «بيغرق has light raa»: the whole غرق family (غرق، بيغرق، بيغرّق، غرّقت، اتغرق…) with a
# fatha after ر: that fatha (the word's last fatha next to ر) must reach LIGHT_MIN. P015 L2 «بيغرّق» measured 0.67.
GHARQ_R=re.compile("غ[\u064B-\u0652]*ر([\u064B-\u0652]*)ق")   # the root غ-ر-ق only («الغراب» is not in it)
def light_r_word(t,tgw):
    m=GHARQ_R.search(tgw or "")
    return FT.bare(t).strip("؟!.،…") in LIGHT_R or bool(m and "\u064E" in m.group(1))
# moaz Dec 16 20:02Z + Dec 17 23:00Z (P015 L7, said twice): «مَدّ» = FATHA on م, an open a. The voice said «medd»
# (vowel heard E, ipa «m ɛ d d»); the phone listener still wrote «a», so the vowel class of eg_emph.vowel_f2 decides.
OPEN_A={"مد","ومد","فمد","مدّ","ومدّ"}
# moaz Dec 17 15:41Z: «كل اللي» = kull | illi, the ل of كل must not run into اللي. A real break (glottal onset or
# short silence) shows as an energy dip at the word boundary: min 10 ms RMS / the line's median speech RMS
SEP_PAIR={("كل","اللي"),("كل","إللي")}
SEP_MAX=float(os.environ.get("FS_SEP_MAX","0.30"))
def sep_dip(p,wv,k,win=0.06):
    a,sr=sf.read(p); a=a.mean(1) if a.ndim>1 else a
    h=int(0.01*sr); fr=np.sqrt(np.convolve(a**2,np.ones(h)/h,"same")); sp=np.median(fr[fr>0.02*fr.max()])
    b=(wv[k][2]+wv[k+1][1])/2; seg=fr[max(0,int((b-win)*sr)):int((b+win)*sr)]
    return float(seg.min()/sp) if len(seg) else 1.0
MOAZ_VOWEL3={"عاصفة":("S",("i","I","ii","II")),"صحيت":("H",("y","j","J")),"افتكرت":("r",("i","I")),
             "مركب":("k",("i","I")),"هاريسون":("s",("u","U")),"تفوتش":("f",("a","A","ae")),"مد":("m",("a","A","ae")),
             "تلتمية":("t",("u","U","uu","UU","o","O")),
             "كل":("k",("u","U","uu","UU","o","O"))}   # moaz Dec 17 15:41Z: «كل» = kull, DAMMA on ك (replaces his 00:19Z kasra note)   # moaz Dec 17 07:05Z: «تلتمية» damma on ت (tult-, never tilt/talt)
SUKUN_AFTER={"وقعت":("q","Q","<","'","?"),"ووقعت":("q","Q","<","'","?")}   # moaz Dec 17 07:05Z: «وقعت» ق with sukun (wiqʕit / wiʔʕit): no vowel after it
PH_VOWELS={"a","A","aa","AA","ae","i","I","ii","II","u","U","uu","UU","e","ee","o","O","oo"}   # moaz Dec 16 15:33Z: mar-kib (kasra on ك), Harisun (short damma), mat-faw-witsh   # moaz Dec 15 02:19Z
EXACT_VOWEL={"مد","خلص","فيه","فيها","وسط","كل"}   # whole word only: «بيخلص» (yikhlas) and «تلافيه» are other words   # moaz Dec 14 20:26Z: «فِراخ» short kasra on ف (never fii)
def pause_after(p,wv,text):
    """insert silence after a PAUSE_AFTER word when the script breaks there (… or ،) and the take runs on"""
    tw=text.split(); a,sr=sf.read(p); out=[]; shift=0.0; pieces=[]; last=0
    for k,(w,t0,t1) in enumerate(wv):
        t0+=shift; t1+=shift; out.append([w,round(t0,3),round(t1,3)])
        need=PAUSE_AFTER.get(FT.bare(w).strip("؟!.،…"))
        pair=PAUSE_PAIR.get((FT.bare(w).strip("؟!.،…"),FT.bare(wv[k+1][0]).strip("؟!.،…"))) if k+1<len(wv) else None
        if pair: need=pair
        if need and k+1<len(wv) and k<len(tw) and (pair or tw[k].endswith(("…","،"))):
            gap=wv[k+1][1]-wv[k][2]
            if gap<need:
                cut=int((wv[k][2]+max(0,gap)/2)*sr); pieces.append(a[last:cut]); pieces.append(np.zeros(int((need-gap)*sr),dtype=a.dtype)); last=cut; shift+=need-gap
    if not pieces: return wv
    pieces.append(a[last:]); sf.write(p,np.concatenate(pieces),sr)
    return out
PRM=GenerationParams(num_step=32,guidance_scale=2.2,speed=float(os.environ.get("FS_SPEED","1.0")))   # moaz Dec 16 20:39Z: letters skimmed -> try 0.9
def word_times(p,text):
    a=ear.load16(p)
    segs,_=ear.m["W"].transcribe(a,language="ar",word_timestamps=True,beam_size=5)
    heard=[(w.word.strip(),w.start,w.end) for s in segs for w in (s.words or [])]
    sw=FW.script_words(text); tms=FW.fill(sw,FW.align_words(sw,heard),0.02,len(a)/16000-0.05)
    return [[w,round(s,3),round(e,3)] for w,(s,e) in zip(sw,tms)]
for i in idx:
    who,text,_=EP["lines"][i]; spk=VOICE[who]; btext=text.replace(":","،")
    # Dec 18: a runner that hits its time limit saves the lines it finished (gpu_takes_part/); the next runner starts from
    # them (FS_RESUME=1) instead of voicing the whole episode again. Kept only for the same text and the same voice.
    _o=f"{OUT}/L{i:02d}.json"
    if os.environ.get("FS_RESUME") and os.path.exists(_o) and os.path.exists(_o[:-5]+".wav"):
        try: _x=json.load(open(_o))
        except Exception: _x={}
        if _x.get("text")==text and _x.get("model")==(ME if who=="E" else MODEL):
            print(f"   => line {i}: kept the take finished before the last runner stopped",flush=True); continue
    # a line moaz already approved word for word (FS_REUSE_DIR/<md5 of text>.json+.wav, same speaker and model) is reused
    # as is: the Physics of Danger closing line is identical in every short (moaz OK'd it in P013, Dec 14)
    # Dec 17: the approved takes live IN THE REPO (fisabil/reuse/) so GitHub runners reuse them too (before, the dir was
    # only on one container, so every runner re-voiced the outro and lost the ق of «تنقذ» in 8 PoD shorts)
    _rd=os.environ.get("FS_REUSE_DIR") or (os.path.join(FS,"reuse") if code.startswith("FS-P") else "")
    if _rd:
        import hashlib, shutil as _sh
        _h=os.path.join(_rd,hashlib.md5(text.encode()).hexdigest())
        if os.path.exists(_h+".json") and json.load(open(_h+".json")).get("model")==(ME if who=="E" else MODEL):
            _sh.copy(_h+".json",f"{OUT}/L{i:02d}.json"); _sh.copy(_h+".wav",f"{OUT}/L{i:02d}.wav")
            print(f"   => line {i}: reused approved take {_h}",flush=True); continue
    toks,tg,cons,brk=FT.line_targets(text)
    modes={j:FT.FIRST_MODE.get(FT.lex_key(t),"diac") for j,t in enumerate(toks)}
    # a vowelled ق-word pulls the voice to the formal hard q (Dec 12: تبقى, بتزق, دقيقة); the plain spelling gets the
    # Egyptian glottal stop from the voice's own native prior, and the gate still checks its vowels
    for j,t in enumerate(toks):
        bw=FT.bare(t)
        if "ج" in bw and bw not in FT.AMBIG and FT.lex_key(t) not in FT.FIRST_MODE: modes[j]="bare"   # same pull to the formal sound as ق
        if "ق" in bw and bw.lstrip("وبلف").lstrip("ال") in fs_gate.QSAY: modes[j]="diac"; continue
        if "ق" in bw and bw not in FT.AMBIG and bw not in fs_gate.EV.QFREE and bw not in fs_gate.EV.QREQ and FT.lex_key(t) not in FT.FIRST_MODE: modes[j]="bare"
    # moaz Dec 20 (F01 «طرة» fed bare -> fatha, «فِرَق» fed bare -> farʔ): a word HE ruled on (LEX source "moaz") is
    # never fed bare either: its vowels are the ruling. ق words of his go as the vowelled glottal-stop spelling.
    for j,t in enumerate(toks):
        _k=FT.lex_key(t)
        if modes[j]=="bare" and _k in FT.LEX and FT.LEX[_k][2]=="moaz" and _k not in FT.FIRST_MODE:
            _na=len(FT.ALTS.get(_k,[])); _q="ق" in FT.LEX[_k][0] and FT.bare(_k) not in fs_gate.EV.QREQ and FT.bare(_k).lstrip("وبلف").lstrip("ال") not in fs_gate.QSAY
            modes[j]=f"alt{_na}" if (_q and len(FT.alts(_k))>_na) else "diac"
    # moaz Dec 20 01:09Z ("90 percent is shadda problem, fix this forever"): a word with a shadda is never fed bare. A ق
    # word that would go bare is fed as its vowelled glottal-stop spelling instead (بِيْدُءُّوا), which keeps the shadda.
    for j,t in enumerate(toks):
        _k=FT.lex_key(t)
        if modes[j]=="bare" and _k in FT.LEX and _WR.has_shadda(FT.LEX[_k][0]) and _k not in FT.FIRST_MODE:
            _na=len(FT.ALTS.get(_k,[])); modes[j]=f"alt{_na}" if ("ق" in FT.LEX[_k][0] and len(FT.alts(_k))>_na) else "diac"
    for j,t in enumerate(toks):
        if FT.lex_key(t) in FT.SAY_AS and FT.lex_key(t) not in FT.FIRST_MODE: modes[j]="diac"      # learned spelling wins over every default
    if ABANK:
        for j,t in enumerate(toks):
            if FT.bare(t) in ("مية","المية","والمية","بمية","للمية"): modes[j]="alt0"   # bare «مية» came out mīya (hundred) in 3 of 8 takes; «مَيْيَة» matched his recording
    if PLAIN:
        modes={j:("diac" if FT.LEX.get(FT.lex_key(t),("","",""))[2]=="moaz" else "bare") for j,t in enumerate(toks)}
    st=FT.strict_set(toks)|{j for j,t in enumerate(toks) if FT.bare(t) in FT.AMBIG}
    cands=[]; t0=time.time(); nclean=0
    # fs_swap (Dec 17, "minutes not hours"): FS_SWAP_WORDS = the word(s) being swapped; stop voicing donor takes as
    # soon as FS_SWAP_MIN_CLEAN takes say them clean (only those words are spliced, the rest of the take is unused)
    SWAPW={FT.bare(w) for w in os.environ.get("FS_SWAP_WORDS","").split(",") if w.strip()}
    KL=1 if os.environ.get("FS_JUDGE_DIR") else (max(K,6) if "واحدة" in FT.bare(text) else K)     # a take that drops the alif of واحدة can never ship: allow more rolls
    for k in range(KL):
        say=FT.build_input(text,modes)
        for _d,_vs in VARIANTS.items():           # FS_VARIANTS: spelling search, take k reads variant k % n (best take wins)
            if _d in say: say=say.replace(_d,_vs[k%len(_vs)])
        raw=f"{OUT}/L{i:02d}.c{k}.raw.wav"; p=f"{OUT}/L{i:02d}.c{k}.wav"
        _jd=os.environ.get("FS_JUDGE_DIR")    # judge an existing take as is (e.g. a word spliced into an approved take)
        if _jd:
            import shutil; shutil.copy(f"{_jd}/L{i:02d}.wav",p); wv=word_times(p,btext)
        else:
          _t0=time.time()
          _rw=os.environ.get("FS_REF_WAV")   # moaz Dec 20: clone the timbre of this episode's own approved lines (A14 L4 drift)
          if _rw and who==os.environ.get("FS_REF_WHO","P"):
              (TTS_E if who=="E" else tts).synthesize(say,ref_audio=_rw,ref_text=os.environ["FS_REF_TEXT"],output=raw,params=PRM,normalize=False)
          else:
              (TTS_E if who=="E" else tts).synthesize(say,speaker=spk,output=raw,params=PRM,normalize=False)
          _ts=time.time()-_t0
        # pauses first: close in-phrase gaps, then every check runs on the audio that ships
        if _jd: pass
        else:
         try:
            wt=word_times(raw,btext); wv,cut=P.tighten(raw,p,[list(x) for x in wt],btext,beats=FW.script_beats(btext),min_gap=0.12)
         except Exception as e:
            import shutil; shutil.copy(raw,p); wv=word_times(p,btext)
         try: wv=fs_gate.run_on_fix(p,wv)          # «اللي» at moaz's pace (Dec 12)
         except Exception as e: print("run_on_fix:",e)
         try: wv=pause_after(p,wv,text)          # moaz Dec 13 23:36Z: a tiny pause after «بجد…»
         except Exception as e: print("pause_after:",e)
         try: P.smooth_cuts(p)                    # moaz Dec 16 21:40Z: no hard step into the trimmed silences
         except Exception as e: print("smooth_cuts:",e)
         try:                                     # Dec 17: a trim must never cut a word in two (T003 L01 «وخمسة» = «wa | xamsa»)
            _cs,_ct=fs_gate.hear_tf(S,p); _cw=fs_gate.cut_words(p,tg,_cs,_ct,brk=brk)    # NOT _ts: that is the synth time printed below
            if _cw: wv=fs_gate.close_cuts(p,_cw,wv); print("closed silences inside words:",[(toks[w],ms) for w,ms,_ in _cw],flush=True)
         except Exception as e: print("cut_words:",e)
        _t1=time.time()
        pz=PA.audit_line(p,wv,btext,beats=FW.script_beats(btext))
        nb,rep,ph=FT.full_check(p,tg,st,FT.hard_set(toks),cons,brk,spk)
        voice_bad=[y for _i,w,y in rep if w=="voice"]
        heavy_bad=[(w,y) for _i,w,y in rep if w!="voice" and any("said light" in r for r in y)]   # moaz Dec 7: water مَيَّة = HEAVY meem
        syms=fs_gate.hear_t(S,p); sfl,unref=fs_gate.sound_flags(tg,fs_second.without_habit_t(toks,tg,syms,ph),NAT)
        hes=fs_gate.run_on_flags(p,wv)
        # FS_RULES §3 ("no sliver/pause after «اللي»", a [GATE] rule) was only a ranking point: hard from Jan 1 (below)
        gfl=fs_gate.geem_flags(tg,ph)+fs_gate.ipa_q_flags(tg,ph); sfl=list(sfl)+[(None,)+g for g in gfl]
        r=ear.judge(p,text)
        if any("dip" in str(_h) and "اللي" in str(_h) for _h in hes): r["bad"]=list(r["bad"])+["اللي (sliver/dip after it)"]
        if "واحدة" in FT.bare(text) and any("واحد" not in h for h in r["heard"].values()):   # moaz: واحدة WITH its alif
            r["bad"]=list(r["bad"])+["واحدة"]
        # moaz Dec 13 20:50Z: «واحدة» skimmed (0.22 s in A08 L0, natural 0.34-0.38 s) and «بس؟» said "bassa/bassah"
        for w,a,b in wv:
            if FT.bare(w).strip("؟!.،…") in ("واحدة","وواحدة") and b-a<0.30: r["bad"]=list(r["bad"])+["واحدة (rushed %.2fs)"%(b-a)]
        _per,_=fs_gate.split_words(tg,syms)
        # moaz Dec 14 20:13Z «الوحيد اللي بيحمر من الكسوف» rushed: no word may run much faster than the line's own pace
        try:
            _rates=[(len(_per[k])/max(0.05,b-a),k,w) for k,(w,a,b) in enumerate(wv) if k<len(_per) and len(_per[k])>=2]
            _med=float(np.median([x[0] for x in _rates])) if len(_rates)>=3 else 0
            for _r,k,w in _rates:
                if _med and _r>1.6*_med: hes=list(hes)+[(k,w,"rushed: %.0f phones/s vs line %.0f"%(_r,_med))]
                # moaz Jan 1 F01 test: swallowed words (>=32 phones/s, e.g. F0106 L5 140, F0101 L2/L5 40) are a HARD fail
                if _med and _r>1.6*_med and _r>=32: r["bad"]=list(r["bad"])+["%s (rushed %.0f phones/s)"%(w,_r)]
        except Exception as e: print("pace check:",e)
        # moaz Dec 13 23:36Z: «كده» is keda (one d), never kedda
        for j,t in enumerate(toks):
            if FT.bare(t).strip("؟!.،…") in ("كده","وكده") and j<len(_per) and (any(x=="dd" for x in _per[j]) or "d" not in _per[j]):
                r["bad"]=list(r["bad"])+[FT.bare(t).strip("؟!.،…")]; print("   كده not clear keda:"," ".join(_per[j]),flush=True)
        # moaz: no pause after «لحظة» inside a phrase (A09 «كام لحظة بس»): a stretched or paused لحظة costs points
        for k,(w,a,b) in enumerate(wv):
            if FT.bare(w).strip("؟!.،…")=="لحظة" and not w.endswith(("…","،",".","؟","!")) and k+1<len(wv) and (b-a>0.40 or wv[k+1][1]-b>0.05):
                hes=list(hes)+[(k,w,"لحظة stretched/paused %.2fs gap %.2fs"%(b-a,wv[k+1][1]-b))]
        for j,t in enumerate(toks):
            if FT.bare(t).strip("؟!.،…")=="بس" and j<len(_per) and _per[j] and re.fullmatch(r"[aiueoAIUEO]+",_per[j][-1]):
                r["bad"]=list(r["bad"])+["بس (vowel/h after s: %s)"%" ".join(_per[j])]
            # moaz Dec 13 21:39Z: «بعد النطة.» sounded like an added letter = final taa marbuta said as a long, heavy aa
            if FT.bare(t).strip("؟!.،…").endswith("ة") and j<len(_per) and _per[j] and _per[j][-1] in ("aa","AA"):
                r["bad"]=list(r["bad"])+[FT.bare(t).strip("؟!.،…")]; print("   final ة long:",FT.bare(t)," ".join(_per[j]),flush=True)
            # moaz Dec 14 14:53Z: «قالي» at the end of B11 lost its final ya; a word ending in ي must end on its i
            bt=FT.bare(t).strip("؟!.،…")
            # moaz Dec 17 17:52Z ("why the mistakes keep repeating"): his rulings as FAMILY rules (fs_word_rules):
            # hundreds damma (تسعمية came back after تلتمية was fixed), بدو fatha, موجة fatha on ج, غرّق shadda, ماراثون ث
            if j<len(_per) and j<len(tg):
                for _wp in _WR.check(t,tg[j],_per[j],j in brk,j>0 and (j-1) not in brk):
                    if not fs_second.confirmed(_wp,t,_per,j,ph,r.get("heard")):      # Jan 2: one listener's formal-Arabic habit
                        print("   one listener only, second heard it right:",bt,_wp,flush=True); continue
                    r["bad"]=list(r["bad"])+[bt]; print("   word rule:",bt,_wp," ".join(_per[j]),flush=True)
                for _c in _WR.shadda_soft(tg[j],_per[j]):       # unreliable letters / word-final: ranking only
                    hes=list(hes)+[(j,t,"shadda on %s not confirmed: %s"%(_c,bt))]
            if j==0 and bt=="تلاتة" and 0 in brk and wv:       # a tip's number: heard alone it must still be whole
                try:
                    _iso=fs_gate.first_word_alone(S,p,wv[0][2])
                    if any("not said in full" in _w for _w in _WR.check(t,tg[0],_iso,True,False)):
                        r["bad"]=list(r["bad"])+[bt]; print("   number heard alone:"," ".join(_iso),flush=True)
                except Exception as _e: print("   first word alone:",_e,flush=True)
            # moaz Dec 18 04:31Z (T003 v6 «بالظبط seems that you skipped the baa»): the phone listener writes the b of a
            # final «بْط» from habit; the AUDIO must show the b released (2 bursts after the last vowel: b, then the stop)
            if j<len(tg) and re.search(r"بْ[طتدكق]$",tg[j]) and len(wv)==len(toks):
                try:
                    _nb=fs_gate.b_release_bursts(p,wv[j][1],wv[j][2],wv[j+1][1] if j+1<len(wv) else None)
                    # Dec 18 10:xZ: NOT a reject any more. moaz's own readings of «بالظبط» show 1 burst in 21 of 24
                    # (the b is held into the stop when HE says it too), so the count cannot tell his b from a missing
                    # one. The word goes to his ear instead (ear_note), never to the hard gate.
                    if _nb is not None and _nb<2:
                        r["ear_note"]=list(r.get("ear_note",[]))+[bt]; print("   ear note (b before the final stop, bursts",_nb,"):",bt,flush=True)
                except Exception as _e: print("   b release check failed:",_e,flush=True)
            if bt in ("قالي","ومحدش قالي") and j<len(_per) and _per[j] and not re.fullmatch(r"[iIy]+|ii|ij|j",_per[j][-1]):
                r["bad"]=list(r["bad"])+[bt]; print("   final ي missing:",bt," ".join(_per[j]),flush=True)
            # moaz Dec 14 14:52Z: «بيوصّل» (conveys) needs the doubled ص
            if "وصّ" in t and j<len(_per) and not any(x in ("SS","ss") for x in _per[j]):
                r["bad"]=list(r["bad"])+[bt]; print("   ص shadda missing:",bt," ".join(_per[j]),flush=True)
            # moaz Dec 14 16:42Z: «قالي» = qal-li, shadda on the lam (B11 said qaa-lii)
            if bt in ("قالي","ومحدش قالي") and j<len(_per) and not any(x in ("ll","LL") for x in _per[j]):
                r["bad"]=list(r["bad"])+[bt]; print("   ل shadda missing:",bt," ".join(_per[j]),flush=True)
            # moaz Dec 14 16:42Z: «العضم» has a fatha on ع (B11 line 4 said ʕuDm)
            if "عضم" in bt and j<len(_per) and "E" in _per[j]:
                _k=_per[j].index("E")
                if _k+1>=len(_per[j]) or _per[j][_k+1] not in ("a","A","aa","AA"):
                    r["bad"]=list(r["bad"])+[bt]; print("   عضم fatha missing:",bt," ".join(_per[j]),flush=True)
            # moaz Dec 17 (P014): «آخر» alif with fatha; judged on the IPA listener (the Arabic phone set heard aa
            # where moaz heard «oxer»)
            if j==0:
                for _w,_d in fs_gate.akhir_flags(tg,ph):
                    _bw=toks[tg.index(_w)] if _w in tg else _w
                    r["bad"]=list(r["bad"])+[_bw]; print("   آخر fatha:",_bw,_d,flush=True)
            # moaz Dec 14 17:06Z: vowel after a given consonant (phone) of a word: «تخنق» tu-, «تخلطش» -li-
            for _w,(_c,_v) in list(MOAZ_VOWEL.items())+list(MOAZ_VOWEL2.items())+list(MOAZ_VOWEL3.items()):
                if (bt in (_w,"و"+_w) if _w in EXACT_VOWEL else bt.endswith(_w)) and j<len(_per) and _c in _per[j]:
                    _k=_per[j].index(_c)
                    if _k+1>=len(_per[j]) or _per[j][_k+1] not in _v:
                        r["bad"]=list(r["bad"])+[bt]; print("   vowel rule:",bt," ".join(_per[j]),flush=True)
            # moaz Dec 17 07:05Z (T003): «وقعت» ق carries a sukun; a vowel heard right after it is wrong
            if FT.bare(bt).strip("؟!.،…") in SUKUN_AFTER and j<len(_per) and _per[j]:
                _qs=[_k for _k,_x in enumerate(_per[j]) if _x in SUKUN_AFTER[FT.bare(bt).strip("؟!.،…")]]
                if _qs and _qs[0]+1<len(_per[j]) and _per[j][_qs[0]+1] in PH_VOWELS:
                    r["bad"]=list(r["bad"])+[bt]; print("   ق sukun missing:",bt," ".join(_per[j]),flush=True)
            # moaz Dec 16 15:33Z: «قدام»/«ساقعة» ق = light, like a hamza (a heard q is wrong); «متفوتش» shadda on و;
            # «يطلّعوا» (bring up) fatha on ط
            if (bt.endswith("قدام") or bt.endswith("ساقعة")) and j<len(_per) and ("q" in _per[j] or "Q" in _per[j]):
                r["bad"]=list(r["bad"])+[bt]; print("   ق must be light (hamza):",bt," ".join(_per[j]),flush=True)
            # moaz Dec 16 17:18Z: «متر» sukun on ت (mitr, never mitar); «سنة ألفين» fatha on ن; «وَلَا» (nor) no shadda
            if FT.bare(bt) in ("متر","المتر") and j<len(_per) and "t" in _per[j]:
                _k=_per[j].index("t")
                if _k+1<len(_per[j]) and _per[j][_k+1] not in ("r","rr","R"):
                    r["bad"]=list(r["bad"])+[bt]; print("   متر sukun missing:",bt," ".join(_per[j]),flush=True)
            if FT.bare(bt) in ("سنة","وسنة") and j<len(tg) and tg[j].endswith("ت") and j<len(_per) and "n" in _per[j]:
                _k=_per[j].index("n")
                if _k+1<len(_per[j]) and _per[j][_k+1] in ("i","I","ii"):
                    r["bad"]=list(r["bad"])+[bt]; print("   سنة fatha missing:",bt," ".join(_per[j]),flush=True)
            if j<len(tg) and tg[j]=="وَلَا" and j<len(_per) and any(x in ("ll","LL") for x in _per[j]):
                r["bad"]=list(r["bad"])+[bt]; print("   ولا shadda heard:",bt," ".join(_per[j]),flush=True)
            if FT.bare(bt).endswith("خلص") and FT.bare(bt).startswith("بي") and j<len(_per) and any(x in ("ll","LL") for x in _per[j]):
                r["bad"]=list(r["bad"])+[bt]; print("   بيخلص shadda heard:",bt," ".join(_per[j]),flush=True)
            if FT.bare(bt)=="اضرب" and j<len(_per) and _per[j] and not any(x in ("DD","dd") for x in _per[j]):
                r["bad"]=list(r["bad"])+[bt]; print("   اضرب ض shadda missing:",bt," ".join(_per[j]),flush=True)
            if bt.endswith("تفوتش") and j<len(_per) and _per[j] and not any(x in ("ww","WW","w","W") for x in _per[j]):
                r["bad"]=list(r["bad"])+[bt]; print("   و shadda missing:",bt," ".join(_per[j]),flush=True)
            if j<len(tg) and "طَلَّع" in tg[j] and j<len(_per) and "T" in _per[j]:
                _k=_per[j].index("T")
                if _k+1>=len(_per[j]) or _per[j][_k+1] not in ("a","A","ae"):
                    r["bad"]=list(r["bad"])+[bt]; print("   ط fatha missing:",bt," ".join(_per[j]),flush=True)
            # construct head: the taa is SAID (-it). hundreds (ميت) always; and any construct-set head ending ت
            # (moaz Dec 17: «رحلة شغل»=رِحْلِت, «تلتمية كيلو»=تُلْتُمِيت) — the ت must be heard
            if j<len(tg) and j<len(_per) and _per[j] and FT.bare(tg[j]).endswith("ت") and (FT.bare(tg[j]).endswith("ميت") or j in cons) and "t" not in _per[j] and "T" not in _per[j]:
                r["bad"]=list(r["bad"])+[bt]; print("   construct t missing:",bt," ".join(_per[j]),flush=True)
            # moaz Dec 14 23:53Z: «سنة» before a year/number = sanat (taa heard), never sana
            if FT.bare(bt) in ("سنة","وسنة") and j+1<len(tg) and FT.bare(tg[j+1]) in ("واحد","ألفين","ألف") and j<len(_per) and _per[j] and not ({"t","T"} & set(_per[j][-2:])):
                r["bad"]=list(r["bad"])+[bt]; print("   سنة taa missing:",bt," ".join(_per[j]),flush=True)
            # «تنقذ» ends in z (tin-qiz), never s/S
            if bt.endswith("نقذ") and j<len(_per) and _per[j] and _per[j][-1] not in ("z","Z","zz"):
                r["bad"]=list(r["bad"])+[bt]; print("   final z missing:",bt," ".join(_per[j]),flush=True)
            # moaz Dec 17 (T003): رسمي is a LIGHT seen; the ر must not pull it to ص (reject phone S)
            if FT.bare(bt) in LIGHT_S and j<len(_per) and "S" in _per[j]:
                r["bad"]=list(r["bad"])+[bt]; print("   emphatic ص in light-س word:",bt," ".join(_per[j]),flush=True)
        for k2 in range(len(wv)-1):
            if (FT.bare(wv[k2][0]).strip("؟!.،…"),FT.bare(wv[k2+1][0]).strip("؟!.،…")) in SEP_PAIR:
                _d=sep_dip(p,wv,k2)
                if _d>SEP_MAX:
                    r["bad"]=list(r["bad"])+[FT.bare(wv[k2+1][0])]; print(f"   no break between {wv[k2][0]} and {wv[k2+1][0]} (dip {_d:.2f} > {SEP_MAX})",flush=True)
        if any(light_r_word(t,tg[j] if j<len(tg) else "") or FT.bare(t).strip("؟!.،…") in OPEN_A for j,t in enumerate(toks)):
            try:
                import eg_emph as _E
                _fv=_E.vowel_f2(p,tg,who=="E"); _ref=_E.VOICE_REF["Mariam" if who=="E" else "Mohammed"]
                for j,t in enumerate(toks):
                    if FT.bare(t).strip("؟!.،…") in OPEN_A:
                        _hc=[hc for wi,cls,hc,f,nb in _fv if wi==j and cls=="A"]
                        if not _hc or _hc[0]!="A":
                            r["bad"]=list(r["bad"])+[FT.bare(t).strip("؟!.،…")]; print("   «مَدّ» fatha not open:",t,_hc,flush=True)
                    if not light_r_word(t,tg[j] if j<len(tg) else ""): continue
                    _fs=[f for wi,cls,hc,f,nb in _fv if wi==j and cls=="A" and f]
                    if FT.bare(t).strip("؟!.،…") not in LIGHT_R: _fs=[f for wi,cls,hc,f,nb in _fv if wi==j and cls=="A" and f and "R" in nb][-1:]   # غرق: the fatha after ر
                    elif _fs and FT.bare(t).strip("؟!.،…") not in ("رسمي","ورسمي","رسميا"): _fs=[min(_fs)]   # الجزاير: the weakest fatha decides
                    if not _fs or _fs[0]/_ref<LIGHT_MIN:
                        r["bad"]=list(r["bad"])+[FT.bare(t).strip("؟!.،…")]
                        print("   light ر said heavy:",t,(round(_fs[0]/_ref,2) if _fs else "no fatha"),"<",LIGHT_MIN,flush=True)
            except Exception as e: print("light_r:",e,flush=True)
        same=[]
        if TREF and str(i) in TREF:          # the critical listener: every word against moaz's recording of this line
            tw=TWIN.compare(TREF[str(i)]["clip"],TREF[str(i)]["words"],p)
            same=[(tg[j],x["top"]) for j,x in enumerate(tw) if j<len(tg) and x["d"] is not None and (x["d"]>=0.14 or x["top"]>=0.38)]
            heavy_bad=[]                                   # his own recording is the judge of heavy/light here
            sfl=[f for f in sfl if f[2] not in ("not_like_moaz","vowel_rare")]   # the twin replaces the word-bank guesses
        elif LREF and str(i) in LREF:
            perV,_=fs_gate.split_words(tg,syms)
            same=[(tg[j],round(fs_gate.dist(fs_gate.vsig(perV[j]),fs_gate.vsig(h)),1)) for j,h in enumerate(LREF[str(i)]["he"]) if j<len(perV)]
            same=[x for x in same if x[1]>=1.0]
        fd=[]
        if ABANK:                            # vowel listener: each word's resonance track against his recordings of that word
            fd=[(tg[j],ABANK.word(p,wv[j][1],wv[j][2],toks[j])) for j in range(min(len(tg),len(wv)))]
            fdt=[toks[j] for j,x in enumerate(fd) if x[1] is not None]; fd=[x for x in fd if x[1] is not None]
            same=same+[x for x,t in zip(fd,fdt) if x[1]>=ABANK.limit(t)]
        if SSL:
            sd=SSL.line(code,i,p,wv)
            if sd is not None: same=same+[(w,d) for w,d in sd if d>=SSL.LIMIT]
        score=3*len(r["bad"])+3*sum(1 for f in sfl if f[2] in HARD)+sum(1 for f in sfl if f[2] not in HARD)+3*len(heavy_bad)+2*len(pz)+2*len(hes)+5*bool(voice_bad)+(2 if (TREF or ABANK or SSL) else 1)*len(same)+(round(sum(x[1] for x in fd)/max(1,len(fd)),2) if fd else 0)
        cands.append(dict(k=k,path=p,score=score,ear_bad=r["bad"],sound=[f[1:] for f in sfl],pauses=pz,voice_bad=voice_bad,same=same,vowel=fd,heavy_bad=[w for w,_ in heavy_bad],hes=[h[2] for h in hes],
                          unref=[tg[j] for j in unref],heard=r["heard"],phones=" ".join(syms),ipa=ph,words=wv,say=say))
        if not _jd: print(f"   time: synth {_ts:.0f} s, trim {_t1-_t0-_ts:.0f} s, checks {time.time()-_t1:.0f} s",flush=True)   # T003 L1/L3/L6 took 18 min a take on GH (Dec 17): find where
        print(f"[{i}] take {k}: score={score} ear={r['bad']} sound={[ (f[1],f[2]) for f in sfl]} pauses={[(z['after'],z['gap']) for z in pz]} voice={'OK' if not voice_bad else 'DRIFT'} heavy={[w for w,_ in heavy_bad]} same={same} hes={[h[2][:22] for h in hes]}",flush=True)
        if os.path.exists(raw): os.remove(raw)
        if score<2 and not os.environ.get("FS_KEEP_CANDS"): break
        # moaz Dec 19 20:23Z ("optimize so it runs faster"): a whole-line re-voice made all K=40 takes (~1 min each)
        # even when the first ones were clean. FS_LINE_MIN_CLEAN = stop once that many takes pass every blocking check.
        if not SWAPW and os.environ.get("FS_LINE_MIN_CLEAN"):
            if not r["bad"] and not heavy_bad and not voice_bad and not any(f[2] in HARD for f in sfl):
                nclean+=1
                if nclean>=int(os.environ["FS_LINE_MIN_CLEAN"]):
                    print(f"[{i}] {nclean} fully clean takes by take {k}: enough, no more takes",flush=True); break
        if SWAPW:
            _ok={(fs_ear.norm(x.rsplit(":",1)[0]),x.rsplit(":",1)[1]) for x in os.environ.get("FS_SWAP_SOFT_OK","").split("|") if ":" in x}
            _fl={fs_ear.norm(w) for w in r["bad"]}|{fs_ear.norm(f[1]) for f in sfl if f[2] in HARD or (fs_ear.norm(f[1]),f[2]) not in _ok}|{fs_ear.norm(w) for w,_ in heavy_bad}
            _sw=[j for j,t in enumerate(toks) if fs_ear.norm(FT.bare(t).strip("؟!.،…")) in {fs_ear.norm(x) for x in SWAPW}]   # ctx spellings (إِللِّي) still match the named word
            if _sw and not voice_bad and not any(fs_ear.norm(toks[j]) in _fl or fs_ear.norm(tg[j]) in _fl for j in _sw):
                nclean+=1
                if nclean>=int(os.environ.get("FS_SWAP_MIN_CLEAN","1")):
                    print(f"[{i}] swap word(s) said clean in take {k}: no more donor takes needed",flush=True); break
        badw={fs_ear.norm(w) for w in r["bad"]}|{fs_ear.norm(f[1]) for f in sfl}|{fs_ear.norm(x[0]) for x in same if (TREF or ABANK or x[1]>=1.3)}|{fs_ear.norm(w) for w,_ in heavy_bad}
        for j,t in enumerate(toks):
            if PLAIN: break
            if FT.lex_key(t) in FT.FIRST_MODE: continue      # moaz ruled on this spelling: re-roll the take, never respell (Dec 13: a flip fed «وَاحْدَة» and lost the alif)
            if FT.lex_key(t) in LOCKED: continue      # moaz-accepted spelling: never cycled (Dec 14: «الكوباية» went weird when it was)
            if fs_ear.norm(t) in badw or fs_ear.norm(tg[j]) in badw: modes[j]=FT.next_mode(modes[j],FT.lex_key(t))
    best=min(cands,key=lambda c:(c["score"],c["k"]))
    os.replace(best["path"],f"{OUT}/L{i:02d}.wav")
    for c in cands:
        if os.environ.get("FS_KEEP_CANDS") and os.path.exists(c["path"]):      # fs_swap: keep every take + its checks
            json.dump({k:v for k,v in c.items()},open(c["path"].replace(".wav",".json"),"w"),ensure_ascii=False,indent=0); continue
        if os.path.exists(c["path"]): os.remove(c["path"])
    best.update(i=i,text=text,takes=len(cands),sec=round(time.time()-t0),all_scores=[c["score"] for c in cands])
    best["model"]=(ME if who=="E" else MODEL) or "stock"   # provenance: which voice model made this take
    json.dump(best,open(f"{OUT}/L{i:02d}.json","w"),ensure_ascii=False,indent=1)
    print(f"   => line {i}: score={best['score']} takes={len(cands)} {best['sec']}s unref={best['unref']}",flush=True)
print("VOICEDONE",flush=True)
