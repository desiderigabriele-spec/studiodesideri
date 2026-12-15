# 001 — Filmato di apertura più nitido (v8)

**Worker:** implementer
**Stato:** completata

## Obiettivo

Il cliente dice che il filmato di apertura della home (`docs/proposte/2026-12-10-scelta/home.html`, quello che parte dopo il logo) «non è in alta qualità».

L'orchestratore ha misurato il 15 dicembre 2026:
- I file pubblicati (v7, 1080p) perdono poco rispetto al master: AV1 CRF 35 toglie dal 5 al 16% del dettaglio fine; H.264 CRF 23 un po' meno.
- La morbidezza vera viene dal filmato di partenza, che è già morbido a 1080. In più il browser lo ingrandisce da 1,3 a 2 volte sugli schermi grandi e sui telefoni.

Quindi si fa una versione **v8**:
- stesso montaggio;
- una nitidezza leggera (filtro `cas` di ffmpeg) per ridare un po' di dettaglio;
- compressione meno forte.

Le due cose insieme danno l'aumento di nitidezza visibile che si può avere senza generare niente di nuovo. Non si usano servizi esterni: niente Higgsfield, niente caricamenti, tutto con ffmpeg sul computer di lavoro.

I nomi dei file cambiano (v7 → v8), così i browser che hanno in memoria il v7 scaricano il nuovo.

## File da toccare

- `docs/proposte/2026-12-10-scelta/strumenti/codifica8.sh`: nuovo. Lo script che produce i file v8, da lasciare nel repo per poterlo rifare.
- `docs/proposte/2026-12-10-scelta/film/`:
  - nuovi: `presentazione-orizzontale-v8-av1.mp4`, `presentazione-orizzontale-v8-h264.mp4`, `presentazione-verticale-v8-av1.mp4`, `presentazione-verticale-v8-h264.mp4`, `inizio-orizzontale-v8.webp`, `inizio-verticale-v8.webp`, `fine-orizzontale-v8.webp`, `fine-verticale-v8.webp`;
  - da **cancellare**: gli otto file `*-v7*` della stessa cartella. Solo di questa cartella: quelli di `2026-12-09-home/film/` restano.
- `docs/proposte/2026-12-10-scelta/sito.js`: solo i riferimenti v7 → v8 e il bitrate in `decodingInfo`.
- `docs/proposte/2026-12-10-scelta/strumenti/genera.py`: solo i riferimenti v7 → v8.
- `docs/proposte/2026-12-10-scelta/home.html` (e le altre pagine che `genera.py` riscrive): solo rigenerandole con `python3 genera.py`, mai a mano.
- Script di controllo in `/tmp/claude-0/s/743579053723/scratchpad/` (non nel repo).

## Contesto

- **Master** (fuori dal repo, quasi senza perdita; il montaggio v7 è già fatto):
  - `/tmp/claude-0/s/743579053723/scratchpad/home/hf/mez7-c.mkv`: orizzontale, 1920×1080;
  - `/tmp/claude-0/s/743579053723/scratchpad/home/hf/mez7-m.mkv`: verticale, 1080×1920;
  - tutti e due 30 fps, 181 fotogrammi, senza audio.

  Se non ci sono più, fermati e dillo: non rifare il montaggio.
- **Ricetta v7** da cui partire: `docs/proposte/2026-12-09-home/strumenti/codifica7.sh`. Contiene i parametri SVT-AV1 e x264 e il calcolo del PSNR.
- **`sito.js`**:
  - riga ~94-98: `formato()` sceglie AV1 o H.264 con `mediaCapabilities.decodingInfo` (oggi `bitrate:3500000`);
  - riga ~133: `foto()` usa le immagini `inizio`/`fine`;
  - riga ~180: `v.src='film/presentazione-'+serie+'-v7-'+...`.
- **`genera.py`**, riga ~533: `<picture>` con `film/fine-*-v7.webp`. Le pagine si rigenerano da `docs/proposte/2026-12-10-scelta/strumenti/` con `python3 genera.py`.
- **Immagini v7 attuali**: `film/inizio-*-v7.webp` e `film/fine-*-v7.webp`, alla grandezza piena del video, 130-180 KB. Guardale per avere le stesse dimensioni.

## Comportamento richiesto

1. **`codifica8.sh`**, con la stessa forma di `codifica7.sh`.
   - Uso: `codifica8.sh <c|m> <av1|h264>`.
   - La cartella dei master si passa con la variabile `MASTER` e di default è `/tmp/claude-0/s/743579053723/scratchpad/home/hf`.
   - Il risultato va in `../film/`.
   - Filtro video su ogni codifica: `cas=0.5`.
   - **AV1**: `libsvtav1 -preset 4 -crf 27 -g 181 -pix_fmt yuv420p -svtav1-params tune=0:enable-overlays=1:scd=0:hierarchical-levels=3 -movflags +faststart -an`.
   - **H.264**: `libx264 -preset veryslow -crf 18 -pix_fmt yuv420p -profile:v high -level 4.1 -g 181 -keyint_min 181 -sc_threshold 0 -movflags +faststart -an`.
   - **Tetto di peso per file:**

     | Formato | Orizzontale | Verticale |
     |---|---|---|
     | AV1 | 6,0 MB | 5,5 MB |
     | H.264 | 9,0 MB | 8,0 MB |

     Se un file lo supera, alza il CRF di 1 per quel file e riprova finché ci sta. Scrivi nello script il CRF finale di ogni file.
   - Lo script aggiunge a `strumenti/codifica8.txt` (un file di lavoro: crealo pure, è ammesso) il nome, il peso e il PSNR medio e minimo rispetto al master **con lo stesso filtro `cas=0.5`**. Nei commenti scrivi perché v8 è diverso da v7.
   - I commenti sono in italiano semplice. Non nominano l'intelligenza artificiale né come è fatto il sito.
2. **Le quattro immagini `inizio`/`fine` v8.**
   - Primo fotogramma (`inizio`) e ultimo (`fine`) del master con `cas=0.5`.
   - Grandezza piena (1920×1080 e 1080×1920), WebP.
   - Qualità scelta perché ogni immagine stia sotto i 250 KB.
   - Fai i comandi dentro `codifica8.sh` (per esempio con un terzo argomento `foto`) o in un secondo script nella stessa cartella. Se fai un secondo script, aggiungilo all'elenco qui sopra nel tuo riepilogo.
3. **`sito.js`**:
   - ogni `-v7` del filmato e delle immagini diventa `-v8`;
   - in `decodingInfo`, `bitrate` diventa il bitrate medio reale del file AV1 orizzontale v8 (peso × 8 / 6,03 s), arrotondato in su al mezzo milione.

   Nient'altro cambia.
4. **`genera.py`**: `-v7` → `-v8` nelle immagini del filmato. Poi `python3 genera.py`. Controlla con `git diff --stat` che le pagine cambiate abbiano solo le righe v7 → v8.
5. **Cancella** gli otto file `*-v7*` di `docs/proposte/2026-12-10-scelta/film/`.

## Criteri di accettazione

- [ ] In `film/` ci sono gli otto file v8 e nessun file v7.
- [ ] Ogni mp4 v8:
  - ha 181 fotogrammi, 30 fps, nessuna traccia audio;
  - è 1920×1080 o 1080×1920 (controllo con `ffprobe`);
  - sta sotto il suo tetto di peso.
- [ ] Ogni webp v8 è a grandezza piena e pesa meno di 250 KB.
- [ ] Nessun `-v7` in `sito.js`, `genera.py`, `home.html` (`grep -rn "v7" docs/proposte/2026-12-10-scelta --include=*.html --include=*.js --include=*.py` vuoto, o con solo righe che non parlano del filmato: elencale).
- [ ] `bitrate` in `decodingInfo` corrisponde al calcolo del punto 3.
- [ ] Il PSNR medio di ogni AV1 v8 rispetto al suo master filtrato è più alto di quello del v7 rispetto al suo master (v7: AV1 orizz. 42,42, vert. 43,06; H.264 orizz. 41,62, vert. 42,42). Lo stesso per l'H.264.
- [ ] **Confronto a vista.** In `/tmp/claude-0/s/743579053723/scratchpad/qv8/` salva, per i secondi 0,5, 3,0, 4,5 e 5,7 dell'orizzontale, un'immagine con tre ritagli 300×200 ingranditi 2 volte (vicino più vicino): v7 AV1 pubblicato | v8 AV1 | v8 H.264. Usa le stesse zone:
  - (800,400) a 0,5 s;
  - (700,300) a 3,0 s;
  - (700,300) a 4,5 s;
  - (800,350) a 5,7 s.

  Guardale. Se `cas=0.5` crea aloni chiari attorno ai bordi scuri (infissi, tegole), riprova con `cas=0.35` e dillo nel riepilogo.

  Il v7 AV1 pubblicato si trova in `docs/proposte/2026-12-09-home/film/presentazione-orizzontale-v7-av1.mp4`.
- [ ] **Prova nel browser.**
  - Script Playwright su `file://.../2026-12-10-scelta/home.html` **senza** `?film=no`, a 1440×900 e a 390×844.
  - Il `video.film` prende `-v8-av1.mp4` (il Chromium di Playwright non ha H.264: va bene che scelga AV1) e arriva a `readyState` ≥ 3.
  - Nessun errore JS.
  - Nessuno scorrimento di lato.
  - Quando il filmato è finito si vede l'immagine `fine-*-v8.webp`.
  - Una schermata a 1440 a metà filmato e una a 390 a fine filmato, nella cartella `qv8/`.
- [ ] Anche con `?film=no` la pagina mostra subito `fine-*-v8.webp` e non ha errori.

## Test richiesti

Non c'è una suite di test. Controlli da fare:
- `ffprobe` sui file;
- il PSNR dello script;
- lo script Playwright descritto sopra, in `/tmp/claude-0/s/743579053723/scratchpad/`.

Nel riepilogo metti:
- peso, CRF finale e PSNR di ogni file;
- il bitrate scritto in `sito.js`;
- i percorsi completi delle immagini di confronto e delle schermate.

## Fuori perimetro

- Non rifare il montaggio, non cambiare la durata, la velocità o i tagli.
- Non toccare `docs/proposte/2026-12-09-home/` né le altre proposte.
- Non toccare `sito.css`, `home.css`, `vercel.json`, `scripts/`.
- Niente ingrandimenti a 1440 o 4K e niente programmi o servizi esterni oltre ffmpeg, Pillow e Playwright già presenti.
- Niente git: commit e push li fa l'orchestratore.
- `docs/CREDITI.md` lo aggiorna l'orchestratore.

## Esito della review (15 dicembre 2026)

- Pesi finali e CRF finali sono in `strumenti/codifica8.txt`:

  | File | Peso | CRF |
  |---|---|---|
  | AV1 orizzontale | 5,83 MB | 30 |
  | AV1 verticale | 5,27 MB | 29 |
  | H.264 orizzontale | 8,90 MB | 20 |
  | H.264 verticale | 7,99 MB | 20 |

  Il bitrate in `decodingInfo` è 8 Mbit/s.
- **Criterio sul PSNR:** era sbagliato nella spec. Confrontava il v8 con un master reso più nitido e il v7 con il master morbido, quindi i due numeri non si possono confrontare. L'AV1 non lo supera di poco (42,21 contro 42,42; 42,98 contro 43,06). Ai ritagli ingranditi, invece, il v8 è chiaramente più nitido del v7 (tegole, muri di sasso) e non ci sono aloni. Accettato.
- Il commento in testa a `codifica8.sh` dice «AV1 da 35 a 27»: 27 è il CRF di partenza, quello finale è in `codifica8.txt`.
