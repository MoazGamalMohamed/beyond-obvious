# fj.sh LETTER N : join 15 scenes of film N, put the clean mixes under the picture, write the final file (<500 MiB) -> /tmp/film/filmN_up.mp4 (~15 min). Then copy to storage and compare md5.
cd /tmp/film; L=$1; N=$2; for i in 0{1..9} 1{0..5}; do echo "file '/tmp/film/$L$i/full.mp4'"; done > l$N.txt
ffmpeg -y -v error -f concat -safe 0 -i l$N.txt -c copy film$N.mp4; python3 /tmp/tools/refilm.py /tmp/film/film$N.mp4 /tmp/film/film${N}_clean.mp4 $(for i in 0{1..9} 1{0..5}; do echo $L$i; done); rm -f film$N.mp4
E="-fps_mode cfr -r 24 -c:v libx264 -preset medium -b:v ${BV:-6450k} -maxrate 14M -bufsize 20M -passlogfile f${N}p"
ffmpeg -y -v error -i film${N}_clean.mp4 -an $E -pass 1 -f null - </dev/null && ffmpeg -y -v error -i film${N}_clean.mp4 $E -pass 2 -pix_fmt yuv420p -c:a copy -movflags +faststart film${N}_up.mp4 </dev/null; echo ok
