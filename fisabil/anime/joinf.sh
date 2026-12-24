# joinf.sh SEGDIR mix.wav OUT.mp4 TL.json : join finished groups with the sound, check length and loudness
cd /home/user/anim; ls $1/*.lock 2>/dev/null && { echo "still drawing"; exit 1; }
sed "s#file '#file '/home/user/anim/$1/#" $1/list.txt > /tmp/j_$1.txt; ffmpeg -v error -y -f concat -safe 0 -i /tmp/j_$1.txt -i $2 -map 0:v -map 1:a -c:v copy -c:a aac -b:a ${5:-256k} -movflags +faststart ${6:-} $3
python3 - "$3" "$4" <<'P'
import subprocess,sys,json,re
f,t=sys.argv[1:3];e=json.load(open(t))['end'];n=int(re.findall(r'\d+',subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout)[0]);r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-map','0:a','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,text=True).stderr
print(f,'frames',n,'timeline',round(e*24),'I',re.findall(r'I:\s+(-[\d.]+)',r)[-1],'peak',re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1])
P
