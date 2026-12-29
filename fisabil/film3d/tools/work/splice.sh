# splice.sh CODE RUN[,RUN2] FILMDIR SCENE.py NN : put redrawn whole shots into a finished scene without its old frames (last run wins; all shots the runs hold).
# Only the new frames are finished (captions etc.), then exchanged for the same frame numbers of the stored scene; the sound is copied. The old one stays as full_old.mp4.
cd /home/user/film3d; C=$1; D=/tmp/film/$C; S=/tmp/film/${C}s; mkdir -p $S/fr $D; T=/mnt/project-files/samples/fs_films_msa/$3/scene$5.mp4
[ -f $D/full_old.mp4 ] || cp $T $D/full_old.mp4
R=repos/moazgamalmohamed/beyond-obvious/actions
for W in ${2//,/ }; do gh api "$R/runs/$W/artifacts?per_page=100" --jq ".artifacts[]|select(.name|startswith(\"m-$C-\"))|.id" | while read i; do
 gh api $R/artifacts/$i/zip > $S/a.zip </dev/null && unzip -qo $S/a.zip -d $S/fr </dev/null || echo "BAD PART $i"; rm -f $S/a.zip; done; done
python3 /tmp/tween.py $S/fr 2>&1 | tail -1; python3 /tmp/tools/recolor.py $C $S/fr
G=$(python3 -c '
import glob,sys,os
r=[]
for f in sorted(int(os.path.basename(p)[2:7]) for p in glob.glob(sys.argv[1]+"/c_*.png")):
    if r and r[-1][1]==f: r[-1][1]=f+1
    else: r.append([f,f+1])
print(" ".join(f"{a}:{b}" for a,b in r))' $S/fr); echo "$C shots $G"
python3 /tmp/film/K1/fin.py $4 $D/final/timeline.json $S/fr $D/sound.wav $S/new.mkv || exit 1
python3 - "$C" "$G" <<'P' || exit 1
import subprocess,sys
C=sys.argv[1]; D=f"/tmp/film/{C}"; R=[tuple(map(int,x.split(":"))) for x in sys.argv[2].split()]
nb=lambda p:int(subprocess.run(["ffprobe","-v","error","-count_packets","-select_streams","v","-show_entries","stream=nb_read_packets","-of","csv=p=0",p],capture_output=True,text=True).stdout.strip().strip(","))
old,new=nb(D+"/full_old.mp4"),nb(f"/tmp/film/{C}s/new.mkv"); want=sum(b-a for a,b in R)
print("old",old,"new",new,"want",want)
R=[(a,min(b,old)) for a,b in R if a<old]
if new<want-2: sys.exit("new part too short")
f=[];p=k=n=0
def add(s,a,b):
    global n
    f.append(f"[{s}:v]trim=start_frame={a}"+(f":end_frame={b}" if b else "")+f",setpts=PTS-STARTPTS[v{n}]"); n+=1
for a,b in R:
    if a>p: add(0,p,a)
    add(1,k,k+b-a); k+=b-a; p=b
if p<old: add(0,p,None)
g=";".join(f)+";"+"".join(f"[v{i}]" for i in range(n))+f"concat=n={n}:v=1,fps=24[v]"
sys.exit(subprocess.run(["ffmpeg","-v","error","-y","-i",D+"/full_old.mp4","-i",f"/tmp/film/{C}s/new.mkv","-filter_complex",g,"-map","[v]","-map","0:a","-c:v","libx264","-crf","16","-preset","medium","-pix_fmt","yuv420p","-c:a","copy","-movflags","+faststart",D+"/full.mp4"]).returncode)
P
a=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $D/full_old.mp4); b=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $D/full.mp4); echo "frames $a $b"; [ "$a" = "$b" ] || exit 1
cp $D/full.mp4 $T; x=$(ffmpeg -v error -i $D/full.mp4 -c copy -f md5 - </dev/null); y=$(ffmpeg -v error -i $T -c copy -f md5 - </dev/null); [ "$x" = "$y" ] || exit 1
find $S/fr -type f -delete; echo "splice $C done"
