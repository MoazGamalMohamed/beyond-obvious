cd /home/user/anim; export NODE_PATH=$(npm root -g)
for n in $@; do rm -rf /tmp/tz$n; mkdir -p /tmp/tz$n; timeout 200 bash stlt.sh tease$n ep$n tl_mock.json /tmp/tz$n "0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17" ".6" .3 > /tmp/tz$n.log 2>&1; /home/user/voice/v/bin/python /tmp/mont.py /tmp/tz$n.jpg 9 210 /tmp/tz$n/*.jpg; done
