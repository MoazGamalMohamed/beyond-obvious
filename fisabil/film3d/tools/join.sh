# final join: stream copy of 12 scenes
cd /tmp/film; for c in K1 M002 M003 M004 M005 M006 M007 M008 M009 M010 M011 M012; do echo "file '/tmp/film/$c/full.mp4'"; done > list.txt
ffmpeg -y -v error -f concat -safe 0 -i list.txt -c copy film1.mp4 && ffprobe -v error -show_entries format=duration,size film1.mp4
