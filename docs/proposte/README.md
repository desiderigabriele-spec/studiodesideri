# Proposte

Ogni proposta mostrata, con data, motivo, link e scelta fatta.

| Data | Proposta | Perché | Dove | Scelta |
|---|---|---|---|---|
| 8 dicembre 2026 | Tre direzioni creative (A · L'Archivio, B · Stato di fatto, C · Foglio 1), con nome, tre marchi, studio grafico e idee 3D | Fase 3: scegliere la direzione prima di costruire il sito | Cartella [2026-12-08-direzioni/](2026-12-08-direzioni/) · pagina pubblicata: https://claude.ai/artifact/HGgECVvstgbiyuWS1zaRyp | **Scelta l'8 dicembre 2026: B · Stato di fatto**, con l'archivio per decenni della A e le quattro situazioni della C. Nome confermato: «Studio Desideri · Geometri & Immobiliare · dal 1985» |
| 8 dicembre 2026 | Apertura con il film che scorre: a tutto schermo, dal progetto su carta alla casa finita, in versione computer e telefono | Dare al sito un tocco più «da vivere», senza togliere spazio a servizi e case in vendita | Cartella [2026-12-08-esperienza/](2026-12-08-esperienza/) · pagina pubblicata: https://claude.ai/artifact/AXQyuACD6YU7RvRM96tGfW | **Scartata l'8 dicembre 2026**: ci si perde. Resta visibile per confronto a https://studiodesideri.vercel.app/scorrimento/ |
| 8 dicembre 2026 | Prova: presentazione che parte da sola e tre scelte. Il filmato gira senza scritte e senza scorrere (circa 7 secondi); alla fine si sceglie tra «Mi serve un geometra», «Voglio vendere casa» e «Voglio vedere le case» | Nella versione che scorre ci si perde: qui il filmato fa da presentazione e poi si sceglie subito la propria strada | Cartella [2026-12-08-presentazione/](2026-12-08-presentazione/) · pagina pubblicata: https://claude.ai/artifact/UHEdBxHif7m9a325eJZL2W · su Vercel: https://studiodesideri.vercel.app | **Scelta l'8 dicembre 2026: si tiene questa apertura**, a 7 secondi. Grafica rifatta lo stesso giorno con la soluzione 07 · Cinema (vedi sotto) |
| 8 dicembre 2026 | Dieci soluzioni per la schermata di scelta, ognuna con la sua linea guida (colori, caratteri, un segno che torna): Tre porte, Indice, Cartiglio, Targa, Banda, Fotogrammi, Cinema, Frase, Pianta, Numeri | La grafica delle tre scelte non piaceva: serve qualcosa di più accattivante e serio, e una linea guida forte per tutto il sito | Cartella [2026-12-08-dieci-soluzioni/](2026-12-08-dieci-soluzioni/) · pagina pubblicata: https://claude.ai/artifact/Ss4Boxiwme8WoMG7hp8Cf4 · su Vercel: https://studiodesideri.vercel.app/dieci/ | **Scelta l'8 dicembre 2026: 07 · Cinema** (avevo consigliato la 01 · Tre porte). Portata sulla pagina principale, con la sua linea guida per tutta la pagina |

## Tavola dei marchi in Adobe Express

I tre marchi, modificabili: https://new.express.adobe.com/id/urn:aaid:sc:DEU1:10120eb6-32ee-4d29-a273-520c8063c2dc

Nota: in Express solo la direzione B ha il carattere giusto (Barlow). Per A e C Adobe ha messo un carattere di riserva, perché Besley, Newsreader e gli altri non sono nel suo catalogo. L'aspetto vero è quello della pagina delle proposte.

## Cosa c'è nella cartella 2026-12-08-direzioni

- `index.html`: la pagina che confronta le tre direzioni.
- `a.html`, `b.html`, `c.html`: le tre anteprime vere, da aprire su telefono e computer.
- `fonts/`: i caratteri (licenze in [../CREDITI.md](../CREDITI.md)).
- `rif/`: schermate piccole dei siti di riferimento.
- `tre-d/`: la prova in Blender (script, pianta di esempio, disegno finale).

## Cosa c'è nella cartella 2026-12-08-esperienza

- `index.html`: l'apertura a tutto schermo con il film, seguita da una versione corta delle sezioni del sito (le quattro situazioni, le case in vendita, le aziende con cui lavoriamo, i contatti).
- `film/d/`: 133 fotogrammi orizzontali (1600 × 900) per il computer, circa 13 MB in tutto.
- `film/m/`: 105 fotogrammi verticali (720 × 1280) per il telefono, circa 6,6 MB in tutto.
- `fonts/`: Barlow e IBM Plex Mono.

Come funziona: il film non parte da solo, avanza con lo scorrimento. Il testo e la prima immagine arrivano subito; i fotogrammi si caricano dopo, prima a salti larghi e poi tutti. Chi ha chiesto meno movimento, o il risparmio dati, vede una foto ferma con i testi sotto.

Prove fatte l'8 dicembre 2026 in Chromium, a 1440 × 900 e a 390 × 844: nessun errore, nessuno scorrimento orizzontale, 60 fotogrammi al secondo a velocità normale. Non ancora provato su un iPhone vero.

La villa del film non esiste: è un filmato illustrativo, e sulla pagina c'è scritto. Origine e licenza in [../CREDITI.md](../CREDITI.md).

## Cosa c'è nella cartella 2026-12-08-presentazione

- `index.html`: l'apertura con il filmato che parte da solo e, alla fine, le tre scelte. Sotto, le tre sezioni a cui portano (geometri, vendere, case in vendita), poi aziende e contatti.
- `film/presentazione-<orizzontale|verticale>-v3-<formato>.mp4`: il filmato di 7 secondi, senza audio, 1920 × 1080 (orizzontale) e 1080 × 1920 (verticale). Sono gli stessi spezzoni del film che scorre, uniti e accelerati una volta per tutte nel file (210 fotogrammi a 30 al secondo): la pagina non deve più accelerarli. Ogni filmato esiste in due formati, e la pagina sceglie da sola:
  - **AV1**, il più leggero: orizzontale 2,3 MB, verticale 1,9 MB. Va ai dispositivi che lo leggono senza fatica.
  - **H.264**, che leggono tutti: orizzontale 3,7 MB, verticale 3,2 MB.
  - **Versione leggera a 720p** (`-leggera-av1` 1,0 / 0,75 MB e `-leggera-h264` 1,3 / 1,05 MB): solo quando il browser dice che la rete è lenta (meno di 3 Mbit/s). Si vede un po' più morbida, ma scorre senza fermarsi. Safari, quindi l'iPhone, questa informazione non la dà: lì si usa sempre la versione piena.
- Prima i filmati erano due file H.264 da 7,5 MB e 5,9 MB, fatti andare più svelti dalla pagina. La qualità dei nuovi è stata misurata contro l'originale senza perdite: circa 40–41 dB di PSNR, lo stesso livello dei vecchi. Il formato HEVC è stato provato e scartato (vedi [../CREDITI.md](../CREDITI.md)).
- `film/inizio-*-v3.webp` (1280 px, 76 e 58 KB): la prima immagine del filmato, che si vede finché il filmato non parte. Sotto c'è anche una sua versione minuscola scritta dentro la pagina, così lo schermo non è mai vuoto.
- `film/fine-*.webp`: l'ultima immagine, sotto le tre scelte. Si carica solo dopo che il filmato è partito, per non rubargli rete.
- `fonts/`: Barlow (testi) e Barlow Condensed (titoli).

Come funziona: il filmato parte da solo, senza scritte sopra. In basso ci sono la nota «Filmato illustrativo» e il tasto «Salta». Quando finisce (o si salta) compaiono le tre scelte, e il tasto diventa «Rivedi la presentazione». Chi ha chiesto meno movimento o il risparmio dati, e i telefoni che non fanno partire i filmati da soli, vedono subito le tre scelte.

Grafica: linea guida «Cinema» (soluzione 07, scelta l'8 dicembre 2026), su tutta la pagina.

- **Colori, ognuno con un compito:** nero `#0A0A0B` (fondo e bande), bianco caldo `#F4F1EA` (scritte), tramonto `#F2A77F` (numeri, righe, arco del marchio, pulsante pieno: il colore è preso dal cielo del filmato), grigio `#B5B0A7` (testi piccoli), riga `#34343A` (linee di separazione), giallo `#F2C230` (solo dati da confermare).
- **Caratteri:** Barlow Condensed per titoli, etichette e pulsanti, sempre in maiuscolo; Barlow per i testi. IBM Plex Mono non serve più.
- **Scala:** sette gradini, dalla nota (14 px) al titolo di testa («Cosa ti serve?», fino a 208 px sul computer).
- **Il segno che torna:** le due bande nere, come al cinema. Mentre gira il filmato c'è una banda sopra (marchio e «Parla con noi», sempre visibile) e una sotto («Filmato illustrativo», «Salta» e la linea color tramonto che avanza). Alla fine, sull'ultima immagine arriva il titolo e la banda di sotto si alza con i tre capitoli. L'apertura si muove solo con spostamenti e dissolvenze.
- Nella prova delle dieci soluzioni dietro il titolo c'era la villa da fuori; qui resta l'ultima immagine del filmato (il salotto), perché l'idea di «Cinema» è proprio continuare il filmato invece di interromperlo. Se si preferisce la villa, è una riga da cambiare.
- Contrasto misurato sullo sfondo vero, foto compresa, a 1440 × 900, 390 × 844 e 375 × 667: il valore più basso è 5,2 (la soglia è 4,5). Per arrivarci il velo scuro dietro il titolo è più forte che nella prova.

Come parte così in fretta: la scelta del file (orizzontale o verticale, AV1 o H.264, piena o leggera) avviene nelle prime righe della pagina, e il filmato comincia a scaricarsi subito, prima di tutto il resto. Prima, invece, il filmato si chiedeva solo alla fine della pagina, dopo due immagini grandi. Su Vercel i filmati restano in memoria nel browser per un anno: il nome contiene la versione (`-v3`), quindi se un giorno cambiano si cambia nome.

Prove fatte l'8 dicembre 2026 in Chromium, a 1440 × 900, 390 × 844 e 375 × 667: il filmato parte, finisce in 7 secondi, «Salta» e «Rivedi» funzionano, se il file AV1 non arriva si passa da solo all'H.264, se il telefono non fa partire i filmati da soli si vedono subito le tre scelte; nessun errore, nessuno scorrimento orizzontale.

Tempi misurati l'8 dicembre 2026 (Chromium, rete rallentata in prova, mediana di 3 giri; «parte» = primo fotogramma in movimento, «finisce» = fine del filmato, contando dall'apertura della pagina):

| Rete | Schermo | Prima: parte / finisce / fermate | Ora: parte / finisce / fermate |
|---|---|---|---|
| Lenta (1,6 Mbit/s) | telefono | 2,8 s / 31,9 s / 25 | 1,4 s / 8,4 s / 0 (leggera) · 1,8 s / 11,6 s / 13 (piena) |
| Lenta (1,6 Mbit/s) | computer | 3,8 s / 40,6 s / 27 | 1,8 s / 8,8 s / 0 (leggera) · 2,3 s / 14,2 s / 18 (piena) |
| Media (4 Mbit/s) | telefono | 1,2 s / 13,0 s / 13 | 0,8 s / 7,8 s / 0 |
| Media (4 Mbit/s) | computer | 1,6 s / 16,6 s / 18 | 1,0 s / 8,0 s / 0 |
| Buona (12 Mbit/s) | telefono | 0,4 s / 7,5 s / 0 | 0,3 s / 7,4 s / 0 |
| Buona (12 Mbit/s) | computer | 0,6 s / 7,6 s / 0 | 0,4 s / 7,4 s / 0 |

Sulla rete lenta la versione piena si ferma ancora: è per questo che c'è quella leggera, che però scatta solo dove il browser dice com'è la rete. Limiti: provato solo in Chromium; non ancora su un iPhone vero; la rete di prova è simulata, non una rete mobile reale.

Storia: la prima versione durava circa 13 secondi a 1600 × 900. Lo stesso giorno è stata rifatta più veloce e a risoluzione piena, dopo il giudizio «troppo lento». Crediti Higgsfield spesi: nessuno. Il modello usato arriva al massimo a 1080p, quindi i crediti non avrebbero dato più risoluzione; per andare oltre servirebbe un ingrandimento a parte, da valutare prima.

## Cosa c'è nella cartella 2026-12-08-dieci-soluzioni

- `index.html`: una pagina sola con le dieci schermate, ognuna a schermo intero. Prima di ogni schermata c'è l'idea, il perché e cosa c'è da sapere; dopo, la linea guida (colori con il loro compito, caratteri, il segno che torna).
- `img/`: sei immagini ferme prese dal filmato (il progetto su carta, la casa finita, il salotto), in orizzontale e in verticale.
- `fonts/`: i caratteri delle dieci soluzioni (elenco e licenze in [../CREDITI.md](../CREDITI.md)).

Le tre scelte sono le stesse in tutte, in quest'ordine: «Mi serve un geometra», «Voglio vendere casa», «Cerco casa». Il geometra è primo perché è il lavoro che lo studio fa dal 1985; vendere viene dopo perché è l'idea forte (prima le carte, poi la vendita); «Cerco casa» è più corto di «Voglio vedere le case» ed è detto con le parole di chi compra. I testi restano provvisori.

Tre soluzioni restano nella direzione B scelta (03 Cartiglio, 09 Pianta e, da vicino, 07 Cinema). Le altre cambiano colori e caratteri: se ne viene scelta una, la linea guida della direzione B va aggiornata di conseguenza.

**Scelta: 07 · Cinema.** Della direzione B restano il marchio (la L con l'arco), la famiglia di caratteri Barlow e il tono serio; cambiano i colori e lo stile dei titoli. La linea guida nuova è scritta qui sotto, nella sezione della cartella `2026-12-08-presentazione`.

Prove fatte l'8 dicembre 2026 in Chromium, a 1440 × 900, 1366 × 700, 390 × 844 e 375 × 667: nessun errore, niente che esce dallo schermo, nessuno scorrimento orizzontale, zone da toccare alte almeno 44 punti. Contrasto delle scritte misurato sullo sfondo vero, foto comprese: il valore più basso è 4,7 (la soglia è 4,5). Non ancora provato su un iPhone vero. Le scelte non portano da nessuna parte: sono prove grafiche.

## Anteprima su Vercel

- Indirizzo: https://studiodesideri.vercel.app (progetto Vercel `studiodesideri`, collegato a questo repository l'8 dicembre 2026).
- Cosa mostra, per ora: all'indirizzo principale l'apertura scelta, con il filmato che parte da solo e le tre scelte (cartella `2026-12-08-presentazione`); a `/scorrimento/` la versione scartata con il film che scorre (cartella `2026-12-08-esperienza`), per confronto; a `/dieci/` le dieci soluzioni per la schermata di scelta (cartella `2026-12-08-dieci-soluzioni`). Lo decidono `vercel.json` e `scripts/anteprima.sh`. Quando ci sarà il sito vero, si cambia lì.
- È nascosta ai motori di ricerca: ogni pagina esce con l'indicazione `noindex`, sia nel file `vercel.json` sia dentro la pagina.
- Si aggiorna da sola a ogni modifica unita al ramo `main`.
- Il dominio vero dello studio non è collegato.

## Documenti non ancora scritti

- `AUDIT-SITO-ATTUALE.md` e `REDIRECT-301.md`: non servono, non esiste un sito precedente.
- `STRUTTURA.md`, `IMMAGINI.md`, `LISTA-FOTO-VIDEO.md`: arrivano con la Fase 4, dopo la scelta della direzione.
