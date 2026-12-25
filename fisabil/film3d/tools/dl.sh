id=$1;n=$2;[ -f /tmp/film/z/$n.ok ] && exit 0
gh api repos/moazgamalmohamed/beyond-obvious/actions/artifacts/$id/zip > /tmp/film/z/$n.zip && unzip -qo /tmp/film/z/$n.zip -d /tmp/film/fr2 && touch /tmp/film/z/$n.ok && rm /tmp/film/z/$n.zip
