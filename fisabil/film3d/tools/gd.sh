ls_(){ curl -sL "https://drive.google.com/embeddedfolderview?id=$1" | grep -oE 'entry-[A-Za-z0-9_-]+|flip-entry-title">[^<]+' | sed 's/^entry-//;s/^flip-entry-title">//' | paste - - ; }
