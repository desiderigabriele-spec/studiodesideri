#!/bin/bash
# Filmato v7: torna il «trasferimento». Sul foglio le linee del disegno si accendono, la casa di luce si alza dal foglio,
# vola sul terreno e si posa; poi il cantiere, la casa finita e l'ingresso in salotto.
# Nota: i file di partenza non sono nel repository perché troppo grandi: gen-o1.mp4 e gen-v1.mp4 (i due spezzoni fatti con
# Higgsfield per il filmato v5, restano anche nella libreria Higgsfield dello studio) e mez-c.mkv / mez-m.mkv (il filmato v4
# quasi senza perdita). Per il v7 non è stato generato niente di nuovo: sono gli stessi spezzoni, montati in modo diverso.
# - spezzone generato (106 fotogrammi a 25 al secondo): i primi 12 (le linee che si accendono) a 1,25 volte la velocità,
#   il resto (la casa di luce che si alza, vola e si posa) a 2,2 volte: in tutto 2,1 secondi (nel v5 erano 2,65);
# - filmato v4 dal fotogramma 27 (lo scavo, la stessa immagine data a Higgsfield come arrivo): fino al 160 (camera ferma,
#   la casa si costruisce) a 1,8 volte la velocità (nel v6 era 1,2: la costruzione dura 2,5 secondi invece di 3,8, così il filmato intero
#   resta di 6 secondi anche con il trasferimento); dal 160 alla fine (ci si avvicina e si entra in casa) alla velocità di prima;
# - Higgsfield restituisce l'immagine appena allungata (misurato con allinea.py): allungo allo stesso modo il resto;
# - dissolvenza di 0,2 secondi sulla giunta.
# uso: unisci7.sh <c|m> 1.9   (c = orizzontale, m = verticale; 1.9 = il secondo in cui comincia la dissolvenza)
cd "$(dirname "$0")"
o=$1
if [ "$o" = c ]; then gen=gen-o1.mp4; adatta="scale=1920:1092:flags=lanczos,crop=1920:1080:0:6"; else gen=gen-v1.mp4; adatta="scale=1084:1920:flags=lanczos,crop=1080:1920:3:0"; fi
ffmpeg -v error -y -i $gen -i ../../veloce/mez-$o.mkv -filter_complex "
[0:v]split[g1][g2];
[g1]trim=end_frame=12,setpts=PTS/1.25,fps=30,format=yuv420p,settb=AVTB[a1];
[g2]trim=start_frame=12,setpts=(PTS-STARTPTS)/2.2,fps=30,format=yuv420p,settb=AVTB[a2];
[a1][a2]concat=n=2:v=1,settb=AVTB,setpts=N/30/TB[a];
[1:v]split[x][y];
[x]trim=start_frame=27:end_frame=160,setpts=(PTS-STARTPTS)/1.8,fps=30,$adatta,format=yuv420p,settb=AVTB[b1];
[y]trim=start_frame=160,setpts=PTS-STARTPTS,fps=30,$adatta,format=yuv420p,settb=AVTB[b2];
[b1][b2]concat=n=2:v=1,settb=AVTB,setpts=N/30/TB[b];
[a][b]xfade=transition=fade:duration=0.2:offset=$2[v]" -map "[v]" -an -c:v libx264 -preset fast -crf 10 -pix_fmt yuv420p mez7-$o.mkv
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 mez7-$o.mkv
