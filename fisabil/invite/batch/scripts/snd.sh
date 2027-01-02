cd /home/user/inv; n=$1; python3 L/autocue.py $n && set -- $(python3 -c "
M=['Inspired 4','Clean_Soul 2','Thinking_Music 3','Long_Note_Two 2','Dreams_Become_Real 4'];print(M[$n%5])")
/tmp/w/vv/bin/python mixs.py mix$n.json fin$n mus/$1.mp3 $2 film/$n.wav cue$n.py; sh join.sh r$n $PWD/film/$n.wav $PWD/film/FS-E$n.mp4; rm -f film/$n.wav; echo "FILM $n"
