# Il gestionale nella veste D2 (colori dello studio)

Riferimento per rifare il programma nella veste scelta dal cliente il 15 dicembre 2026. Dati di esempio.

## Cosa c'è

- `index.html`: la pagina. In alto i bottoni Oggi / Immobili; sotto la schermata da computer (riquadro 1440 px, rimpicciolito con `transform: scale` calcolato sulla larghezza della finestra) e quella da telefono (390 × 844); poi le regole della veste (colori, bollini, angoli e ombre, testo, barra di lato, bottoni e campi, cartellini e grafici). Con `data-theme="dark"` sulla radice cambia solo la pagina intorno: le schermate restano chiare.
- `stile.css`: stili della pagina e delle schermate. I colori e le ombre della veste stanno nelle variabili all'inizio del blocco `.app`.
- `pagina.js`: disegna le due schermate (computer e telefono), i disegni SVG dei cartellini, il grafico, la ciambella; le schede a pillola, i menu e la ricerca filtrano davvero i cartellini; la stella si accende al clic. Nessuna libreria. Unica richiesta esterna: il carattere Inter da Google Fonts.
- Dati: gli stessi del programma di prova (10 immobili in carico, indirizzi «di esempio», 650 €/mese a Larciano, 185.000 € a Vinci, agenda e scadenze delle prove); in più due venduti e qualche prezzo inventato. Il nome «Martina» è finto.

## Controlli fatti (Playwright, file://, 1440×900 e 390×844, schermate Oggi e Immobili)

- Nessun errore JS; nessuno scorrimento di lato della pagina (`scrollWidth <= innerWidth`).
- Nel riquadro del telefono: ogni bottone, menu, campo e riga da toccare è alto e largo almeno 44 px.
- Niente esce dai riquadri.
- «In affitto»: da 10 a 3 cartellini, tutti «In affitto», il conteggio passa a «3 immobili · affitto medio € 660/mese». «Venduti»: 2.
- Fumetto della barra di lato e cifra sulle barre al passaggio del mouse: funzionano.
- Pagina con `data-theme="dark"`: testi della pagina almeno 8,2:1.
- Unica richiesta esterna: fonts.googleapis.com / fonts.gstatic.com.

## Contrasto (formule WCAG, calcolate sui colori veri in pagina)

| Cosa | Valore più basso | Soglia |
|---|---|---|
| Testi (anche grigi piccoli, bollini, etichette) | 5,05:1 (iniziali «AE» bianche su verde `#2E7D4F`) | 4,5 |
| Testo grigio `#566070` | 6,36:1 su bianco (segnaposto) | 4,5 |
| Icone | 6,25:1 | 3 |
| Bordo dei campi `#7F8794` su bianco | 3,62:1 | 3 |
| Barra evidenziata mattone su bianco | 5,41:1 | 3 |
| Ciambella: pezzi `#C4705E` / `#5F88BD` / `#AC8820` / `#5A9E78` su bianco | 3,60 / 3,66 / 3,34 / 3,18 | 3 |

Eccezione dichiarata: le barre grigie `#D5D8DE` del grafico sono 1,43:1 su bianco. Non portano il significato da sole: la cifra è nel fumetto, nell'`aria-label` del grafico e nell'asse.

## Schermate di controllo

Cartella di lavoro dei controlli (fuori dal repo): `d2-oggi-1440.png`, `d2-immobili-1440.png`, `d2-oggi-390.png`, `d2-immobili-390.png`, `vero-d2-oggi.png`, `vero-d2-immobili.png` (scala 2). Lo script è `prova.js`.
