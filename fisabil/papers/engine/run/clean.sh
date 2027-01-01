# clean.sh BLD LNN JOB : after a film was delivered: remove its local copies; empty folders keep get.sh from fetching the takes again
cd /home/user/work; rm -rf film_$1 eng/fb_$1 mix_$1.wav stage/$2/$2_video.mp4 stage/$2_build* eng/tmp$1/lines_[0-9]; for i in voice3/dl/$3-*; do rm -rf $i; mkdir $i; done; df -h / | tail -1
