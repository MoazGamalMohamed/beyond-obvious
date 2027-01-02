# new.sh EN : working folder of a new film, from film 12's scripts; shared recording of line 90
cd /home/user/work/eng; E=$1; mkdir -p tmp$E/v tmp$E/t0 tmp$E/l0 tmp$E/takes; for f in rec.sh mark.sh chain.sh clock.sh; do sed "s/E12/$E/g" tmpE12/$f > tmp$E/$f; done; cp -n tmpE12/v/* tmp$E/v/ 2>/dev/null; cp tmpE17/cards.json tmpE17/sim.json tmp$E/; touch tmp$E/READY3; ls tmp$E tmp$E/v | tr '\n' ' '
