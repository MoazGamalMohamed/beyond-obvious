# retint.sh CODE SHOT CURVE FILMDIR NN : recolor.py on one shot (0 = the first) of a finished scene; same length, the sound is copied
C=$1; D=/tmp/film/$C; S=/tmp/film/${C}r; rm -rf $S; mkdir -p $S
read A B < <(python3 -c "
import json,math;s=[x['t0'] for x in json.load(open('$D/shots.json'))['shots']]+[1e6];print(math.ceil(s[$2]*24-1e-6),math.ceil(s[$2+1]*24-1e-6))")
ffmpeg -v error -y -i $D/full.mp4 -vf "trim=start_frame=$A:end_frame=$B,setpts=PTS-STARTPTS" -start_number 0 -fps_mode passthrough $S/c_%05d.png </dev/null
python3 /tmp/tools/recolor.py $3 $S; echo "$C frames $A $B: $(ls $S | grep -c png)"
ffmpeg -v error -y -i $D/full.mp4 -framerate 24 -i $S/c_%05d.png -filter_complex "[0:v]trim=end_frame=$A,setpts=PTS-STARTPTS[a];[1:v]format=yuv420p,setpts=PTS-STARTPTS[b];[0:v]trim=start_frame=$B,setpts=PTS-STARTPTS[c];[a][b][c]concat=n=3:v=1,fps=24[v]" -map "[v]" -map 0:a -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p -c:a copy -movflags +faststart $S.mp4 </dev/null
n(){ ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $1; }; echo "frames $(n $D/full.mp4) $(n $S.mp4)"
[ "$(n $D/full.mp4)" = "$(n $S.mp4)" ] && mv $S.mp4 $D/full.mp4 && cp $D/full.mp4 /mnt/project-files/samples/fs_films_msa/$4/scene$5.mp4 && rm -rf $S && echo ok
