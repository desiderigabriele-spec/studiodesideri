# Ricerca di riferimenti: disposizioni insolite per la home di uno studio di geometri

Data della ricerca: 9 dicembre 2026.

## Come leggere questo documento

- Ogni riferimento è stato **aperto oggi**. Non ho scritto niente a memoria.
- In questa sessione il mio computer non poteva aprire i siti direttamente (rete chiusa). Ho usato due servizi che aprono la pagina al posto mio: uno restituisce il **testo** della pagina, l'altro una **schermata** (foto dello schermo, computer o telefono). Per ogni riferimento dico cosa ho usato:
  - **[testo + schermata]** = ho letto la pagina e l'ho anche vista.
  - **[solo testo]** = ho letto il contenuto vero della pagina, ma non l'ho vista. La descrizione dell'aspetto è quindi meno sicura.
  - **[scheda]** = ho aperto la scheda che presenta il sito (galleria o autore), non il sito dal vivo.
- Il servizio delle schermate ha finito i crediti a metà lavoro. Per questo alcuni riferimenti sono «solo testo».
- **Non ho potuto misurare il peso in KB.** Il giudizio leggero / medio / pesante viene dalla tecnica dichiarata nella pagina (per esempio GSAP, Lenis, three.js) e da quello che ho visto.
- Molti riferimenti del 2026 sono **siti dimostrativi** (studi inventati, fatti da chi costruisce siti). Lo scrivo ogni volta: «dimostrativo» oppure «studio vero».
- «Prendere in prestito» vuol dire prendere **l'idea**. Mai grafica, testi o codice.

Pagine scartate perché non si aprivano:
- `bswxyz.github.io/vitrine/` (pianta in SVG come menu): errore 404. Peccato, era l'unico esempio leggero dell'idea B.
- Una pagina di web.dev con indirizzo indovinato: non esiste. Ho poi trovato e letto quella giusta (vedi tabella tecnica).

---

## A. Il cartiglio, o una barra fissa in basso, come navigazione e pulsante sempre visibile

### A1. Planform Architects (dimostrativo) — [scheda: testo + schermata]
- Indirizzo: https://nerdsharks.com/portfolio/planform-architects
- Cosa vede la persona: il primo schermo è una tavola. Ai bordi ci sono lettere e numeri di riferimento (A–H, 1–5). A destra, per tutta l'altezza, c'è un vero cartiglio: logo, «Project», «Site», una piccola planimetria con il nord, tre note numerate («Est. 2014 · four people», «38 houses built in Devon», «Now booking spring 2027 visits»), poi le caselle «Scale 1:50 @ A1», «Date», «Drawing no. PL-204», «Revision C» (casella rossa). L'ultima casella, nera, è il pulsante: «Book a site visit — £350 · two hours on site».
- Cosa fa: il menu in alto è un elenco tavole: «PF-100 Work, PF-200 Practice, PF-300 Process, PF-400 Fees, PF-500 Contact».
- Perché funziona: il cartiglio non è decorazione. Contiene davvero chi siamo, dove, da quando, e l'azione. Il prezzo della prima visita è scritto dentro il pulsante.
- Da prendere in prestito: il cartiglio come «pannello di prenotazione»; le voci di menu numerate come tavole; il prezzo e la durata scritti nel pulsante.
- Per il geometra: cartiglio con «Studio dal 1985», comune, iscrizione al Collegio, «Tavola 01 di 06», revisione = data dell'ultimo aggiornamento del sito, e casella finale «Primo sopralluogo».
- Sul telefono: nella schermata della scheda si vede un telefono: il cartiglio scende sotto il disegno e in alto resta un piccolo pulsante «Book a site visit». Non resta fisso in basso.
- Peso: l'idea è leggera (griglia CSS e bordi). Il disegno che si traccia da solo è medio.
- Limite: ho visto la scheda con le immagini, non il sito dal vivo.

### A2. Aerie Architecture (dimostrativo) — [testo + schermata computer e telefono]
- Indirizzo: https://aerie.baroc.dev/
- Cosa vede la persona: ogni sezione è una tavola numerata con un pallino rosso: «A-101 Cover sheet · front elevation · 1:25», «A-100 Studio · general notes», «A-200 Work · the plan chest», «A-300 Clients». Sotto il disegno iniziale c'è una striscia-cartiglio: Project, Type, Site, Area «168 m²», Status, «Sheet A-101 / 05». C'è una legenda dei tipi di linea («Built line», «Beyond / hidden», «Dimension · mark-up»). Ogni sezione finisce con una striscia sottile di caselle, come il bordo basso di un foglio.
- Sul telefono (visto): in alto a destra c'è una casella «INDEX A-101» che dice su quale tavola sei e apre l'indice. Il titolo, il testo e un grande pulsante «Open the drawing set ↓» stanno nel primo schermo; il disegno con le quote rosse (12 500, 4 200) sta subito sotto.
- Perché funziona: la persona sa sempre «dove si trova nel fascicolo». La numerazione fa da menu senza parole in più.
- Da prendere in prestito: la casella «indice + numero tavola» sempre visibile; la legenda delle linee; la striscia di chiusura di ogni sezione.
- Per il geometra: «Tav. 03 — Catasto», «Tav. 04 — Conformità». La legenda può spiegare i segni usati nel sito (linea continua = fatto da noi, tratteggio = fatto da altri enti).
- Peso: l'autore dichiara JavaScript semplice con GSAP e Lenis. La cattura a pagina intera era alta 65.000 pixel: vuol dire molte sezioni «bloccate» durante lo scorrimento. Questo è pesante e faticoso. La numerazione e le strisce invece sono leggere.

### A3. Datum, modello per Framer (dimostrativo) — [testo + schermata]
- Indirizzo: https://datum-v1.framer.website/ (guida di stile: https://datum-v1.framer.website/styleguide)
- Cosa vede la persona: a sinistra una **scala fissa** con tacche numerate da 0 a 12; in alto una riga orizzontale con un valore che cambia scorrendo («00.00»); sotto il titolo la scritta «SCALE 1:1 — SHEET 01 OF 06»; in basso a destra un piccolo cartiglio: «PART NO. DTM-2026-A», «REVISION 1.0.0», «STATUS»; in basso a sinistra luogo e orologio.
- La guida di stile spiega: la scala «conta le sezioni della pagina su cui si trova»; la riga orizzontale è «guidata dalla posizione di scorrimento, con lettura in tempo reale».
- Perché funziona: tre elementi piccoli (scala, riga, cartiglio) bastano a trasformare una pagina normale in una tavola.
- Da prendere in prestito: la scala laterale che numera le sezioni; il cartiglio piccolo nell'angolo; l'ora e il luogo veri.
- Per il geometra: la scala laterale può essere una **scala metrica** (0–5–10 m) dove ogni sezione è una tacca.
- Sul telefono: non visto. Una scala laterale larga 72 px (misura scritta nella guida) sul telefono ruba troppo spazio: va ridotta a una riga sottile o tolta.
- Peso: Framer è pesante. L'idea, rifatta a mano, è leggera.

### A4. Halvorsen Atelier (dimostrativo) — [scheda: solo testo]
- Indirizzo: https://ideas.janfolio.com/cases/halvorsen/index.html
- Cosa dice la scheda: «A fixed title block names the sheet, the scale and the drafter» e il cartiglio «sits at the bottom of every screen like an architectural sheet». La home è un unico foglio orizzontale con sei progetti.
- Sul telefono (dichiarato): il foglio diventa scorrimento con scatto, pannelli larghi 88% dello schermo. Con «movimento ridotto» il foglio si impila in verticale.
- Da prendere in prestito: è il riferimento più vicino all'idea «cartiglio fisso in basso». Il cartiglio cambia testo a seconda del foglio che stai guardando.
- Peso: dichiarati Lenis, GSAP, View Transitions. Medio-pesante. Il solo cartiglio fisso che cambia testo è leggero.
- Limite: non l'ho visto, ho solo letto la scheda.

### A5. Barra per il pollice: Phase Surveys e GoBrianMason (veri) — [schermata telefono]
- Indirizzi: https://www.phasesurveys.com/ e https://www.gobrianmason.com/journey/
- Phase Surveys (topografi scozzesi, dal 1989): sul telefono resta in basso una barra con due pulsanti, «Call» (contorno) e «Request a quote» (pieno).
- GoBrianMason (agente immobiliare): barra fissa in basso con cinque voci e icone: Home, Guides, Journey, Search, Brian. La voce attiva ha fondo bianco.
- Perché funziona: sul telefono il pollice arriva in basso, non in alto.
- Per il geometra: massimo due azioni («Chiama», «Scrivi») più l'indice. Cinque voci sono troppe per uno studio.
- Peso: leggero (`position: fixed` e basta).

**Cosa manca (terreno libero):** nessuno unisce le due cose. Ho trovato il cartiglio come pannello (A1), il cartiglio fisso in basso (A4, solo letto) e la barra per il pollice (A5). **Un cartiglio che sul telefono diventa la barra fissa con numero tavola + pulsante non l'ho trovato.**

---

## B. La planimetria come navigazione o come racconto guidato dallo scorrimento

### B1. Casa Mateus di nimatica (dimostrativo) — [scheda: solo testo]
- Indirizzo: https://nimatica.com/work/casa-mateus/
- Cosa vede la persona: la pagina parte da una pianta in nero su carta, con nomi delle stanze, superfici, quote e un cartiglio nell'angolo. Scorrendo, i muri si alzano dal disegno e la camera entra in casa, stanza per stanza. Le stanze più avanti restano disegnate a linee finché non ci arrivi. Alla fine si torna alla pianta e c'è un solo pulsante che apre WhatsApp.
- Perché funziona: pianta e casa sono la stessa cosa; chi guarda capisce la distribuzione prima di entrare.
- Da prendere in prestito: (1) partire dal foglio piatto; (2) «ogni stanza è un disegno a linee finché non ci arrivi»; (3) finire dove si è partiti.
- Per il geometra: versione piatta. Le stanze della pianta sono le sezioni (ingresso = chi siamo, studio = servizi, archivio = pratiche). La stanza attiva si riempie di colore crema, le altre restano a linee.
- Sul telefono: non dichiarato. Un 3D così sul telefono è un rischio.
- Peso: pesante (three.js, GSAP, Lenis; l'autore dichiara circa 130 KB di script per scena e percorso).

### B2. «Il menu è una pianta», Virtually Ever After Studio — [scheda su Awwwards: solo testo]
- Indirizzo: https://www.awwwards.com/inspiration/the-menu-is-a-floor-plan-virtually-ever-after-studio
- Cosa dice la scheda: «Four rooms stand in for four menu items, so changing section means walking there». Etichette: 3d, spatial navigation, wireframe, unusual navigation, dark.
- Da prendere in prestito: quattro stanze = quattro voci. Poche stanze, non una casa intera.
- Peso: pesante (3D). Il video della scheda non l'ho potuto guardare.
- Altre due schede simili su Awwwards, aperte solo come titolo: «Floor plan menu navigation» (Hennessy House of Moves) e «Floor Plan Interactive Menu» (The House That Yauch Built): https://www.awwwards.com/inspiration/floor-plan-interactive-menu

### B3. rohan.jk, tre modi di esplorare lo stesso contenuto (vero, sito personale) — [solo testo]
- Indirizzo: https://www.rohanjk.xyz/projects/this-website/
- Cosa dice: stesso contenuto, tre vesti: griglia editoriale, mappa della metropolitana, pianta in 3D («a floor plan you walk through room by room»).
- La lezione utile: la veste classica è «l'unica sui telefoni, perché le altre due sono esperienze che richiedono un computer».
- Per il geometra: la pianta deve essere un **di più**. Sotto ci deve essere sempre la pagina normale, che funziona da sola.
- Peso: pesante (three.js).

### B4. Alcove, modello di Vuesax (dimostrativo) — [scheda: solo testo]
- Indirizzo: https://vuesax.com/wb/alcove/
- Cosa dice: i progetti sono una fila di stanze attraversate scorrendo, «with a floor-plan minimap tracking your position». In più: i materiali scelti si «appuntano» e viaggiano fino al modulo di contatto; un calcolatore di onorario passa le cifre al modulo.
- Da prendere in prestito: la **mini-pianta che segue la posizione**. È la versione piccola e leggera dell'idea B.
- Per il geometra: mini-pianta nel cartiglio; un puntino si sposta di stanza in stanza mentre scorri.
- Peso: il modello è medio-pesante (WebGL nella testata). La mini-pianta da sola è leggera: un SVG e un `IntersectionObserver`.

### B5. Concept Plus, Dubai (vero) — [scheda dell'agenzia: solo testo]
- Indirizzo: https://adnika.com/case-studies/concept-plus/
- Cosa dice: la home è un filmato che avanza scorrendo dentro un edificio; un «navigatore a pianta» salta a una delle sette stanze e uno spillo segna dove sei. Dietro ogni stanza c'è una pagina normale.
- La lezione al contrario: «phones held upright are asked to turn sideways». Chiedere di girare il telefono è un attrito che uno studio tecnico non si può permettere.
- Peso: pesante (video in 4K/1080p/720p, three.js, GSAP).

**Cosa manca (terreno libero):** tutti gli esempi aperti sono in 3D e pesanti. **Una pianta piatta in SVG, leggera, usata come indice di una home di studio professionale, non l'ho trovata** (l'unico esempio dava errore 404).

---

## C. Linee di quota, righello, scala metrica; numeri e misure come grafica

### C1. Phase Surveys (studio vero) — [testo + schermata computer e telefono]
- Indirizzo: https://www.phasesurveys.com/
- Cosa vede la persona: tutta la finestra ha una **cornice da tavola** con numeri in alto e in basso (1–8) e lettere ai lati (A–F). In basso a sinistra c'è il simbolo degli assi X-Y. Accanto alla nuvola di punti c'è una piccola tabella che cambia: «PTS 2,600 / AZ 23.5° / EL 35.5°». Tre linguette: «01 Capture, 02 Plan, 03 Model». Nel testo compare una barra di scala «0 — 5 m». Sotto l'esempio c'è scritto «Made-up example building».
- Perché funziona: è uno studio vero che usa i propri strumenti come grafica, senza esagerare. La cornice è sottilissima e non disturba la lettura. E dichiara che l'edificio di esempio è inventato.
- Da prendere in prestito: la cornice con riferimenti; la tabellina di valori veri; la dicitura onesta sotto gli esempi.
- Per il geometra: cornice con lettere e numeri come su una tavola A1; in un angolo il nord e la scala; valori veri (foglio, particella, quota) solo dove hanno senso.
- Sul telefono (visto): la cornice sparisce, resta la carta millimetrata chiara di fondo. Giusto così.
- Peso: cornice e scala sono leggere (bordi e testo). La nuvola di punti animata è media.

### C2. Kodza, «Dimension Lines» (componente) — [testo + schermata]
- Indirizzo: https://kodza.dev/components/dimension-lines/
- Cosa vede la persona: una testata «quotata» come un disegno. Linee con frecce misurano i **margini veri**, le colonne, la larghezza e l'altezza del titolo, e si ricalcolano se cambi la larghezza della finestra. In alto a destra: «Sheet A-01 · scale 1:1 · units px». Le quote si aprono una alla volta all'ingresso.
- Perché funziona: i numeri non sono finti. Se la colonna è larga 480, la quota dice 480.
- Da prendere in prestito: quotare la pagina stessa con misure vere.
- Per il geometra: le quote possono essere in «metri del sito» con una scala dichiarata (per esempio 1 px = 1 cm), ma devono restare coerenti ovunque.
- Sul telefono: non visto. Le quote sopra un titolo piccolo affollano: tenerne una o due.
- Peso: leggero. Dichiarato «No dependencies» (SVG e poco JavaScript).

### C3. Il righello che scorre con la pagina (articolo di Riksi sul sito ArtCraft) — [solo testo]
- Indirizzo: https://riksi.com/blog/dev/css/css-scroll-ruler-sticky-section-titles/
- Cosa descrive: una striscia fissa larga 60 px sul bordo destro. Dentro, un righello **alto quanto tutta la pagina**, con una tacca ogni 1% e una lunga ogni 10%, che scorre insieme al contenuto «come un metro a nastro». Le tacche sono due sfumature CSS ripetute, senza immagini. Un contatore mostra la posizione («019%»). La striscia ha `role="scrollbar"` per chi usa lettori di schermo.
- Avvertenza scritta dall'autore (ottobre 2026): contatore e banda usano le animazioni guidate dallo scorrimento; funzionano in Chrome, Edge e Safari 26+; in Firefox le nasconde. (Da fine ottobre 2026 Firefox 159 le supporta: vedi tabella.)
- Per il geometra: il righello misura la pagina in metri: «sei a 12,40 m di 31,00».
- Sul telefono: striscia di 60 px troppo larga; meglio una riga di 4–6 px con il numero vicino alla barra in basso.
- Peso: righello leggero (solo CSS). I titoli che ruotano lettera per lettera sono medi e non servono.

### C4. Metro a nastro come barra di avanzamento (esempio di codice) — [solo testo]
- Indirizzo: https://webdevpuneet.com/ui-snippets/scroll-tape-measure-progress/
- Cosa descrive: un metro giallo fissato in alto. La lama esce dalla custodia mentre scorri, con tacche ogni dieci unità, un gancio in punta e un contatore da 0 a 100 cm. La lama è sempre a larghezza piena e viene **scoperta** con `clip-path`, così le tacche non si schiacciano. Ha `role="progressbar"`.
- Da prendere in prestito: scoprire, non allargare; dare un nome e un valore leggibile dalle tecnologie assistive.
- Peso: l'esempio usa GSAP (medio). La stessa cosa si fa con solo CSS dove c'è supporto.
- Nota: il giallo da cantiere stonerebbe con blu marina e mattone. Serve una versione da disegno, non da ferramenta.

### C5. Datum su Vercel (dimostrativo): curve di livello e quote come titoli — [testo + schermata]
- Indirizzo: https://datum-design.vercel.app/
- Cosa vede la persona: fondo di curve di livello sottili, alcune blu, generate dalle coordinate del progetto (c'è scritto il «seed»). Sotto ogni progetto: coordinate e quota («62.2931° N 6.7368° W · +212 m»). La sezione «idea» è etichettata «± 0.00 m», quella dello studio «12,045 km apart».
- Perché funziona: ogni titolo di sezione ha a fianco **una misura vera** al posto della solita etichetta.
- Per il geometra: «Dal 1985 · 41 anni», «Raggio di lavoro · 35 km», «Quota studio · +64 m s.l.m.». Solo numeri veri.
- Peso: medio (le curve sono calcolate). Un SVG statico di curve è leggero.

### C6. Carta millimetrata con righelli e mirino (esempio) — [solo testo]
- Indirizzo: https://www.designlounge.live/p/background-graph-paper
- Cosa descrive: griglia vera da 1 mm fatta con sfumature CSS, righelli in alto e a sinistra, mirino che segue il puntatore con lettura «X 135.0 Y 055.0 mm». «La griglia, i righelli, la lettura e il disegno condividono una sola scala.» Dichiarati 14,4 KB e 210 righe.
- Da prendere in prestito: una sola scala per tutto. Il mirino è da computer, non da telefono.
- Peso: leggero.

---

## D. Sezioni «documento»: scheda, verbale, checklist, voci NON controllate, fascicolo

### D1. Phase Surveys: «misurato o presunto» (studio vero) — [testo]
- Indirizzo: https://www.phasesurveys.com/ (sezione «Why survey quotes differ, and how to choose»)
- Cosa legge la persona: quattro motivi per cui due preventivi sono diversi: precisione, **«Measured or assumed»**, controllo, chi è sul posto. Frasi chiave: «Su un disegno il dettaglio presunto sembra identico a quello misurato, finché qualcuno non apre un muro. La nostra dichiarazione di rilievo vi dice quale è quale.» Per i sottoservizi: «with the limits of detection stated». Sotto un disegno: «Illustration of the risk, not to scale». Sui video: «Tours load from Matterport (US) only when you press a button».
- Perché funziona: la trasparenza è l'argomento di vendita. Dice cosa **non** garantisce e per questo ci si fida del resto.
- Da prendere in prestito: la coppia «misurato / presunto» e l'abitudine di mettere una dicitura onesta sotto ogni esempio.
- Per il geometra: «Verificato da noi / Dichiarato dal cliente / Non verificato». È il cuore dell'idea D.
- Peso: leggero (è testo).

### D2. Inspected (demo di un'app per sopralluoghi) — [solo testo, pagina brevissima]
- Indirizzo: https://inspected.io/demo/demo.html
- Cosa si legge: note di sopralluogo voce per voce («La crepa va dall'angolo della finestra alla linea del soffitto. Asciutta al tatto») e la riga: **«Items unanswered — You can still submit — they'll be marked as not checked.»**
- Da prendere in prestito: lo stato «non controllato» è uno stato normale, scritto, non un buco.
- Peso: leggero.

### D3. PressJet, modello di rapporto di sopralluogo — [solo testo]
- Indirizzo: https://pressjet.dev/docs/catalog/inspection-report/
- Cosa descrive: rapporto di due pagine A4: testata dell'immobile, dati, valutazione, quattro foto con didascalia, **tabella con esito PASS / FAIL / N.A.**, rilievi con priorità e stima, firma. I tre esiti hanno tre segni diversi: bordo pieno, fondo grigio, **bordo tratteggiato** per «non applicabile». Nelle note si legge «Camera survey not in scope». Accanto alla firma c'è la dichiarazione dei limiti: il rapporto «non copre difetti nascosti… oltre le voci elencate». In alto i conteggi: 16 controllate, 11 superate, 4 no, 1 non applicabile.
- Da prendere in prestito: tre stati con tre segni che si leggono anche in bianco e nero; i conteggi in testa; i limiti scritti vicino alla firma.
- Per il geometra: tabella «Cosa controlliamo in una verifica di conformità»: ✓ controllato, ✗ difforme, tratteggio = non compreso nell'incarico.
- Sul telefono: una tabella a cinque colonne non entra; ogni riga diventa una scheda.
- Peso: leggero. È un modello per PDF, non un sito: serve come schema.

### D4. Mosby's Files di tubik studio (archivio vero, premiato) — [scheda dello studio + articolo: solo testo]
- Indirizzi: https://tubikstudio.com/works/mosbyfiles e https://abduzeedo.com/mosbys-files-archival-web-design-tubik-studio
- Cosa descrivono: quattro cassetti impilati, uno per colore; dalle cartelle sporgono linguette arrotondate con i nomi. Cliccando una linguetta la cartella si apre senza perdere il resto. Dentro: fogli forati, schede colorate, graffette. Lo studio dichiara: «a CSS-only skeuomorphic folder system… tabs, folders, and paper textures render entirely without JavaScript». Il piè di pagina allinea sette frecce del nord sopra una barra di scala «0–32».
- Perché funziona: la classificazione **è** la navigazione.
- Da prendere in prestito: linguette = categorie; cartella aperta senza cambiare pagina; fatto solo con CSS.
- Per il geometra: quattro cartelle (Rilievi, Catasto, Conformità, Progettazione). Molto meno arredo: niente forbici e graffette, solo carta, linguetta e timbro.
- Sul telefono (dichiarato nell'articolo): le linguette ruotano di 90° e vanno sul margine destro.
- Peso: dichiarato solo CSS, quindi leggero come tecnica; le trame di carta possono pesare come immagini.
- Limite: il sito dal vivo non l'ho aperto.

### D5. Datum per Framer: distinta e «verbali» (dimostrativo) — [testo]
- Indirizzo: https://datum-v1.framer.website/
- Cosa si legge: sezione «10 — DELIVERABLES»: tabella «Item / Description / Format / Qty» con totale («08 line items, 12 formats»). Le testimonianze si chiamano «Field reports» e chiudono con un esito da collaudo: «NO DEFECTS FOUND · INSPECTED 2026-03-11», «APPROVED FOR ISSUE».
- Da prendere in prestito: «cosa ricevi» come distinta con quantità e formato; recensioni con data e riferimento alla pratica.
- Per il geometra: «Cosa ricevi con un rilievo: 1 planimetria DWG, 1 PDF firmato, 1 relazione…».
- Peso: leggero (una `<table>`).
- Esempi minori, letti solo nei risultati di ricerca: Beamline «Condition checklist» (le voci «not checked yet» sono tenute a parte in fondo) https://beamline.io/components/condition-checklist ; Folderfolio, modello a schedario con «Index card», «Status: OPEN», «Delivery Register» https://folderfolio.pages.dev/

**Cosa manca (terreno libero):** la voce «non controllato» l'ho trovata in app, modelli e nel testo di Phase Surveys. **Uno studio professionale che mostra sul proprio sito una checklist pubblica con le voci NON controllate ben dichiarate non l'ho trovato.**

---

## E. Bivio iniziale «chi sei / cosa ti serve» e auto-controllo che porta al contatto

### E1. Compass Land Surveying (studio vero di topografi, Canada) — [testo + schermata telefono]
- Indirizzo: https://compasssurveys.com/
- Cosa vede la persona: subito dopo la foto iniziale: **«What brings you here?»** con tre porte: «Planning to build?», «Municipal requirement?», «Boundary concern?». Ognuna ha una riga di spiegazione. Poi tre passi («Consult & quote, Field survey, Plan & delivery»), le domande «Before your survey» e il modulo «Tell us about your project». Tutto in inglese e cinese.
- Perché funziona: le tre porte sono **situazioni**, non servizi.
- Da prendere in prestito: nominare le situazioni con le parole del cliente.
- Per il geometra: «Devo vendere casa», «Devo fare dei lavori», «Ho un problema di confine», «Ho ereditato un immobile».
- Sul telefono (visto): le porte sono nel secondo schermo, sotto una foto grande. Meglio metterle nel primo.
- Peso: leggero. Limite: le porte portano avanti, non riordinano la pagina.

### E2. GoBrianMason, «My Home Plan» (agente immobiliare vero) — [testo + schermata telefono]
- Indirizzo: https://www.gobrianmason.com/journey/
- Cosa fa la persona: sceglie tra cinque partenze: comprare, vendere, vendere e comprare, trasferirsi, **«I'm still figuring it out»**. Poi poche domande diverse per ogni strada. Alla fine: **«Here's what the site heard»**: il riepilogo si può correggere prima di diventare una «consultation brief».
- Le promesse scritte: «No registration required. No chatbot. No fake valuation. No automatic CRM record.» e «Your answers stay in this browser tab unless you choose to take another action».
- Perché funziona: c'è la via d'uscita per chi non sa; ogni domanda spiega perché viene fatta («Why this matters»); il riepilogo dà controllo.
- Da prendere in prestito: «ecco cosa ha capito il sito»; le promesse negative; l'opzione «non lo so ancora».
- Per il geometra: tre domande e poi un messaggio già scritto da mandare per posta elettronica o WhatsApp.
- Sul telefono (visto): schede grandi, una per riga, facili da toccare.
- Peso: medio (stato tenuto in JavaScript). Con tre domande resta leggero.

### E3. Phase Surveys: preventivo già compilato (studio vero) — [testo + schermata telefono]
- Indirizzo: https://www.phasesurveys.com/
- Cosa vede la persona: sopra l'elenco dei rilievi: **«Tap a survey to start a quote with it already filled in.»** Ogni scheda finisce con «Start a quote».
- Da prendere in prestito: è la forma più semplice dell'idea. Il servizio toccato arriva già scritto nel modulo.
- Peso: leggero (un parametro nell'indirizzo e due righe di JavaScript).

### E4. Aerie: tre scelte che compongono una frase (dimostrativo) — [testo + schermata]
- Indirizzo: https://aerie.baroc.dev/ (ultima sezione, «Tell us where the land is.»)
- Cosa vede la persona: tre colonne di opzioni (tipo di terreno, superficie, anno). Sotto si compone una riga: «Brief: Garden plot · 100–200 m² · 2027» e il pulsante «Email the brief →» apre la posta con il testo già pronto. Accanto: indirizzo e «Copy address».
- Da prendere in prestito: il modulo ridotto a una frase che si scrive da sola. Nessun campo libero obbligatorio.
- Per il geometra: «Pratica: vendita · appartamento · Comune di … · entro 2 mesi».
- Peso: leggero (collegamento `mailto:` composto con JavaScript).

### E5. Zoom Casa (vero, vendita immobili) — [solo testo dai risultati di ricerca]
- Indirizzo: https://zoomcasa.com/
- Cosa si legge: «What best describes your situation?» con quattro schede, tra cui «I'm not sure yet»; «See your options in 60 seconds. No email required.»
- Da prendere in prestito: dire quanto tempo ci vuole e che non serve lasciare l'indirizzo.
- Esempio minore: Airdrie Alive, due domande e la frase «Nothing you choose here is saved or sent anywhere» https://www.localcochranewebdesign.com/work/airdrie-alive (scheda, sito non ancora pubblico).

**Cosa manca (terreno libero):** tutti gli esempi **mandano altrove** (un'altra pagina o una procedura a passi). **Una home che, dopo la scelta, riordina o riscrive le proprie sezioni sul posto non l'ho trovata.**

---

## F. Archivio o linea del tempo per decenni; contatori con numeri veri

### F1. Museo Kartell (azienda vera) — [solo testo]
- Indirizzo: https://www.kartell.com/us/en/ktus/st/museo
- Cosa si legge: la storia ha un selettore di decenni «'50 '60 '70 '80 '90 '00 '10 '20», poi l'anno («1949»). I numeri sono precisi e veri: «circa 8.000 oggetti… oltre 700 progetti, 6.000 disegni e 30.000 fotografie».
- Da prendere in prestito: i decenni come linguette; numeri con la loro unità.
- Per il geometra: '85–'94, '95–'04, '05–'14, '15–'24, oggi. Per ogni decennio uno strumento (tecnigrafo, stazione totale, GPS, drone) e un fatto.
- Peso: dipende dal sito; l'idea è leggera (linguette e `scroll-snap`).

### F2. George Nakashima Woodworkers (bottega di famiglia vera) — [solo testo]
- Indirizzo: https://nakashimawoodworkers.com/philosophy/history-team/
- Cosa si legge: una sola pagina con indice interno (Timeline, George, Mira, Kevin, Team). La linea del tempo è fatta di anno + titolo + un paragrafo. Storia, famiglia e squadra stanno insieme.
- Perché funziona: nelle imprese di famiglia la storia e le persone sono la stessa cosa.
- Da prendere in prestito: unire «archivio» e «persone» (idee F e I) in un'unica sezione.
- Peso: leggero.

### F3. Thorp Modelmakers Archive (archivio universitario vero) — [solo testo]
- Indirizzo: https://thorp.aub.ac.uk/
- Cosa si legge: «40.000 fotografie e documenti», «2.000 fotografie digitalizzate», dal 1890 al 1995. Due modi di entrare: tutte le schede di catalogo oppure solo le immagini. In evidenza i **tipi di documento**: fotografie, registri contabili e libri degli ordini, materiale pubblicitario, modelli e disegni.
- Da prendere in prestito: dire con onestà quanto è digitalizzato; ordinare per tipo di documento.
- Per il geometra: «Archivio dello studio: N pratiche dal 1985» solo se il numero è contato davvero.
- Peso: leggero.

### F4. Eames Office, «1988–oggi» (vero) — [solo testo dai risultati di ricerca]
- Indirizzo: https://www.eamesoffice.com/1988-today/
- Cosa si legge: i decenni sono titoli enormi («1980s», «1990s»…) e sotto righe secche «anno – fatto».
- Da prendere in prestito: il decennio come titolo grande in Playfair, le voci come registro.
- Peso: leggero.

### F5. La cassettiera di Aerie e i cassetti di Mosby's Files — [vedi A2 e D4]
- Aerie: «Four sheets from the chest»: scorri per estrarre il foglio successivo, oppure scegli dalle linguette del cassetto (A-201 … A-204); sul telefono scorri di lato.
- Mosby's Files: quattro cassetti impilati con linguette colorate.
- Da prendere in prestito: il cassetto con linguette, uno per decennio.
- Esempio minore: archivio Sykes-Pickavant «By Decade», ogni decennio con un soprannome https://www.sparchive.org/topics/history/by-decade/ (letto nei risultati di ricerca).

**Contatori con numeri veri visti:** Datum per Framer («MEASURED, NOT ESTIMATED»), Aerie («Average plan 190 m²», «Northernmost site 69.6° N»), Kartell, Thorp.
**Cosa manca:** archivi per decenni li fanno musei e aziende. **Uno studio tecnico che mostra il proprio archivio pratiche per decenni, con numeri contati, non l'ho trovato.**

---

## G. Mappa del territorio in SVG; particelle catastali come motivo

### G1. Rohrreinigung Campanella (impresa di famiglia vera, dal 1996) — [testo + schermata]
- Indirizzo: https://rohrreinigung-campanella.de/einzugsgebiet
- Cosa vede la persona: a sinistra il contorno del territorio su una carta quadrettata chiarissima. Dentro, un puntino grigio per ogni comune; la sede è un punto rosso con il nome; i punti di raccolta fuori dal confine sono collegati alla sede con linee tratteggiate. A destra una tabella: comune e numero di telefono locale. Sotto, due elenchi: comuni dove lavorano spesso e «tutti i 39 comuni». Indicazione: «Passate sulla mappa per scegliere un luogo». In piccolo: «Geometrie: OpenStreetMap (ODbL)».
- Perché funziona: è disegnata a mano, con i colori del sito, e accanto c'è l'elenco scritto (che è quello che serve davvero, anche a Google).
- Da prendere in prestito: contorno + punti + sede evidenziata + elenco di testo accanto; citare la fonte della geometria.
- Per il geometra: contorno dei comuni serviti, sede in mattone, comuni in blu marina, griglia come una mappa catastale. La geometria di OpenStreetMap si può usare citandola.
- Sul telefono: non visto. Passare sopra con il puntatore non esiste: deve valere il tocco e deve bastare l'elenco.
- Peso: leggero (un SVG nella pagina).

### G2. Mappa a blocchi con elenco collegato (componente di First CH) — [testo + schermata]
- Indirizzo: https://designs.first-ch.com/en/d/area-coverage-map
- Cosa vede la persona: una mappa **schematica** a blocchi irregolari, non geografica. Quattro livelli: servizio in giornata, giorno dopo, «da concordare» (a **tratteggio**), fuori zona. Mappa ed elenco si illuminano insieme; una ricerca per nome filtra entrambi. Per l'area scelta compaiono costo di trasferta e prima data utile. C'è scritto che lo schema «non corrisponde a forma e superfici reali».
- Perché funziona: risponde alla domanda del cliente («venite da me? quanto costa?»), non a «dove siete».
- Da prendere in prestito: la domanda rovesciata; il tratteggio per «da concordare»; la dichiarazione che è uno schema.
- Per il geometra: i blocchi irregolari ricordano già le particelle. Qui può nascere il motivo catastale.
- Peso: dichiarato senza immagini e senza dipendenze, ma è un componente React. Rifatto a mano è leggero.

### G3. «Kde působíme», sei vesti per la stessa zona (galleria ceca) — [solo testo dai risultati di ricerca]
- Indirizzo: https://webrenovace.cz/prvky/kam-jezdime
- Cosa si legge: la stessa informazione in sei stili. Due utili: lo «svizzero» con una **scala delle distanze** (0 km – 15 km – 30 km – oltre) e una tabella a fasce; quello «da rivista» con un **indice dei comuni dalla A alla Z**, ognuno con il costo di trasferta.
- Da prendere in prestito: la zona come scala metrica (si lega all'idea C) e come indice alfabetico (si lega all'idea F).
- Peso: leggero.

### G4. MAPS, topografi a Salonicco (studio vero) — [solo testo dai risultati di ricerca]
- Indirizzo: https://mapsoe.gr/en/
- Cosa si legge: offrono una **mappa catastale gratuita**: si cerca una particella con il codice catastale di 12 cifre e si scarica il confine. «Free, no sign-up. The information is indicative and comes from public services.» Ogni servizio ha la riga «For: proprietari, notai, avvocati».
- Da prendere in prestito: il codice della particella come porta d'ingresso; la riga «Per chi».
- Peso: lo strumento è pesante. La riga «Per chi» è leggerissima.

### G5. Curve di livello come sfondo (Datum su Vercel) — [vedi C5]

**Cosa manca (terreno libero):** **le particelle catastali (foglio, mappale, subalterno) come motivo grafico o come modo di numerare le sezioni non le usa nessuno** dei siti aperti.

---

## H. Domande, prezzi e tempi presentati in modo non banale

### H1. Turner Wall Architects (studio vero) — [testo; schermata presa ma troppo piccola per leggere]
- Indirizzo: https://www.turnerwall.co.uk/fees/
- Cosa legge la persona: «How we charge.» Poi «What shapes the fee?» con tre fattori. Poi tre casi tipo, ognuno con il budget dell'opera e **sei fasi con il prezzo accanto** («Stage 01: Feasibility & Brief £150/hour … Stage 03: Planning Application £2,700 … Stage 06: Construction £300/week») e l'elenco di ciò che è compreso. Chiude: «Statutory fees and other consultant fees are separate.»
- Perché funziona: non dà «il prezzo» ma **tre esempi completi** in cui riconoscersi.
- Per il geometra: tre pratiche tipo (planimetria catastale, verifica di conformità per vendita, pratica edilizia), ognuna con righe, prezzo «da… a…» e **spese degli enti su una riga separata**.
- Peso: leggero.

### H2. Mountain Fold Architecture (studio vero) — [solo testo dai risultati di ricerca]
- Indirizzo: https://mountainfold.uk/designing-your-project-together/
- Cosa si legge: una tabella «Fase / Cosa succede / Durata / Onorario tipico». C'è una riga senza numero di fase e senza onorario: **«Planning process — 8–52 weeks»**: è il tempo del Comune, non dello studio.
- Da prendere in prestito: separare a vista **i tempi nostri dai tempi degli enti**.
- Per il geometra: righe dello studio in blu, righe «Comune», «Catasto», «Soprintendenza» in crema con tratteggio.
- Sul telefono: quattro colonne sono strette; ogni fase diventa una scheda.
- Peso: leggero.

### H3. Planform (dimostrativo): onorari come elenco tavole, fasi con linea rossa — [scheda]
- Indirizzo: https://nerdsharks.com/portfolio/planform-architects
- Cosa dice la scheda: «Fees read like a drawing register, and the stages of a project fill in as a red line draws across them.» E il prezzo della prima visita è nel pulsante del cartiglio.
- Da prendere in prestito: è il più vicino a «tempi come diagramma». La linea rossa che avanza sulle fasi.
- Peso: leggero-medio (linea SVG).

### H4. Datum per Framer: registro a settimane e tariffe indicative (dimostrativo) — [testo]
- Indirizzo: https://datum-v1.framer.website/
- Cosa si legge: «07 — BUILD LOG · TYPICAL ENGAGEMENT / 8 WEEKS»: quattro righe con settimana («WEEK 02–03»), nome, descrizione e **stato** (SHIPPED, IN PROGRESS, QUEUED). Poi «INDICATIVE RATES — 2026» con «from £6,000».
- Da prendere in prestito: l'anno accanto ai prezzi; lo stato accanto a ogni fase.
- Peso: leggero.

### H5. Aerie: domande numerate con risposte in numeri (dimostrativo) — [testo + schermata]
- Indirizzo: https://aerie.baroc.dev/
- Cosa si legge: «Questions before the first line.» Sei domande «Q.01 … Q.06». Le risposte hanno cifre: «circa 18 mesi: tre per rilievo e schizzo, cinque per l'approvazione, dieci in cantiere». Visivamente resta una fisarmonica.
- Da prendere in prestito: numerare le domande come note di tavola; rispondere con numeri.
- Peso: leggero.

### H6. Due esempi minori veri — [solo testo dai risultati di ricerca]
- HR Jess: tabella con tre colonne di costo (studio, Comune, controllo edilizio) e asterisco: sono oneri «not payable to HR Jess». https://hrjess.co.uk/toolkit/our-service-and-fees/
- Phase Surveys: invece dei prezzi spiega **perché i preventivi sono diversi** (vedi D1).

**Cosa manca (terreno libero):** tabelle chiare ce ne sono. **Un «preventivo spiegato riga per riga» (un preventivo vero con note a margine) e i tempi disegnati come diagramma a barre non li ho trovati su siti di studi veri.**

---

## I. Persone / studio di famiglia senza la griglia di facce

### I1. Square & True, «The makers» (falegnameria di famiglia vera) — [solo testo]
- Indirizzo: https://squareandtruekitchens.com/workshop/the-makers/
- Cosa legge la persona: «Nove persone fanno tutto quello che vendiamo.» Ogni persona è descritta con **cosa fa per te**: il fondatore «fa ancora di persona ogni preventivo. Se chiamate, è probabile che risponda lui» e «firma ogni lista di taglio… è l'ultimo momento in cui un errore è gratis».
- Perché funziona: le persone sono raccontate come passaggi del lavoro.
- Da prendere in prestito: «chi firma cosa»; «chi risponde al telefono».
- Per il geometra: «Rilievi sul posto: … Pratiche catastali: … Firma e deposito: …».
- Peso: leggero. Non so se la pagina mostra anche fotografie: ho letto solo il testo.

### I2. Nakashima: storia, famiglia e squadra insieme (vero) — [vedi F2]
- Da prendere in prestito: i legami scritti («figlia di», «entrato nel 1974») invece dei soli titoli.

### I3. Ennis & Brown (famiglia, tre generazioni dal 1989) — [solo testo dai risultati di ricerca]
- Indirizzo: https://www.ennisandbrown.co.uk/pages/about-us
- Cosa si legge: storia in prima persona, il vecchio logo, e un oggetto vero: «la tabella delle altezze di famiglia» all'ingresso del negozio, dal nonno al pronipote.
- Da prendere in prestito: **un oggetto vero** dello studio al posto delle facce.
- Per il geometra: il primo timbro del 1985, il tecnigrafo, la prima tavola firmata.

### I4. Datum su Vercel: persone come misura (dimostrativo) — [testo + schermata]
- Indirizzo: https://datum-design.vercel.app/
- Cosa si legge: «Seven people, two rooms.» con la quota «12,045 km apart», e «Chi rileva un sito è lo stesso che lo vede consegnato».
- Per il geometra: «Tre persone, una stanza, dal 1985».

### I5. Phase Surveys e Compass: persone dentro l'argomento qualità (veri) — [testo]
- Phase: «Who is on site: A trained field surveyor carries out every survey, with a senior surveyor behind each job.»
- Compass: il fondatore con titolo e ciò che controlla di persona.

**Cosa manca (terreno libero):** **persone presentate con firma, timbro e numero di iscrizione all'albo, o come «organigramma disegnato», non le ho trovate.**

---

## J. Chiusura, piè di pagina, pagina 404, pagina «grazie»

### J1. ecoLINEAR Studio, «Drawing sheet footer» (studio vero, scheda su Awwwards) — [scheda: schermata]
- Indirizzo: https://www.awwwards.com/inspiration/drawing-sheet-footer-submission-6a70f717d323c533058568
- Cosa ho visto: il nome dello studio enorme, a tutta larghezza, tra due righe sottili. Sotto, una fila di voci piccole in maiuscolo (contatti, due telefoni, posta, Instagram). In basso a destra una fila di **caselle minuscole da cartiglio**. Fondo grigio chiaro, lettere color terra.
- Altri elementi dello stesso sito elencati nella scheda: «Cursor coordinate readout», «Horizontal projects index».
- Da prendere in prestito: il piè di pagina è il cartiglio finale della tavola.
- Per il geometra: nome in Playfair grande, poi caselle: indirizzo, P.IVA, Collegio e numero, «Tavola 06 di 06», «Rev. dicembre 2026».
- Peso: leggero. Limite: non ho aperto il sito dello studio.

### J2. Casa Mateus: si finisce dove si è partiti — [vedi B1]
- Alla fine torna il foglio iniziale, una frase, **un solo pulsante**. Niente modulo.

### J3. Aerie: chiusura con coordinate e ora locale — [testo + schermata]
- «Bergen, Norway 60.39° N · 5.32° E --:-- local time» e l'indirizzo di posta con «Copy address».
- Per il geometra: coordinate dello studio e «Oggi siamo aperti fino alle 18:30» (vero, calcolato dall'orario).

### J4. GOV.UK, modello di pagina di conferma — [solo testo]
- Indirizzo: https://design-system.service.gov.uk/patterns/confirmation-pages/
- Cosa dice: la conferma deve avere un numero di riferimento, **cosa succede adesso e quando**, i contatti, un modo per conservare una copia. Avverte: alcune persone salvano la pagina come ricevuta, quindi deve funzionare anche quando ci tornano.
- Da prendere in prestito: è la lista delle cose obbligatorie per la pagina «grazie».
- Peso: leggero.

### J5. Flow, «Wax seal» (esempio di conferma) — [solo testo]
- Indirizzo: https://flow.donta.io/screens/success/wax-seal
- Cosa descrive: dopo l'invio riuscito il foglio si piega, entra in una busta e un timbro imprime il **numero di riferimento** nella ceralacca. Accanto, in testo: cosa è stato inviato, a chi, quando, il riferimento con pulsante «Copia», una mini linea del tempo «What happens next», la frase «Nothing else is needed from you» e dieci minuti per correggere. Regole scritte: «Mai festeggiare prima che abbia funzionato davvero»; se l'invio fallisce si conserva tutto. Dichiarato: un solo file HTML senza librerie.
- Per il geometra: niente ceralacca. Un **timbro di protocollo**: «Ricevuto · 9 dic 2026 · n. 2026/0412», poi «Cosa succede adesso: entro 1 giorno lavorativo vi richiamiamo».
- Peso: leggero-medio (animazione CSS).

### J6. Pagine 404
- Su Awwwards ho aperto solo gli elenchi (per esempio «Bear 404», particelle animate: https://www.awwwards.com/inspiration/bear-404-bear-architecture-office). Aerie, Halvorsen e il modello Datum dichiarano una pagina 404 ma non le ho aperte.

**Cosa manca (terreno libero):** **una 404 e una pagina «grazie» in stile protocollo / timbro per uno studio tecnico** («Foglio non trovato», «Pratica n. … ricevuta») non le ho viste dal vivo.

---

## Terreno libero: idee per cui non ho trovato niente di simile

1. **Cartiglio = navigazione + barra per il pollice sul telefono**, in un solo elemento.
2. **Pianta piatta in SVG, leggera, come indice della home** (gli esempi aperti sono tutti 3D).
3. **Foglio / particella / subalterno** come motivo grafico e come numerazione delle sezioni.
4. **Home che si riordina sul posto** dopo il bivio (gli esempi mandano altrove).
5. **Checklist pubblica con le voci NON controllate** dichiarate, sul sito di uno studio.
6. **Preventivo vero spiegato riga per riga** e **tempi come diagramma a barre**, con i tempi degli enti separati.
7. **Persone senza facce**: firme, timbri, numero di albo.
8. **404 e «grazie» in stile protocollo**.
9. **Archivio pratiche per decenni** di uno studio tecnico, con numeri contati.
10. **Il timbro** come elemento d'interfaccia (stato «verificato», data, firma): visto solo come effetto scenico.

---

## Tabella tecnica: stato al 9 dicembre 2026

Fonti aperte oggi:
- Dati di caniuse (aggiornati il 7 dicembre 2026) e pagine caniuse.com delle singole funzioni.
- Dati di compatibilità di MDN (browser-compat-data) e pagine MDN.
- web.dev, «New to the web platform in October 2026» (29 ottobre 2026): https://web.dev/blog/web-platform-10-2026
- Web features explorer: https://web-platform-dx.github.io/web-features-explorer/features/scroll-driven-animations/

Versioni correnti secondo caniuse: Chrome 158, Edge 158, Firefox 161, Safari e iOS Safari 27.2, Samsung Internet 31.

| Funzione | Chrome / Edge | Safari e iOS | Firefox | Supporto globale (caniuse) | Se manca |
|---|---|---|---|---|---|
| Animazioni guidate dallo scorrimento: `animation-timeline: scroll()` / `view()` | dalla 115 (luglio 2023) | dalla 26.0 (settembre 2025) | dalla 159 (27 ottobre 2026) | 90,07% | La pagina deve essere già completa senza animazione. Mettere le regole dentro `@supports (animation-timeline: scroll())`. Chi non le ha vede lo stato finale fermo. In alternativa poche righe di JavaScript con `IntersectionObserver`. |
| View Transitions tra pagine: `@view-transition { navigation: auto }` | dalla 126 | dalla 18.2 | **no** nella 161 (solo transizioni nella stessa pagina, dalla 144). I dati MDN indicano la 162, non ancora uscita. | 87,99% (+1,91% parziale) | Nessuna alternativa necessaria: la pagina cambia normalmente, senza effetto. Non costruirci sopra niente di indispensabile. |
| `position: sticky` | piena dalla 91 (parziale dalla 56) | da Safari 13 senza prefisso; iOS da 8 | piena dalla 59 (parziale dalla 32) | 97,2% | Vedi avvertenza 3 sui contenitori con `overflow`. |
| `scroll-snap` | dalla 69 | dalla 11 | dalla 68 | 97,32% | Senza, la fila scorre libera: va bene lo stesso. |
| `:has()` | dalla 105 | dalla 15.4 | dalla 121 | 96,04% | Scrivere prima lo stile base; usare `:has()` solo per migliorare. Se serve davvero, una classe aggiunta con JavaScript. |
| Container queries (dimensione) | dalla 106 | dalla 16.0 | dalla 110 | 95,96% | Media queries come base. Le «style queries» sono solo parziali in Chrome e Safari: non usarle. |
| `popover` | dalla 114 | dalla 17.0 | dalla 125 | 93,96% | `<dialog>` oppure `<details>`. Il valore `popover="hint"` è troppo nuovo (Safari dalla 27.3, non ancora corrente): evitarlo. |
| `<details name>` (fisarmonica esclusiva) | dalla 120 | dalla 17.2 | dalla 130 | 93,06% | Senza supporto restano aperti più pannelli insieme: accettabile. Se non va bene, sei righe di JavaScript sull'evento `toggle`. |

Note sui numeri:
- Le percentuali sono quelle scritte oggi su caniuse.com. Per `position: sticky`, `scroll-snap`, `:has()`, container queries e View Transitions vengono dal file dati di caniuse del 7 dicembre.
- web.dev conferma: con Firefox 159 le animazioni guidate dallo scorrimento sono diventate «Baseline Newly available» (ottobre 2026). MDN scrive «Baseline 2026 Newly available». «Newly» vuol dire che i dispositivi non aggiornati restano fuori.
- MDN segna `@view-transition` come «Limited availability» (non Baseline).

---

## Avvertenze tecniche

1. **iPhone non aggiornati.** Nei dati d'uso di caniuse, Safari su iOS vale circa 13,3 punti del traffico mondiale; circa 9,9 sono su iOS 26 o 27. Quindi **circa un iPhone su quattro è ancora su iOS 18 o precedente** e non ha le animazioni guidate dallo scorrimento. È un dato mondiale: in Italia può essere diverso. Il righello che misura la pagina e il puntino sulla mini-pianta devono essere un di più.
2. **Niente sezioni «bloccate» a lungo.** La home di Aerie, catturata intera, era alta 65.000 pixel per via dei blocchi allo scorrimento. Sul telefono è faticoso e confonde. Preferire lo scorrimento normale, o orizzontale nativo con `scroll-snap`.
3. **`sticky` dentro `overflow`.** caniuse lo scrive chiaro: un elemento `sticky` si aggancia al primo antenato che ha `overflow: hidden`, `scroll` o `auto`, anche se non è quello che scorre davvero. Risultato: «non si attacca». Rimedio: sugli antenati usare `overflow: clip` (supporto 96,95% secondo caniuse) oppure spostare l'`overflow` su un altro contenitore. Inoltre `sticky` non è affidabile su `thead` e `tr`: per le tabelle usare `th`.
4. **Barra fissa in basso sul telefono.** Dare al contenuto uno spazio in fondo alto quanto la barra, così non copre l'ultima riga. Tenere conto dell'area sicura in basso con `env(safe-area-inset-bottom)` e `viewport-fit=cover` (Aerie e Datum lo dichiarano nel loro meta viewport). Da provare su un iPhone vero: non l'ho potuto verificare.
5. **Mappa e pianta: mai solo «passa sopra».** Sul telefono non esiste. Ogni zona deve essere un collegamento vero e accanto deve esserci l'elenco scritto.
6. **Movimento ridotto.** Tutti i riferimenti migliori dichiarano il rispetto di `prefers-reduced-motion`: i disegni appaiono già tracciati. Da fare sempre.
7. **View Transitions tra pagine:** oggi Firefox non le ha. Solo abbellimento.
8. **Fisarmonica nativa:** `<details name>` va bene. L'apertura animata in altezza non è ancora sicura: `interpolate-size` c'è in Chrome dalla 129, non in Firefox, e in Safari solo in anteprima (dati MDN). Meglio aprire senza animazione.
9. **Numeri come grafica.** Per quote e tabelle servono cifre allineate. **A memoria, non verificato oggi:** Raleway ha di serie cifre «vecchio stile» (alte e basse). Da controllare sul file del carattere e, se è così, attivare `font-variant-numeric: lining-nums tabular-nums`.
10. **Librerie.** Quasi tutti i riferimenti con effetti forti usano GSAP, Lenis o three.js. Con «solo HTML, CSS e poco JavaScript a mano» restano fattibili: cartiglio, cornice da tavola, righello a sfumature CSS, quote in SVG, mappa SVG, cartelle con linguette in solo CSS, tabelle, bivio con messaggio già scritto, timbro di protocollo. Da lasciare stare: 3D, video legati allo scorrimento, scorrimento «liscio» artificiale.

---

## I dieci riferimenti più utili

1. Phase Surveys — https://www.phasesurveys.com/ (cornice da tavola, «misurato o presunto», preventivo già compilato, barra sul telefono)
2. Aerie Architecture — https://aerie.baroc.dev/ (tavole numerate, casella indice, cassettiera, messaggio che si scrive da solo)
3. Planform Architects — https://nerdsharks.com/portfolio/planform-architects (cartiglio come pannello con prezzo)
4. Campanella — https://rohrreinigung-campanella.de/einzugsgebiet (mappa SVG dei comuni con elenco)
5. Datum per Framer — https://datum-v1.framer.website/ (scala laterale, distinta, «verbali», registro a settimane)
6. Compass Land Surveying — https://compasssurveys.com/ (bivio per situazioni, da topografi veri)
7. GoBrianMason — https://www.gobrianmason.com/journey/ («ecco cosa ha capito il sito», barra in basso)
8. Turner Wall — https://www.turnerwall.co.uk/fees/ (tre casi tipo con prezzo per fase)
9. Kodza Dimension Lines — https://kodza.dev/components/dimension-lines/ (quote vere, senza librerie)
10. Mosby's Files — https://tubikstudio.com/works/mosbyfiles (cartelle con linguette in solo CSS)

Per la pagina «grazie»: https://design-system.service.gov.uk/patterns/confirmation-pages/
