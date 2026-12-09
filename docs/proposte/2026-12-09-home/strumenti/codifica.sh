#!/bin/bash
# Nota: i file di partenza non sono nel repository perché troppo grandi: gen-o1.mp4 e gen-v1.mp4 (i due spezzoni fatti con
# Higgsfield, restano anche nella libreria Higgsfield dello studio) e mez-c.mkv / mez-m.mkv (il filmato v4 quasi senza perdita).
# Salva il filmato nuovo (v5) nei tre livelli di qualità e nei due formati, con le stesse impostazioni del v4.
# uso: codifica.sh <c|m> <av1|h264> <alta|media|leggera>
cd "$(dirname "$0")"; mkdir -p out5
o=$1; k=$2; t=$3
if [ "$o" = c ]; then n=orizzontale; sc=1280:720; else n=verticale; sc=720:1280; fi
case $t in
  alta)    out=out5/presentazione-$n-v5-$k.mp4;         vf=null; crfa=32; crfh=21 ;;
  media)   out=out5/presentazione-$n-v5-media-$k.mp4;   vf=null; crfa=40; crfh=28 ;;
  leggera) out=out5/presentazione-$n-v5-leggera-$k.mp4; vf="scale=$sc:flags=lanczos"; crfa=50; crfh=29 ;;
esac
case $k in
  av1)  ffmpeg -v error -y -i mez5-$o.mkv -an -vf $vf -c:v libsvtav1 -preset 4 -crf $crfa -g 256 -pix_fmt yuv420p -svtav1-params tune=0:enable-overlays=1:scd=0:hierarchical-levels=3 -movflags +faststart $out 2>/dev/null ;;
  h264) ffmpeg -v error -y -i mez5-$o.mkv -an -vf $vf -c:v libx264 -preset veryslow -crf $crfh -pix_fmt yuv420p -profile:v high -level 4.0 -g 256 -keyint_min 256 -sc_threshold 0 -movflags +faststart $out ;;
esac
r=$(ffmpeg -v info -i $out -i mez5-$o.mkv -lavfi "[1:v]$vf[r];[0:v]settb=AVTB,setpts=N/30/TB[a];[r]settb=AVTB,setpts=N/30/TB[b];[a][b]psnr" -f null - 2>&1 | grep -o "average:[0-9.]* min:[0-9.]*")
echo "$out $(stat -c %s $out) $r" >> codifica.txt
