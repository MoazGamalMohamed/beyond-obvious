# end.sh SCENE.py CODE NAME : assemble, sheet, loudness, flicker
cd /home/user/film3d; D=/tmp/film/$2; python3 -c "
import glob,os,json
s={int(os.path.basename(p)[2:7]) for p in glob.glob('$D/fr/c_*.png')};print(len(s),max(s),[i for i in range(max(s)+1) if i not in s][:9],json.load(open('$D/final/timeline.json'))['end']*24)"
python3 /tmp/film/K1/fin.py $1 $D/final/timeline.json $D/fr $D/sound.wav $D/full.mp4 2>&1 | tail -3
cd $D; rm -rf v; mkdir v; N=$(ffprobe -v error -show_entries format=duration -of csv=p=0 full.mp4); ffmpeg -v error -i full.mp4 -vf "fps=30/$N,scale=512:-1,tile=5x6" -frames:v 1 v/s.jpg; ffmpeg -hide_banner -i full.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -A14 Summary | grep "I:\|Peak:"
python3 - $D <<'P'
import subprocess,sys,numpy as np
r=subprocess.run(f"ffmpeg -v error -i {sys.argv[1]}/full.mp4 -vf scale=96:54,format=gray -f rawvideo -",shell=True,capture_output=True).stdout
a=np.frombuffer(r,np.uint8).reshape(-1,54,96).astype(float);d=np.abs(np.diff(a,axis=0)).mean((1,2));s=np.abs(a[2:]-a[:-2]).mean((1,2))
print('frames',len(a),'flicker',[(i+1,round(d[i],1),round(d[i+1],1),round(s[i],1)) for i in range(len(s)) if min(d[i],d[i+1])>3 and s[i]<.5*min(d[i],d[i+1])])
P
