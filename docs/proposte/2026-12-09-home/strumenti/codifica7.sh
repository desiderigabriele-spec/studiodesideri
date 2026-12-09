#!/bin/bash
# Salva il filmato v7 (181 fotogrammi, 6,03 secondi) in due livelli, tutti e due a 1080, e in due formati.
# Rispetto al v6 l'alta è compressa un filo di più (AV1 da 32 a 35, H.264 da 21 a 23): confrontati i fotogrammi a
# grandezza piena il 9 dicembre 2026, a occhio non cambia niente; la misura (PSNR) è scritta in codifica7.txt.
# uso: codifica7.sh <c|m> <av1|h264> <alta|media>
cd "$(dirname "$0")"; mkdir -p out7
o=$1; k=$2; t=$3
if [ "$o" = c ]; then n=orizzontale; else n=verticale; fi
case $t in
  alta)  out=out7/presentazione-$n-v7-$k.mp4;       crfa=35; crfh=23 ;;
  media) out=out7/presentazione-$n-v7-media-$k.mp4; crfa=40; crfh=28 ;;
esac
case $k in
  av1)  ffmpeg -v error -y -i mez7-$o.mkv -an -c:v libsvtav1 -preset 4 -crf $crfa -g 181 -pix_fmt yuv420p -svtav1-params tune=0:enable-overlays=1:scd=0:hierarchical-levels=3 -movflags +faststart $out 2>/dev/null ;;
  h264) ffmpeg -v error -y -i mez7-$o.mkv -an -c:v libx264 -preset veryslow -crf $crfh -pix_fmt yuv420p -profile:v high -level 4.0 -g 181 -keyint_min 181 -sc_threshold 0 -movflags +faststart $out ;;
esac
r=$(ffmpeg -v info -i $out -i mez7-$o.mkv -lavfi "[0:v]settb=AVTB,setpts=N/30/TB[a];[1:v]settb=AVTB,setpts=N/30/TB[b];[a][b]psnr" -f null - 2>&1 | grep -o "average:[0-9.]* min:[0-9.]*")
echo "$out $(stat -c %s $out) $r" >> codifica7.txt
