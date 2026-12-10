"""Monta i video in alto delle pagine Immobiliare e Progettazione dai clip di Higgsfield.

Uso: python3 strumenti/montaggio.py CARTELLA_CLIP [pc|tel]   (dalla cartella della proposta; senza il secondo argomento fa tutte e due)
Ogni scena: (file, inizio in secondi, centro del soggetto da 0 a 1 per il ritaglio verticale del telefono).
Ogni scena dura 3 s, dissolvenza di 0,5 s tra una e l'altra. Niente audio.
Escono, per ogni pagina e versione (pc 1280x720, tel 576x768 ritagliato sul soggetto):
  video/<pag>-<v>.av1.mp4  AV1 CRF 40: la più leggera, la scelgono i browser che la sanno leggere;
  video/<pag>-<v>.mp4      H.264 CRF 27: la riserva per tutti gli altri (es. iPhone senza AV1);
  video/<pag>-<v>.webp     l'immagine ferma (per chi ha chiesto meno movimento, e mentre il video carica).
Perché questi numeri: vedi la tabella «Quanto pesano i video» nella guida (studio fatto su 2 scene, misura SSIM).
Sul computer il testo sta in basso a destra: le scene con il soggetto a destra (centro oltre 0,55) si ribaltano
in orizzontale, così il soggetto va a sinistra e il testo non lo copre (revisione del 10 dicembre 2026).
Prima di ribaltarle ho guardato che non ci fossero scritte leggibili che verrebbero a specchio: non ce ne sono.
"""
import subprocess, sys, os
CL = sys.argv[1]
DUR, FADE = 3.0, 0.5
SCENE = {
    'imm': [('i4-finestra.mp4', 0.5, .72), ('i1-porta.mp4', 0.5, .69), ('i2-visita.mp4', 1.1, .52),
            ('i3-carte.mp4', 0.5, .34), ('i5-chiave.mp4', 2.9, .70)],
    'pro': [('p0-tavolo.mp4', 0.8, .63), ('p1-disegno.mp4', 0.2, .38), ('p2-sopralluogo.mp4', 0.2, .49),
            ('p3-rilievo.mp4', 0.5, .70), ('p4-casa.mp4', 0.5, .72)],
}
CRF = {'pc': 27, 'tel': 27}

def gira(cmd):
    print(' '.join(cmd[:6]), '...'); subprocess.run(cmd, check=True)

def monta(pag, versione):
    sc = SCENE[pag]; ins = []; fil = []
    for n, (f, t0, cx) in enumerate(sc):
        ins += ['-ss', str(t0), '-t', str(DUR), '-i', os.path.join(CL, f)]
        if versione == 'pc':
            v = 'scale=1280:720:flags=lanczos' + (',hflip' if cx > .55 else '')
        else:  # 3:4 dal 1376x768, centrato sul soggetto
            x0 = max(0, min(1376 - 576, round(cx * 1376 - 288)))
            v = f'scale=1376:768,crop=576:768:{x0}:0'
        fil.append(f'[{n}:v]{v},fps=24,format=yuv420p,setpts=PTS-STARTPTS[s{n}]')
    prec, off = 's0', 0.0
    for n in range(1, len(sc)):
        off += DUR - FADE
        fil.append(f'[{prec}][s{n}]xfade=transition=fade:duration={FADE}:offset={off:.2f}[x{n}]'); prec = f'x{n}'
    master = f'/tmp/montaggio-{pag}-{versione}.mp4'  # quasi senza perdita: le due versioni partono da qui
    gira(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fil), '-map', f'[{prec}]', '-an',
          '-c:v', 'libx264', '-preset', 'fast', '-crf', '4', master])
    out = f'video/{pag}-{versione}.mp4'
    gira(['ffmpeg', '-v', 'error', '-y', '-i', master, '-an',
          '-c:v', 'libx264', '-preset', 'veryslow', '-crf', str(CRF[versione]), '-profile:v', 'high',
          '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out])
    av1 = f'video/{pag}-{versione}.av1.mp4'
    gira(['ffmpeg', '-v', 'error', '-y', '-i', master, '-c:v', 'libsvtav1', '-preset', '4', '-crf', '40',
          '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', av1])
    print(av1, os.path.getsize(av1) // 1024, 'KB')
    gira(['ffmpeg', '-v', 'error', '-y', '-i', master, '-frames:v', '1', '-quality', '82', f'video/{pag}-{versione}.webp'])
    print(out, os.path.getsize(out) // 1024, 'KB')

for pag in SCENE:
    for v in (sys.argv[2:] or ('pc', 'tel')):
        monta(pag, v)
