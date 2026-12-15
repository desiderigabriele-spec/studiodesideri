#!/bin/bash
# Salva il filmato v8 (181 fotogrammi, 6,03 secondi) a 1080, in due formati, e le quattro immagini di inizio e fine.
# Rispetto al v7 (AV1 a 35, H.264 a 23) ci sono due cambi:
#  1. una nitidezza leggera (filtro cas=0.5) per ridare un po' del dettaglio fine che il filmato di partenza ha già morbido;
#  2. una compressione meno forte (AV1 da 35 a 27, H.264 da 23 a 18), con un tetto di peso per file:
#     se il file lo supera, il CRF sale di 1 e si riprova.
# Il PSNR (scritto in codifica8.txt) è misurato rispetto al master con lo stesso filtro cas.
# uso: codifica8.sh <c|m> <av1|h264>     oppure     codifica8.sh <c|m> foto
# I master stanno nella cartella MASTER (di default quella di lavoro); il risultato va in ../film/
cd "$(dirname "$0")"; mkdir -p ../film
MASTER=${MASTER:-/tmp/claude-0/s/743579053723/scratchpad/home/hf}
CAS=${CAS:-0.5}
o=$1; k=$2
if [ "$o" = c ]; then n=orizzontale; else n=verticale; fi
m=$MASTER/mez7-$o.mkv
# tetto di peso in byte e CRF di partenza
case $o-$k in
  c-av1)  tetto=6000000; crf=27 ;;
  m-av1)  tetto=5500000; crf=27 ;;
  c-h264) tetto=9000000; crf=18 ;;
  m-h264) tetto=8000000; crf=18 ;;
esac

if [ "$k" = foto ]; then
  # primo e ultimo fotogramma, grandezza piena, WebP sotto i 250 KB
  for q in inizio fine; do
    if [ $q = inizio ]; then sel="select=eq(n\,0)"; else sel="select=eq(n\,180)"; fi
    out=../film/$q-$n-v8.webp
    for qual in 90 85 80 75 70 65 60 55 50; do
      ffmpeg -v error -y -i $m -vf "cas=$CAS,$sel" -frames:v 1 -c:v libwebp -quality $qual -compression_level 6 $out
      [ $(stat -c %s $out) -lt 250000 ] && break
    done
    echo "$out $(stat -c %s $out) qualita=$qual" >> codifica8.txt
  done
  exit 0
fi

out=../film/presentazione-$n-v8-$k.mp4
while true; do
  case $k in
    av1)  ffmpeg -v error -y -i $m -vf cas=$CAS -an -c:v libsvtav1 -preset 4 -crf $crf -g 181 -pix_fmt yuv420p -svtav1-params tune=0:enable-overlays=1:scd=0:hierarchical-levels=3 -movflags +faststart $out 2>/dev/null ;;
    h264) ffmpeg -v error -y -i $m -vf cas=$CAS -an -c:v libx264 -preset veryslow -crf $crf -pix_fmt yuv420p -profile:v high -level 4.1 -g 181 -keyint_min 181 -sc_threshold 0 -movflags +faststart $out ;;
  esac
  [ $(stat -c %s $out) -le $tetto ] && break
  crf=$((crf+1))
done
r=$(ffmpeg -v info -i $out -i $m -lavfi "[1:v]cas=$CAS[b0];[0:v]settb=AVTB,setpts=N/30/TB[a];[b0]settb=AVTB,setpts=N/30/TB[b];[a][b]psnr" -f null - 2>&1 | grep -o "average:[0-9.]* min:[0-9.]*")
echo "$out $(stat -c %s $out) crf=$crf $r" >> codifica8.txt
