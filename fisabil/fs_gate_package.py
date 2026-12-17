import sys, os, json
import numpy as np, soundfile as sf
SRC=sys.argv[1]; OUT=sys.argv[2]; CODE=sys.argv[3]; os.makedirs(OUT,exist_ok=True)
lines=[];words=[];mix=[];unref=[];n=0
while os.path.exists(f"{SRC}/L{n:02d}.json"):
    j=json.load(open(f"{SRC}/L{n:02d}.json")); a,sr=sf.read(f"{SRC}/L{n:02d}.wav",dtype="float32")
    o=f"{OUT}/{CODE}_{n:02d}.wav"; sf.write(o,a,sr); words.append(j["words"])
    lines.append(dict(i=n,text=j["text"],wav=o,dur=round(len(a)/sr,2),passed=j["score"]==0,takes=j.get("takes",j.get("k")),
        letters_bad=j["ear_bad"],sound_flags=j["sound"],pauses=j.get("pauses",[]),not_read_by_moaz=j.get("unref",[])))
    unref+=j.get("unref",[])
    mix+=[a,np.zeros(int((0.45 if j["text"].rstrip().endswith(("؟",".","!")) else 0.3)*sr),np.float32)]; n+=1
json.dump(words,open(f"{OUT}/{CODE}_words.json","w"),ensure_ascii=False)
json.dump(lines,open(f"{OUT}/{CODE}_lines.json","w"),ensure_ascii=False,indent=1)
y=np.concatenate(mix); y=y/np.abs(y).max()*0.89; sf.write(f"{OUT}/narration.wav",y,sr)
u=sorted(set(unref)); print("lines",n,"passed",sum(l["passed"] for l in lines),"dur",round(len(y)/sr,1),"unref",len(u)); print(" ".join(u))
