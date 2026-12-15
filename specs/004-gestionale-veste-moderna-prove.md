# 004 — Gestionale: prove di una veste più moderna (proposta)

**Worker:** implementer
**Stato:** completata

## Obiettivo

Il cliente, 15 dicembre 2026, mandando due schermate di un gestionale immobiliare preso come esempio: «Il tipo di gestionale a livello grafico, fallo così più moderno. L'interfaccia mi piace di più così. Fai delle prove.»

Le due schermate sono in `/tmp/claude-0/s/743579053723/scratchpad/rif-gest/`:
- `esempio-cruscotto.jpg`;
- `esempio-immobili.jpg`.

Guardale, ma **non vanno copiate**: si prende lo stile, non i disegni, i testi o i nomi. Le immagini non vanno nel repository.

**Cosa piace di quelle schermate** (descrizione dell'orchestratore):
- **Fondo e riquadri:** fondo grigio chiaro neutro, tutta l'app dentro un grande riquadro con angoli molto tondi; riquadri bianchi con angoli tondi (circa 20–24 px), niente bordi duri, ombre appena accennate.
- **Barra di lato:** una «pillola» bianca verticale staccata dal bordo, con icone in cerchi; la voce attiva è un cerchio nero pieno con l'icona bianca; impostazioni, aiuto ed esci in basso, poi il cerchio della persona.
- **In alto:**
  - a sinistra titolo grande e scuro con una riga grigia sotto;
  - a destra una ricerca a pillola bianca con il bottone tondo nero e la lente;
  - due bottoni tondi bianchi (messaggi, avvisi con il pallino rosso del numero).
- **Filtri:**
  - schede a pillola dentro un riquadro (la scelta attiva è bianca e in rilievo);
  - menu a tendina semplici con icona;
  - bottone principale nero a pillola «+ Nuovo …»;
  - a destra il conteggio («448 homes · average price…»).
- **Cartellini degli immobili:**
  - in alto un disegno semplice del palazzo o della casa su un cielo pastello con due alberelli, al posto della foto;
  - sul disegno l'etichetta «In vendita / In affitto» in alto a sinistra e la stella in alto a destra;
  - sotto: prezzo grande in grassetto, indirizzo, zona · tipo con la puntina, poi camere, bagni e m² con le icone, e il cerchio della persona che lo segue.
- **Cruscotto:**
  - tre riquadri dei numeri con un'icona in un cerchio colorato tenue, il bottone «…», il numero grande, un bollino verde con la variazione e «il mese scorso …»;
  - un grafico a barre grigie con una sola barra evidenziata scura a righe oblique e un fumetto con il valore;
  - una ciambella con quattro colori pastello e il totale in mezzo.
- **In generale:** carattere senza grazie geometrico, molto spazio, colori tenui, un solo colore forte (verde scuro) per l'evidenza.

Il compito è una **proposta da far vedere al cliente**, non il programma vero: tre varianti dello stesso stile (D1, D2, D3) sulle due schermate più importanti, su computer e su telefono, in una pagina sola con i bottoni per cambiare variante. Poi il cliente sceglie.

## Aggiornamento (15 dicembre 2026): il cliente ha già scelto la D2

Il cliente ha scelto **D2 «Con i colori dello studio»** prima di vedere le prove. Quindi:
- fai **solo la D2**: niente D1 e D3, niente bottoni per cambiare variante e niente hash `#d1`/`#d3`;
- i bottoni Oggi / Immobili restano;
- le schermate richieste diventano `d2-oggi-1440.png`, `d2-immobili-1440.png`, `d2-oggi-390.png`, `d2-immobili-390.png`, `vero-d2-oggi.png` e `vero-d2-immobili.png`;
- sotto la schermata, al posto di «idea / perché / contro», scrivi in poche righe le regole della veste: colori con il loro uso, raggi degli angoli, ombre, grandezze del testo, misure della barra di lato e dei bottoni.

Questa pagina diventa il **riferimento per rifare il programma vero** nella veste D2: precisione nelle misure e nei colori conta più delle descrizioni.

Tutto il resto della spec vale com'è.

## File da toccare

Cartella nuova `docs/proposte/2026-12-15-gestionale-moderno/` (repository del sito, `/home/user/studiodesideri`):
- `index.html`: la pagina della proposta;
- `stile.css` e `pagina.js`, oppure tutto dentro `index.html`: scegli tu, ma senza librerie;
- `LEGGIMI.md`: in poche righe cosa c'è, come è fatto e i controlli fatti.

Più le schermate di controllo in `/tmp/claude-0/s/743579053723/scratchpad/w004/`.

Non toccare nient'altro: né le altre proposte, né il repository del gestionale.

## Contesto

- **Il gestionale vero** sta in `/home/user/studiodesideri-gestionale`. Leggi:
  - `docs/veste-c/LEGGIMI.md` e `docs/veste-c/DENSITA.md`: la veste di oggi, le regole che non cambiano e il carattere Inter;
  - i dati finti in `src/dati/prova/semi/` (`immobili.ts`, `incarichi.ts`, `contatti.ts`, `appuntamenti.ts`, `movimenti.ts`…), per usare **gli stessi dati d'esempio** del programma (indirizzi, zone, prezzi, iniziali).
- **Proposta precedente** sulle schermate, da cui prendere l'idea della pagina e dei bottoni per cambiare veste: `docs/proposte/2026-12-14-gestionale-schermate/` (`kit.css`, `kit.js`, `s/01-oggi.js`, `s/05-immobili.js`).
- **Le voci del menu del programma:**
  - Oggi, Agenda, Pratiche, Persone, Immobili e incarichi, Ore e soldi, Zone e mercato, Report;
  - in basso Impostazioni, Aiuto, Esci, e il cerchio con le iniziali di chi è entrato.
- **La pagina verrà pubblicata** come pagina web su claude.ai. Regole:
  - può caricare solo i caratteri di Google Fonts (`fonts.googleapis.com`) e niente altro da fuori: niente immagini remote, solo SVG scritto nella pagina;
  - deve avere `<title>` e, subito dopo, `<meta name="claude:search" content="…">` con due o quattro frasi semplici su cosa è la pagina;
  - deve leggersi bene anche quando chi la guarda mette `data-theme="dark"` sull'elemento radice: la pagina della proposta (testi intorno alle schermate) può avere un fondo scuro in quel caso, ma le schermate restano nel loro tema chiaro.

## Comportamento richiesto

1. **Le tre varianti.** Stessa struttura, cambiano i colori:
   - **D1 «Come l'esempio»:**
     - fondo grigio neutro (circa `#ECECEA`), riquadri bianchi;
     - nero (`#141414`) per la voce attiva, il bottone principale e il bottone della ricerca;
     - evidenza verde scuro (circa `#2F5D46`) per la barra del grafico e i bollini «in crescita».
   - **D2 «Con i colori dello studio»:**
     - stessa base, ma il nero diventa blu notte dello studio `#0F1E38`;
     - evidenza mattone `#B8432F` (barra del grafico a righe oblique, voce importante);
     - bollini di stato con i colori fissi del programma (mattone = da fare o in ritardo, giallo = attenzione, verde = a posto, blu = informazione, grigio = chiuso).
   - **D3 «Caldo»:**
     - fondo grigio caldo (circa `#ECE8E1`), riquadri bianco latte;
     - scuro caffè (circa `#231F1C`) per voce attiva e bottone;
     - evidenza cotto (circa `#C2603F` o simile);
     - i cieli dei disegni nei toni caldi (alba).

   Ogni variante deve passare il **contrasto AA**: 4,5:1 per i testi, anche le scritte grigie piccole; 3:1 per le icone e i bordi dei campi. Misuralo e scrivi i valori più bassi nel `LEGGIMI.md`.
2. **Schermata «Oggi»** (il cruscotto), sul computer (riquadro largo 1440):
   - **In alto:** «Buongiorno, Martina» (nome finto, preso dai dati d'esempio se c'è; sennò un nome generico), con sotto la riga «Ecco cosa c'è oggi in studio e in agenzia»; a destra ricerca a pillola «Cerca pratiche, persone, immobili…» con il bottone tondo scuro, e i due bottoni tondi (messaggi, avvisi con numero).
   - **Riga di quattro numeri:** immobili in carico, pratiche aperte, incarichi in scadenza nei prossimi 30 giorni, da riscuotere (€). Ognuno con:
     - icona in un cerchio tenue;
     - bottone «…» con `aria-label`;
     - numero grande;
     - bollino della variazione;
     - riga «il mese scorso …».

     Numeri di esempio, coerenti con i dati finti dove possibile.
   - **Sotto, a sinistra:** «Incassi» con un grafico a barre per mese (6 mesi), barre grigie e il mese corrente evidenziato con le righe oblique e un fumetto con la cifra; a destra un menu «Ultimi 6 mesi».
   - **A destra:** «Pratiche per tipo» con una ciambella a quattro colori tenui (per esempio sanatorie, successioni, catasto, progetti), il totale in mezzo e la legenda.
   - **Ancora sotto, due riquadri:**
     - «Agenda di oggi»: 3–4 righe con ora, tipo di impegno con il suo colore e luogo;
     - «Da fare»: 3–4 righe con scadenza.

   Al **passaggio del mouse** sulla barra di lato compare il nome della voce (fumetto) e le barre del grafico mostrano la loro cifra.
3. **Schermata «Immobili e incarichi»**, sul computer (1440):
   - **In alto:** titolo «Immobili» e sotto «23 immobili in carico in questo momento» (il numero vero dei dati finti, se diverso); ricerca e bottoni tondi come sopra.
   - **Riquadro dei filtri:**
     - schede a pillola: Tutti, In vendita, In affitto, Preferiti, Venduti;
     - campo «Indirizzo, zona o codice» con la lente;
     - bottone scuro a pillola «+ Nuovo immobile»;
     - sotto, menu Tipo (Ogni tipo), Zona (Tutte le zone), Ordina (Più recenti);
     - a destra «N immobili · prezzo medio € …» (calcolato sui dati mostrati).
   - **Griglia di cartellini**, 5 per riga a 1440, almeno 10. Ogni cartellino:
     - disegno SVG semplice fatto da te: casale toscano, villetta, palazzina, rustico, appartamento in condominio, capannone, terreno con ulivi; tetti a falde e coppi, colori tenui, cielo pastello, uno o due alberi;
     - etichetta «In vendita» o «In affitto» e stella (bottone con `aria-label`, si accende al clic);
     - prezzo (vendita «€ 248.000»; affitto «€ 750/mese»);
     - indirizzo, zona · tipo;
     - camere, bagni, m² con le icone;
     - cerchio con le iniziali di chi lo segue (niente foto di persone).
   - Le **schede a pillola filtrano davvero** i cartellini e aggiornano il conteggio.
4. **Il telefono** (riquadro 390×844), per tutte e due le schermate:
   - la barra di lato diventa una pillola bianca in basso con le icone, la voce attiva nel cerchio scuro;
   - in alto titolo e un bottone tondo per la ricerca;
   - numeri in due colonne, grafico e ciambella uno sotto l'altro;
   - cartellini su una colonna;
   - schede a pillola che scorrono di lato **dentro** il loro riquadro;
   - bottoni e righe da toccare di almeno 44 px.
5. **La pagina della proposta:**
   - **In alto:**
     - titolo breve («Il gestionale, più moderno: tre prove»);
     - una riga su cosa si sta guardando;
     - i bottoni D1 / D2 / D3 (`aria-pressed`) e Oggi / Immobili;
     - la variante scelta si ricorda nell'indirizzo con `#d1`, `#d2`, `#d3` (solo hash semplici, niente `#/…` o query).
   - **Sotto:** la schermata del computer (riquadro largo 1440, rimpicciolito per stare nella finestra senza scorrimento di lato della pagina: per esempio con `transform: scale` calcolato sulla larghezza disponibile) e accanto (o sotto, sul telefono) quella del telefono.
   - Sotto ogni variante, in tre righe:
     - l'idea;
     - perché funziona per uno studio di geometri e un'agenzia;
     - il contro.
   - Una riga piccola: «Dati di esempio, non sono clienti veri».
   - Testi in italiano semplice, si dà del «tu», niente parole vietate (casa dei sogni, passione, dedizione, a 360 gradi, leader, garantito, eccellenza, soluzioni, senza pensieri, team di professionisti, chiavi in mano). Non si nomina mai l'intelligenza artificiale né come è fatta la pagina, nemmeno nei commenti.
   - Non nominare il programma o il sito da cui vengono le schermate d'esempio.
6. **Carattere:** Inter (400, 500, 600, 700) da Google Fonts, per tutto. Cifre a larghezza fissa (`font-variant-numeric: tabular-nums`) nei numeri.
7. **Accessibilità** anche se è una prova:
   - bottoni veri (`<button>`), `aria-label` sui bottoni con sola icona;
   - SVG decorativi con `aria-hidden="true"`, grafici con `role="img"` e `aria-label` che dice i valori;
   - fuoco visibile.

## Criteri di accettazione

- [ ] La pagina si apre da `file://` senza errori JS a 1440×900 e a 390×844, in tutte e tre le varianti e su tutte e due le schermate.
- [ ] Nessuno scorrimento di lato della pagina a 390 e a 1440 (`document.documentElement.scrollWidth <= innerWidth`).
- [ ] Nel riquadro del telefono, bottoni e righe da toccare di almeno 44 px.
- [ ] Le schede a pillola filtrano: con «In affitto» si vedono solo i cartellini in affitto e il conteggio cambia.
- [ ] `#d2` all'apertura mostra la variante D2.
- [ ] Contrasto AA misurato su testi, testi grigi piccoli ed etichette, in ogni variante (script con le formule WCAG sui colori usati). Valori nel `LEGGIMI.md`.
- [ ] Con `data-theme="dark"` sulla radice la pagina resta leggibile.
- [ ] Nessuna immagine remota, nessuna libreria: unica richiesta esterna i caratteri di Google.
- [ ] Schermate in `/tmp/claude-0/s/743579053723/scratchpad/w004/`, con `deviceScaleFactor: 2`:
  - `d1-oggi-1440.png`, `d1-immobili-1440.png`, `d2-oggi-1440.png`, `d2-immobili-1440.png`, `d3-oggi-1440.png`, `d3-immobili-1440.png`;
  - `d1-oggi-390.png` e `d1-immobili-390.png`;
  - in più una schermata della sola schermata del computer a grandezza vera (1440 di larghezza), per D1 Oggi e D1 Immobili: `vero-d1-oggi.png`, `vero-d1-immobili.png`.

  Guardale prima di finire e correggi quello che esce dai riquadri o si sovrappone.

## Test richiesti

Script Playwright (Node, `require('playwright')`) in `/tmp/claude-0/s/743579053723/scratchpad/w004/`, con i controlli qui sopra.

Nel riepilogo metti l'esito di ogni controllo, i valori di contrasto più bassi per variante e i percorsi completi delle schermate.

## Fuori perimetro

- Non toccare il gestionale vero né le altre proposte.
- Niente git.
- Niente foto, niente persone disegnate.
- Non copiare disegni, icone o testi delle schermate d'esempio: disegni e icone sono fatti da zero (icone a tratto, 24×24, tratto 1,75).
