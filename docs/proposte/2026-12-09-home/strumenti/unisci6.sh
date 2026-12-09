#!/bin/bash
# Nota: i file di partenza non sono nel repository perché troppo grandi: gen-o1.mp4 e gen-v1.mp4 (i due spezzoni fatti con
# Higgsfield per il filmato v5, restano anche nella libreria Higgsfield dello studio) e mez-c.mkv / mez-m.mkv (il filmato v4
# quasi senza perdita). Per il v6 non è stato generato niente di nuovo: sono gli stessi spezzoni, tagliati in modo diverso.
# - dello spezzone generato uso solo i primi 16 fotogrammi (le linee che si accendono), rallentati a 0,8 volte: 0,8 secondi;
# - del filmato v4 uso dal fotogramma 24 in poi: fino al 160 (camera ferma, la casa si costruisce) a 1,2 volte la velocità,
#   dal 160 alla fine (ci si avvicina e si entra in casa) alla velocità di prima;
# - Higgsfield restituisce l'immagine appena allungata (misurato con allinea.py): allungo allo stesso modo il resto,
#   così alla giunta non si vede nessuno scatto;
# - risultato: 178 fotogrammi a 30 al secondo, 5,9 secondi.
# Filmato v6: sul foglio le linee del disegno si accendono (inizio dello spezzone nuovo, senza la casa che si alza),
# poi una dissolvenza di 0,3 secondi porta subito al cantiere. La costruzione va a 1,2 volte la velocità; il finale
# (dall'avvicinamento alla casa in poi) resta alla velocità di prima.
# uso: unisci6.sh <c|m>   (c = orizzontale, m = verticale)
cd "$(dirname "$0")"
o=$1
if [ "$o" = c ]; then gen=gen-o1.mp4; adatta="scale=1920:1092:flags=lanczos,crop=1920:1080:0:6"; else gen=gen-v1.mp4; adatta="scale=1084:1920:flags=lanczos,crop=1080:1920:3:0"; fi
ffmpeg -v error -y -i $gen -i mez-$o.mkv -filter_complex "
[0:v]trim=end_frame=16,setpts=PTS/0.8,fps=30,format=yuv420p,settb=AVTB[a];
[1:v]split[x][y];
[x]trim=start_frame=24:end_frame=160,setpts=(PTS-STARTPTS)/1.2,fps=30,$adatta,format=yuv420p,settb=AVTB[b1];
[y]trim=start_frame=160,setpts=PTS-STARTPTS,fps=30,$adatta,format=yuv420p,settb=AVTB[b2];
[b1][b2]concat=n=2:v=1,settb=AVTB,setpts=N/30/TB[b];
[a][b]xfade=transition=fade:duration=0.3:offset=0.5[v]" -map "[v]" -an -c:v libx264 -preset fast -crf 10 -pix_fmt yuv420p mez6-$o.mkv
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 mez6-$o.mkv
