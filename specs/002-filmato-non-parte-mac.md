# 002 — Il filmato di apertura non parte su un MacBook Pro

**Worker:** implementer-deep
**Stato:** completata

## Obiettivo

Il cliente ha aperto la home (`https://studiodesideri.vercel.app/` → `/scelta/home.html`, cartella `docs/proposte/2026-12-10-scelta/`) su un MacBook Pro il 14 dicembre 2026, quando c'era ancora il filmato v7. Il filmato non è partito.

Il 15 dicembre i file sono diventati più pesanti (v8, spec 001):

| File | v7 | v8 |
|---|---|---|
| AV1 orizzontale | 3,6 MB | 5,8 MB |
| H.264 orizzontale | 5,3 MB | 8,9 MB |

Se la causa è il tempo di caricamento, adesso è peggio.

Non sappiamo:
- quale browser ha usato (Safari o Chrome);
- se il logo si è disegnato;
- se il Mac ha «Riduci movimento» o «Risparmio energetico» attivi.

Il lavoro precedente su questa spec è stato interrotto prima di cambiare file: si riparte da capo.

Il lavoro ha due parti:
1. trovare le cause possibili nel codice e correggere quelle che sono difetti;
2. dare al cliente un modo per dirci perché sul suo Mac non parte.

Il filmato è la prima cosa che si vede del sito: deve partire su un Mac normale con una rete normale (wifi di casa, 20 Mbit/s o più). Se non può arrivare in fondo senza fermarsi, deve restare la tavola finita come oggi. Mai un filmato che si blocca a metà.

## File da toccare

- `docs/proposte/2026-12-10-scelta/sito.js`: la parte «home: filmato d'apertura», da `function formato` alla fine della funzione `filmato` e di `logo`. Il resto del file non si tocca.
- Solo se le misure lo richiedono (vedi «Comportamento richiesto», punto 3):
  - `docs/proposte/2026-12-10-scelta/strumenti/codifica8.sh`;
  - file nuovi in `docs/proposte/2026-12-10-scelta/film/` con nome `presentazione-<orizzontale|verticale>-v8-leggero-<av1|h264>.mp4`.
- Per il punto 5 («Riduci movimento» non ferma più i video):
  - `docs/proposte/2026-12-10-scelta/sito.js`: anche `avviaMini` e la parte «video in alto» di Immobiliare e Progettazione (variabile `poco`);
  - `docs/proposte/2026-12-10-scelta/strumenti/genera.py`: solo lo script in testa che mette `intro-on` (riga ~202);
  - `docs/proposte/2026-12-10-scelta/base.css`: solo la regola `@media (prefers-reduced-motion:reduce)` della riga ~128;
  - `docs/proposte/2026-12-10-scelta/home.html`, `immobiliare.html`, `progettazione.html` e le altre pagine: solo rigenerandole con `python3 genera.py` dalla cartella `strumenti/`, mai a mano.
- Script di prova in `/tmp/claude-0/s/743579053723/scratchpad/` (non nel repo).

## Contesto

Leggi tutta la parte del filmato in `sito.js` (circa righe 85-235) e lo script in testa a `home.html` (riga ~17, mette `intro-on`).

Come funziona oggi:
- **Quando si salta subito:**
  - con `prefers-reduced-motion: reduce`;
  - con `navigator.connection.saveData`;
  - con `?film=no`;
  - se si arriva da un'altra pagina dello stesso sito senza ricaricare (`apre && daQui && !ricarica`). Succede per scelta.
- **Ordine:** `filmato(true)` crea il `<video>`, chiama subito `formato()` (che dà il `src`, così lo scaricamento parte subito) e fa disegnare il logo (circa 1,9 s + 0,25 s).
- **Partenza:** il video parte solo quando sono veri insieme `logoFatto` e `puoi` (`canplaythrough`).
- **Sicurezza:** `sicura`. Se 3 secondi dopo il logo `currentTime < 0.1`, `fine()`: niente filmato, resta la tavola. In tutto quindi il file ha circa 5 secondi dall'apertura per arrivare a `canplaythrough`.
- **Fine anticipata:**
  - se `play()` viene rifiutato (`p.catch(fine)`);
  - per `error`;
  - per 3 `waiting`;
  - per `stalled`/`waiting` con `readyState < 3` dopo 2,5 s.
- **`formato()`:** sceglie AV1 solo se `canPlayType` non è vuoto e `decodingInfo` (bitrate 8 Mbit/s) dice supported + smooth + (powerEfficient o niente dito). Ha un limite di 150 ms, poi H.264.

Cose note su Safari per macOS:
- con `preload='auto'` può essere prudente nel dare `canplaythrough`;
- con «Risparmio energetico» può rifiutare l'autoplay anche dei video muti;
- legge AV1 solo dove c'è la decodifica hardware (Mac con chip M3 o successivi).

Non c'è WebKit su questo computer: le prove si fanno con Chromium (Playwright) e il comportamento di Safari si ragiona sul codice. Scrivilo chiaro nel riepilogo.

Per servire la pagina via http (servono le richieste a pezzi) c'è `docs/proposte/2026-12-09-home/strumenti/server-di-prova.py`. Leggilo prima di usarlo, oppure usa `python3 -m http.server`, che non fa le richieste a pezzi: in quel caso dillo.

## Comportamento richiesto

1. **Misura prima di cambiare.**
   - Con Chromium e una rete lenta finta (CDP `Network.emulateNetworkConditions`), su http e non `file://`.
   - Velocità: 5, 10, 20 e 50 Mbit/s, latenza 40 ms.
   - Per ogni velocità e per AV1 e H.264 orizzontali v8 (con H.264 forzato se serve), misura:
     - quando arriva `canplaythrough`;
     - se il filmato parte o se `sicura` lo chiude prima;
     - se si ferma a metà.
   - Metti la tabella nel riepilogo.
2. **Motivo della fine nel codice.** Ogni volta che il filmato non parte o finisce prima, la funzione che lo chiude deve sapere perché, con un motivo breve in italiano:
   - risparmio dati;
   - film=no;
   - arrivi da un'altra pagina;
   - il browser non lo fa partire da solo (play rifiutato, con il nome dell'errore);
   - non arrivato in tempo;
   - si fermava;
   - errore del file;
   - finito normalmente.

   Con `?film=perche` nell'indirizzo, la pagina mostra il motivo in basso a sinistra, sopra tutto, insieme a:
   - formato scelto (AV1/H.264);
   - browser (`navigator.userAgent` abbreviato);
   - secondi da quando la pagina è aperta;
   - quanti secondi del video erano già scaricati.

   La scritta è piccola, leggibile, con contrasto AA, e si legge anche se il filmato non parte. Senza `?film=perche` non si vede niente e il comportamento non cambia. Serve al cliente per mandarci una foto dello schermo dal suo Mac.
3. **Correggi i difetti che trovi.** Quello più probabile: con i file v8 e una rete normale, i 3 secondi di `sicura` dopo il logo non bastano. Regole per la correzione:
   - **Rete veloce (≥ 20 Mbit/s):** il filmato deve partire, sia AV1 sia H.264.
   - **Partenza:** può partire prima di `canplaythrough` solo se c'è la prova che arriverà in fondo senza fermarsi. Per esempio:
     - tutto il file è già scaricato (`buffered` copre la durata);
     - oppure, con il ritmo di scaricamento misurato da `progress`/`buffered`, il resto arriva prima che serva, con un margine di almeno 1 s.
   - **Attesa:** può allungarsi finché lo scaricamento va avanti, ma non oltre 6 secondi dopo la fine del logo. Dopo, resta la tavola.
   - **Rete lenta (5 Mbit/s):** se il file pieno non può arrivare in tempo, valuta una versione leggera.
     - Versione leggera: stesso master, `cas=0.5`, AV1 sotto 2,5 MB e H.264 sotto 3,5 MB, aggiunta a `codifica8.sh` con l'argomento `leggero`.
     - Si sceglie in base al ritmo di scaricamento misurato nei primi istanti (Safari non ha `navigator.connection`).
     - Falla solo se la tabella del punto 1 mostra che serve, e dillo nel riepilogo. Se la fai, aggiungi i file all'elenco e i pesi alla tabella.
   - **Play rifiutato:** se `play()` è rifiutato (Safari con «Risparmio energetico», per esempio), resta la tavola come oggi, ma con il motivo giusto.
   - **Resta uguale:**
     - il comportamento con risparmio dati, `film=no` e «arrivi da un'altra pagina» (riduci movimento invece cambia: punto 5);
     - il tasto «Ferma il filmato» e il passaggio alla foto finale; «Rivedi il video» cambia solo nel testo, come al punto 4.
4. **«Guarda il video» al posto di «Rivedi il video» quando non l'hai visto** (aggiunto il 15 dicembre 2026 su richiesta del cliente).

   Con «Risparmio energetico» Safari blocca i video che partono da soli e non si può aggirare: lì il filmato parte con un tocco. Il tasto `.rivedi` esiste già e compare quando il filmato non parte; un clic lo fa partire, perché il clic della persona sblocca il browser.

   Da cambiare:
   - in `sito.js`, il testo dello `<span>` dentro `.rivedi` è «Guarda il video» se in questa sessione il filmato non è mai arrivato in fondo;
   - per ricordarlo, segna in `sessionStorage` una chiave `sd-film-visto` quando il filmato finisce normalmente;
   - quando la chiave c'è, il testo è «Rivedi il video», come oggi.

   Vale anche per l'arrivo da un'altra pagina del sito e per risparmio dati e `film=no`.

   Controllo:
   - `?film=no`: compare «Guarda il video», il clic lo fa partire e alla fine compare «Rivedi il video»;
   - play rifiutato al primo tentativo: compare «Guarda il video».
5. **«Riduci movimento» non ferma più i video** (decisione del cliente, 15 dicembre 2026: «è una parte fondamentale del sito, anche i video che vanno nelle sezioni Immobiliare e Progettazione»). Con `prefers-reduced-motion: reduce`:
   - **home:** il logo che si disegna, il filmato di apertura e i video piccoli dei riquadri (sul computer) si comportano esattamente come senza. Quindi:
     - lo script in testa (`genera.py`) mette `intro-on` anche con riduci movimento;
     - `menoMoto` non salta più né il filmato né i video piccoli;
     - la regola di `base.css` che spegne tutte le animazioni e le transizioni non deve toccare il logo d'apertura (`#intro` e figli), il filmato (`video.film`, `.didas`) e il passaggio alla tavola, altrimenti il logo resta fermo e poi salta. Le altre animazioni della pagina restano spente come oggi.
   - **Immobiliare e Progettazione:** il video in alto parte da solo come senza riduci movimento (niente `senza-video` per `poco`).
   - **Restano:**
     - il tasto «Ferma il filmato» / «Ferma il video» (WCAG 2.2.2);
     - il salto con risparmio dati e con `?film=no`;
     - lo scorrimento morbido spento.
   - Nei commenti scrivi che è una scelta del cliente del 15 dicembre 2026.

   Controllo: con `reducedMotion: 'reduce'` di Playwright, a 1440 e a 390:
   - nella home il logo si disegna e vola, il filmato parte e arriva in fondo;
   - a 1440 i video piccoli partono quando i riquadri si vedono;
   - su `immobiliare.html` e `progettazione.html` il video in alto gira e il tasto lo ferma.
6. Commenti in italiano semplice, senza nominare l'intelligenza artificiale né come è fatto il sito. Nessuna libreria esterna.

## Criteri di accettazione

- [ ] Tabella delle misure (punto 1) prima e dopo la correzione, con AV1 e H.264.
- [ ] Dopo la correzione, a 20 e a 50 Mbit/s il filmato parte e arriva in fondo senza fermarsi, con AV1 e con H.264, a 1440×900 e a 390×844.
- [ ] A 5 Mbit/s:
  - parte e arriva in fondo senza fermarsi (con la versione leggera, se l'hai fatta);
  - oppure resta la tavola entro 6 s dalla fine del logo, con motivo «non arrivato in tempo».

  Mai un filmato che si ferma a metà.
- [ ] Con `?film=perche` la scritta compare con il motivo giusto in almeno questi casi:
  - finito normalmente;
  - `film=no` insieme a `film=perche`;
  - non arrivato in tempo (rete lentissima, 1 Mbit/s);
  - play rifiutato (forzalo nello script di prova, per esempio sostituendo `HTMLMediaElement.prototype.play` con una funzione che rifiuta).

  Una schermata a 1440 di uno di questi casi.
- [ ] Senza `?film=perche`, il DOM finale non contiene la scritta.
- [ ] Nessun errore JS e nessuno scorrimento di lato, a 1440 e a 390, con e senza `?film=perche`.
- [ ] `?film=no` funziona come prima.
- [ ] `git diff --stat` tocca solo i file elencati.

## Test richiesti

Script Playwright (Node, `require('playwright')`) in `/tmp/claude-0/s/743579053723/scratchpad/`, su http locale.

Nel riepilogo metti:
- le tabelle;
- i motivi trovati;
- la causa più probabile del caso del cliente: ragionata, visto che Safari non si può provare;
- i percorsi completi delle schermate.

## Fuori perimetro

- Non cambiare `home.css`, `sito.css`, `vercel.json`. `genera.py`, `base.css` e le pagine solo come al punto 5.
- Non rifare il montaggio né i file v8 pieni.
- Niente git.

## Esito della review (15 dicembre 2026)

- **Partenza:** non dipende più da `canplaythrough` ma da quanto è scaricato davvero (con una riserva di 1,5 volte, perché i file v8 pesano di più verso la fine).
  - AV1 parte da 5 Mbit/s, H.264 da 7 Mbit/s; sotto, resta la tavola entro 6 s dalla fine del logo.
  - Nessuna fermata a metà in nessuna prova.
- **Difetti trovati e corretti:**
  - «Rivedi/Guarda il video» non funzionava quando l'apertura era saltata;
  - il video era nascosto con `visibility:hidden` finché non partiva: WebKit può mettere in pausa i video nascosti.
- **Versione leggera:** non fatta, non serve con una rete normale.
- **Safari non provato** (non c'è WebKit): la causa vera si legge con `?film=perche` sul Mac del cliente.
- **Da fare in seguito, se serve:**
  - un'icona «play» per «Guarda il video»;
  - la regola ormai senza effetto in `sito.css` (`video.film:not(.va){visibility:hidden}`);
  - con riduci movimento la cornice non si disegna (animazione in `sito.css`).
