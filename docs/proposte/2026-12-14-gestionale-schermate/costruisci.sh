#!/bin/sh
# Costruisce le pagine della proposta: una cartella per schermata, con kit.css e kit.js accanto.
cd "$(dirname "$0")"
while IFS='|' read -r n titolo cerca; do
  [ -f "s/$n.js" ] || continue
  mkdir -p "$n"; cp kit.css kit.js "$n/"
  { printf '<!DOCTYPE html>\n<html lang="it">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>%s</title>\n<meta name="claude:search" content="%s">\n' "$titolo" "$cerca"
    printf '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500&family=Raleway:wght@400;600&display=swap" rel="stylesheet">\n<link rel="stylesheet" href="kit.css">\n</head>\n<body>\n<script src="kit.js"></script>\n<script>\n'
    cat "s/$n.js"; printf '</script>\n</body>\n</html>\n'; } > "$n/index.html"
done < elenco.txt
