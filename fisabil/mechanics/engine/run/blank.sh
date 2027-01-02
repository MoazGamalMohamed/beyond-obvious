# blank.sh FILM : where the picture stands still and dark (an empty board) for more than 3.5 s
ffmpeg -v info -skip_frame nokey -i $1 -vf "crop=iw:ih*0.84:0:ih*0.1,scale=320:-1,signalstats,metadata=print:key=lavfi.signalstats.YMAX:file=-" -an -f null - 2>/dev/null | paste - - | sed -E 's/.*pts_time:([0-9.]+).*YMAX=([0-9]+).*/\1 \2/' 
