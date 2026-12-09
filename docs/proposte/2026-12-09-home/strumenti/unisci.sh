#!/bin/bash
# Nota: i file di partenza non sono nel repository perché troppo grandi: gen-o1.mp4 e gen-v1.mp4 (i due spezzoni fatti con
# Higgsfield, restano anche nella libreria Higgsfield dello studio) e mez-c.mkv / mez-m.mkv (il filmato v4 quasi senza perdita).
# Mette lo spezzone nuovo (il disegno che si alza dal foglio e atterra sul terreno) al posto dei primi 0,9 secondi del filmato.
# uso: unisci.sh <c|m>   c = orizzontale (computer), m = verticale (telefono)
# - lo spezzone generato dura 4,24 s a 25 fotogrammi: lo porto a 1,6 volte la velocità e a 30 fotogrammi (2,65 s);
# - il resto del filmato parte dal fotogramma 27 (0,9 s), lo stesso dato a Higgsfield come immagine di arrivo;
# - Higgsfield restituisce l'immagine appena allungata (1,1 % in altezza nell'orizzontale, 0,4 % in larghezza nel verticale,
#   misurato con allinea.py): allungo allo stesso modo il resto, così alla giunta non si vede nessuno scatto;
# - dissolvenza di 0,2 s sulla giunta.
set -e
cd "$(dirname "$0")"
o=$1
if [ "$o" = c ]; then gen=gen-o1.mp4; adatta="scale=1920:1092:flags=lanczos,crop=1920:1080:0:6"; else gen=gen-v1.mp4; adatta="scale=1084:1920:flags=lanczos,crop=1080:1920:3:0"; fi
ffmpeg -v error -y -i $gen -i ../../veloce/mez-$o.mkv -filter_complex \
 "[0:v]setpts=PTS/1.6,fps=30,format=yuv420p,settb=AVTB[a];[1:v]trim=start_frame=27,setpts=PTS-STARTPTS,$adatta,fps=30,format=yuv420p,settb=AVTB[b];[a][b]xfade=transition=fade:duration=0.2:offset=2.4333[v]" \
 -map "[v]" -an -c:v libx264 -preset fast -crf 10 -pix_fmt yuv420p mez5-$o.mkv
ffprobe -v error -count_frames -show_entries stream=nb_read_frames,width,height,r_frame_rate -show_entries format=duration -of default=nw=1 mez5-$o.mkv | tr '\n' ' '; echo
