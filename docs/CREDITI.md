# Crediti

Tutto quello che viene da fuori, con licenza e dove è usato. Data: 8 dicembre 2026.

## Caratteri

Tutti con licenza SIL Open Font License 1.1 (uso libero, anche commerciale). File presi dai pacchetti Fontsource e salvati in `proposte/2026-12-08-direzioni/fonts/`.

| Carattere | Dove | Pacchetto |
|---|---|---|
| Besley | Direzione A, titoli | `@fontsource-variable/besley` |
| Libre Franklin | Direzione A, testi | `@fontsource/libre-franklin` |
| Barlow | Direzione B, titoli e testi; pagina delle proposte | `@fontsource/barlow` |
| IBM Plex Mono | Direzione B, quote ed etichette | `@fontsource/ibm-plex-mono` |
| Newsreader | Direzione C, titoli | `@fontsource-variable/newsreader` |
| DM Mono | Direzione C, etichette | `@fontsource/dm-mono` |

Nel sito definitivo restano solo i caratteri della direzione scelta.

Per le dieci soluzioni della schermata di scelta (`proposte/2026-12-08-dieci-soluzioni/fonts/`), stessa licenza SIL Open Font License 1.1 e stessi pacchetti Fontsource, versione 5.3.1:

| Carattere | Dove | Pacchetto |
|---|---|---|
| Fraunces | Soluzioni 01 e 08, titoli e frasi | `@fontsource-variable/fraunces` |
| Instrument Serif | Soluzione 02, titoli | `@fontsource/instrument-serif` |
| Instrument Sans | Soluzioni 01, 02, 04, 06 e 08, testi | `@fontsource-variable/instrument-sans` |
| Cormorant Garamond | Soluzione 04, titoli | `@fontsource/cormorant-garamond` |
| Archivo | Soluzioni 05 e 10, titoli e testi | `@fontsource-variable/archivo` |
| Newsreader | Soluzione 06, titoli | `@fontsource-variable/newsreader` |
| Barlow Condensed | Soluzione 07, titoli; dall'8 dicembre 2026 anche nella pagina principale (`proposte/2026-12-08-presentazione/fonts/`, pesi 600 e 700) | `@fontsource/barlow-condensed` |
| Barlow e IBM Plex Mono | Soluzioni 03, 07 e 09; pagina delle proposte | già in elenco sopra |
| Playfair Display (peso 500) e Raleway (pesi 400 e 600) | Proposta della pagina iniziale del 9 dicembre 2026 (`proposte/2026-12-09-home/fonts/`), gli stessi caratteri del logo scelto | `@fontsource/playfair-display` e `@fontsource/raleway`, versione 5.3.1, licenza SIL OFL 1.1 |

Quando viene scelta una soluzione, gli altri caratteri si tolgono.

## Riferimenti grafici

Schermate piccole usate solo nella pagina delle proposte, per mostrare da dove vengono le idee. Non entrano nel sito. Nessun codice, testo o immagine è stato copiato da questi siti.

| Sito | Indirizzo |
|---|---|
| Aerie Architecture (sito dimostrativo) | https://aerie.baroc.dev |
| Heron AI | https://heronaiapp.com |
| Bélanger Salach, 60 anni | https://60.belangersalach.ca/ |
| Interlocks Surveys | https://interlocksurveys.co.uk/ |
| BC Land Surveying | https://www.bclandsurveying.com/ |
| BLEW | https://blew.com/ |

## Grafiche e modelli

| Cosa | Come è fatto | Licenza |
|---|---|---|
| Marchi, piante, timbro, mappa delle particelle | Disegnati nel codice (SVG) per questo progetto | Nostri |
| Modello «dalla pianta alla casa» | Codice scritto per questo progetto, nessuna libreria | Nostro |
| Disegno della casa con il tetto sollevato (`tre-d/spaccato.jpg`) | Fatto con Blender dallo script `tre-d/spaccato.py` e dalla pianta `tre-d/pianta.svg`. Casa di esempio, non reale | Blender è software libero (GPL); il disegno prodotto è nostro |

## Filmato di apertura

Usato in `proposte/2026-12-08-esperienza/film/` (fotogrammi), in `proposte/2026-12-08-presentazione/film/` (gli stessi spezzoni uniti in un filmato di 7 secondi senza audio, orizzontale e verticale, salvato in due formati, AV1 e H.264, in tre livelli di qualità (alta, media e leggera a 720p); preparati con ffmpeg) e in `proposte/2026-12-08-dieci-soluzioni/img/` (sei immagini ferme prese da quei filmati).
Dal 9 dicembre 2026 in `proposte/2026-12-09-home/film/` c'era il filmato v5: lo stesso filmato, con i primi 0,9 secondi sostituiti da uno spezzone nuovo (il disegno si accende, la casa si alza dal foglio fatta di linee di luce e si posa sul terreno). Lo spezzone è stato creato il 9 dicembre 2026 con Higgsfield (modello MAGI-2 di Sand AI, 4 secondi, 1080p, senza audio), dall'account dello studio, su nostra descrizione e partendo da due immagini del nostro filmato (stima 20 crediti per orizzontale e verticale; il saldo letto dopo è rimasto 152). Poi è stato velocizzato e unito al resto con ffmpeg; lo scarto di inquadratura è stato misurato con OpenCV (licenza Apache 2.0, usato solo sul computer di lavoro). L'idea viene da un video di un altro sito che il cliente ha mostrato come esempio: di quel video non è stato preso niente, né immagini né codice.

Sempre dal 9 dicembre 2026 il filmato v5 è stato sostituito dal v6 (5,9 secondi): dello spezzone Higgsfield restano solo i primi 16 fotogrammi (le linee del disegno che si accendono sul foglio), poi si passa al cantiere e la costruzione va a 1,2 volte la velocità. È un nuovo montaggio con ffmpeg degli stessi spezzoni: non è stato generato niente di nuovo e non sono stati spesi altri crediti. L'animazione del logo disegnato a penna nella stessa pagina è scritta a mano per questo progetto, senza librerie.

Sempre dal 9 dicembre 2026 il v6 è stato sostituito dal v7 (6,0 secondi): torna il passaggio dal foglio al terreno. Dello spezzone Higgsfield si usano tutti i 106 fotogrammi, velocizzati (i primi 12 a 1,25 volte, il resto a 2,2 volte); la costruzione va a 1,8 volte la velocità. Anche questo è un nuovo montaggio con ffmpeg degli stessi spezzoni: niente di nuovo generato, nessun credito speso. I file sono salvati con ffmpeg (codificatori SVT-AV1 e x264, usati solo sul computer di lavoro).

| Cosa | Come è fatto | Licenza |
|---|---|---|
| Filmato «dal progetto alla casa» (10 immagini chiave e 8 spezzoni da 5 secondi, orizzontali e verticali) | Creato l'8 dicembre 2026 con Higgsfield, dall'account dello studio, su nostra descrizione. Poi tagliato in fotogrammi con ffmpeg | I termini d'uso di Higgsfield, punto 4.4, dicono che Higgsfield non rivendica la proprietà di ciò che si crea e non ne limita l'uso commerciale. Letti l'8 dicembre 2026: https://higgsfield.ai/terms-of-use-agreement |

Da sapere:

- La villa, il terreno e le mani **non sono reali**. È un filmato illustrativo e sulla pagina c'è scritto. Non va mai usato per un immobile in vendita: lì servono solo foto vere.
- Lo stesso punto 4.4 dice che Higgsfield può usare ciò che si crea per migliorare i propri sistemi.
- Gli originali ad alta qualità non sono in questa cartella (pesano troppo): restano nella libreria Higgsfield dell'account. Conviene scaricarne una copia. Spezzoni usati, in ordine: orizzontali `12bb5114`, `6d8586ec`, `d812b3f4`, `2c21f32a`; verticali `fb0b65d0`, `6cfcef56`, `ba3b8276`, `a5a082d1` (inizio del codice di ogni lavoro).
- ffmpeg è software libero (LGPL/GPL), e così i codificatori usati dentro ffmpeg: SVT-AV1 per i file AV1 (licenza BSD) e x264 per i file H.264 (licenza GPL). Servono solo a preparare i file, non entrano nel sito.
- Formati scelti: AV1 è senza diritti da pagare (licenza brevetti gratuita di Alliance for Open Media); H.264 è il formato che leggono tutti. HEVC (H.265) è stato provato e scartato: avrebbe fatto risparmiare circa il 20% sugli iPhone più vecchi, ma le sue licenze sono poco chiare e la regola è non usare materiale con licenza poco chiara.

## Codice di terzi

Nessuno, per ora. Le proposte sono HTML, CSS e poco JavaScript scritti a mano, compresi il film che avanza con lo scorrimento, la presentazione che parte da sola, le dieci schermate di scelta e l'apertura con il logo che si disegna (proposta del 9 dicembre 2026).
Se nel sito definitivo servirà una libreria, entra qui prima di essere usata. GSAP si usa solo dopo il tuo sì.

## Fonti della ricerca

Ogni numero e ogni citazione ha il suo link nei file in [ricerca/](ricerca/) e nel [dossier](DOSSIER.md).

## Bozze del logo (8 dicembre 2026)

- `proposte/2026-12-08-logo/img/`: un foglio con dieci bozze di logo, generato con Higgsfield (modello GPT Image 2.6) dal prompt scritto per questo progetto. Account Higgsfield del progetto: 4 crediti nel primo giro, 4 nel secondo (stile «Pietra, mattone e misura»). Sono bozze: il logo scelto va ridisegnato a mano in vettoriale. Sui diritti di un'immagine generata così va sentito un consulente in marchi prima di registrarlo.
- `proposte/2026-12-08-logo/img/riferimento-dieci-tuoi.png`: foglio di dieci loghi fatto e mandato dal cliente, tenuto solo come riferimento.
- Caratteri delle bozze vettoriali del logo (dal terzo giro in poi, `docs/proposte/2026-12-08-logo/img/g3/`, `img/g4/`, `img/g5/` e `img/g6/`): Cormorant Garamond 600 e Montserrat 500, tutti e due con licenza SIL OFL 1.1, presi da npm (`@fontsource/cormorant-garamond` e `@fontsource/montserrat`, versione 5.3.1). Le lettere sono trasformate in tracciati: i file dei caratteri non sono nel repository.
- `proposte/2026-12-08-logo/img/riferimento-tetto-tuo.jpg`: logo fatto e mandato dal cliente, tenuto solo come riferimento per le varianti 41–50.
- Caratteri delle varianti 41–50 (`docs/proposte/2026-12-08-logo/img/g7/`): Cinzel, Jost, Bodoni Moda, Marcellus, Montserrat, Playfair Display, Raleway, Josefin Sans e Cormorant Garamond, tutti con licenza SIL OFL 1.1, presi da npm (`@fontsource/*`, versione 5.3.1). Le lettere sono trasformate in tracciati: i file dei caratteri non sono nel repository.
- Caratteri delle varianti 51–60 (`docs/proposte/2026-12-08-logo/img/g8/`): Playfair Display (dritto e corsivo, peso 500) e Raleway 500, licenza SIL OFL 1.1, da npm (`@fontsource/playfair-display` e `@fontsource/raleway`, versione 5.3.1). Lettere trasformate in tracciati.
- Varianti 61–67 (`docs/proposte/2026-12-08-logo/img/g9/`): stessi caratteri (Playfair Display dritto e corsivo, Raleway). Fonti della ricerca sui colori elencate in `docs/proposte/2026-12-08-logo/README.md` (sezione del 9 dicembre) e nella pagina `giro-9.html`: Elliot 2015, Jonauskaite e altri 2020, Labrecque e Milne 2012, «The Personality of Visual Elements» 2024, Bottomley e Doyle 2006, WCAG 2.1.
- Varianti 68–77 (`docs/proposte/2026-12-08-logo/img/g10/`): stessi caratteri (Playfair Display, Raleway). Soglia di contrasto 3 : 1 per gli elementi grafici dalla WCAG 2.1, criterio 1.4.11.
- Varianti 78–95 (`docs/proposte/2026-12-08-logo/img/g11/`): stessi caratteri (Playfair Display, Raleway). Differenza tra colori con la formula CIEDE2000 (Sharma, Wu e Dalal, 2005, Color Research & Application 30(1):21–30), scritta da zero in `strumenti/colori.py`.
- Logo scelto (`docs/proposte/2026-12-08-logo/finale/`): stessi caratteri (Playfair Display, Raleway), lettere trasformate in tracciati.
- Strumenti per disegnarle (licenza MIT o simile, usati solo sul computer di lavoro, non nel sito): fontTools (MIT) e uharfbuzz (Apache 2.0).

## Proposte di struttura (9 dicembre 2026)

- `proposte/2026-12-09-struttura/`: nessun codice e nessuna grafica presi da fuori. Caratteri Playfair Display e Raleway (SIL OFL 1.1), gli stessi della pagina iniziale. L'immagine di apertura è l'ultimo fotogramma del filmato v7 del progetto.
- Le idee prese dal mestiere (cartiglio, tre stati dei disegni, giallo e rosso, linee di quota) non vengono da altri siti. La convenzione dei tre stati e dei colori è nella scheda SUE R03 del Comune di Firenze: https://ediliziaurbanistica.comune.fi.it/export/sites/ediliziaurbanistica/materiali/SUE/scheda_SUEr03_elaborati_digitali.pdf
- I siti guardati come riferimento sono elencati in `ricerca/06-struttura/disposizioni.md`: usati solo per l'idea, mai per grafica, testi o codice.
- Studi e leggi citati nella guida e nelle note: link in `ricerca/06-struttura/`.

## Due strade, Immobiliare e Progettazione (9 dicembre 2026)

- `proposte/2026-12-09-due-strade/`: nessun codice e nessuna grafica presi da fuori. Stessi caratteri (SIL OFL 1.1), logo e immagine di apertura del progetto. Le idee (riga del logo, foglio piegato, livella a bolla) vengono dal mestiere, non da altri siti.
- Fonti citate nella guida: Nielsen Norman Group, «Toggle-Switch Guidelines» (2018), https://www.nngroup.com/articles/toggle-switch-guidelines/ ; Steven Hoober, «How Do Users Really Hold Mobile Devices?», UXmatters (2013), https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php

## La home con le due porte (10 dicembre 2026)

- `proposte/2026-12-10-scelta/`: nessun codice e nessuna grafica presi da fuori. Stessi caratteri (SIL OFL 1.1), logo e immagine di apertura del progetto. Le icone (casa, squadra, telefono, fumetto, filtri) sono disegnate da zero in SVG.
- Le foto per i riquadri e le testate le genera il cliente con Adobe Firefly dai prompt in `PROMPT.md`; quando arrivano, vanno segnate qui con il modello usato.
- Fonti citate nella guida: Jakob Nielsen e Angie Li, «Mega Menus Work Well for Site Navigation», Nielsen Norman Group (2017), https://www.nngroup.com/articles/mega-menus-work-well/ ; Kara Pernice e Raluca Budiu, «Beyond the Hamburger: What Makes Navigation Discoverable on Mobile», Nielsen Norman Group (2016), https://www.nngroup.com/articles/find-navigation-mobile-even-hamburger/ ; Aurora Harley, «Icon Usability», Nielsen Norman Group (2014), https://www.nngroup.com/articles/icon-usability/ ; Raluca Budiu, «Fitts's Law and Its Applications in UX», Nielsen Norman Group (2022), https://www.nngroup.com/articles/fitts-law/ ; Kate Moran, «The Aesthetic-Usability Effect», Nielsen Norman Group (2024), https://www.nngroup.com/articles/aesthetic-usability-effect/ ; W3C, WCAG 2.1, criterio 2.3.3, https://www.w3.org/WAI/WCAG21/Understanding/animation-from-interactions.html ; Steven Hoober, UXmatters (2013), già citato sopra.
- Foto C (il tavolo con la pianta, `img/c-tavolo-*`) e D3 (la finestra sulla campagna, `img/d3-finestra-*`), più D1 (la porta ad arco) e D2 (la chiave) usate solo come primo fotogramma del video: generate dal cliente con Adobe Firefly il 10 dicembre 2026 dai prompt di `PROMPT.md`. Sono immagini d'atmosfera: non sono case dello studio. La vecchia foto D delle chiavi a terra è stata tolta.
- Video in alto di Immobiliare e Progettazione (`video/`): scene generate con Higgsfield il 10 dicembre 2026. Foto di partenza fatte con Nano Banana Pro (per visita, carte, disegno, sopralluogo, rilievo, casa finita) o con le foto del cliente (vista, porta, chiave, tavolo); movimento con Minimax Hailuo 2.3 (6 s, 768). Montaggio con ffmpeg (LGPL/GPL, usato solo sul computer di lavoro) da `strumenti/montaggio.py`, scritto da zero. Codifica AV1 con SVT-AV1 (licenza BSD) e H.264 con x264 (GPL), solo per creare i file. Dettagli e numeri dei lavori in `VIDEO.md`.
- Fonti nuove della guida: Rachel Kaplan, «The Nature of the View from Home: Psychological Benefits», Environment and Behavior 33(4), 2001, https://journals.sagepub.com/doi/10.1177/00139160121973115 ; Masashi Soga e Kevin J. Gaston, «Health benefits of viewing nature through windows: a meta-analysis», BioScience, 2025, https://pmc.ncbi.nlm.nih.gov/articles/PMC12352305/ ; studio HomeJab e Restb.ai sull'ordine delle foto negli annunci, raccontato da Apartment Therapy (2022), https://www.apartmenttherapy.com/order-real-estate-listing-photos-37113652 ; caniuse.com, «AV1 video format» (letta il 10 dicembre 2026), https://caniuse.com/av1 ; W3C, WCAG 2.2, criterio 2.2.2, https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html ; regolamento europeo sull'IA, articolo 50, https://artificialintelligenceact.eu/article/50/
- Strumenti di misura (`strumenti/contrasto/`, scritti da zero): Playwright (Apache 2.0) e Pillow (licenza HPND, simile a MIT), solo sul computer di lavoro. Formula del contrasto dalla WCAG 2.1.
- Filtri della pagina «Immobili» presi come modello (solo l'idea, niente codice né grafica): scheda dell'app Immobiliare.it sull'App Store, https://apps.apple.com/it/app/immobiliare-it-annunci-case/id335948517 ; Immobiliare.it, assistenza, «Alert email», https://help-crm.immobiliare.it/it_IT/gestione-degli-annunci/alert-email ; idealista.it, case in vendita a Lamporecchio (letta il 10 dicembre 2026), https://www.idealista.it/vendita-case/lamporecchio-pistoia/ ; David Rossi, «Idealista: cos'è, come funziona e come usarlo», Soluzionecomputer.it (luglio 2026), https://www.soluzionecomputer.it/idealista-cose-e-come-funziona/

## La barra in basso con il tondo (10 dicembre 2026)

- `proposte/2026-12-10-barra-tonda/`: nessun codice e nessuna grafica presi da fuori. Stessi caratteri (Playfair Display e Raleway, SIL OFL 1.1). Le icone (casa, squadra, cornetta, fumetto, busta, freccia, chiudi) sono disegnate da zero in SVG. Le immagini sotto la barra sono fotografie delle pagine della prova `2026-12-10-scelta`.
- `proposte/2026-12-10-orologio/` e la barra C della prova `2026-12-10-scelta/`: forma disegnata dal cliente (10 dicembre 2026). Nessun codice e nessuna grafica presi da fuori; stessi caratteri e stesse icone fatte a mano della proposta della barra con il tondo.
- `proposte/2026-12-10-barra-scorre/` e il comportamento della barra C quando si scorre in `2026-12-10-scelta/sito.js`: codice scritto da zero. Regole seguite (solo lette, niente copiato): Material Design 3 «Toolbars», Behavior › Scrolling (m3.material.io/components/bottom-app-bar/guidelines); Laubheimer, «Sticky Headers: 5 Ways to Make Them Better», NN/g 2021 (www.nngroup.com/articles/sticky-headers/).
- `proposte/2026-12-10-scelta/film/` (dal 10 dicembre 2026): prima copia del filmato v7 di `proposte/2026-12-09-home/film/`; dal 15 dicembre 2026 il **filmato v8**: lo stesso montaggio v7, salvato di nuovo dal master con una nitidezza leggera (filtro `cas` di ffmpeg) e una compressione meno forte, AV1 (SVT-AV1) e H.264 (x264), orizzontale e verticale, con le sue immagini di inizio e fine (`strumenti/codifica8.sh`). Niente di nuovo generato, nessun servizio esterno, nessun credito speso; provenienza e licenze nella sezione «Filmato di apertura». I video piccoli nei riquadri della home sono i file di `proposte/2026-12-10-scelta/video/`, gli stessi delle pagine Immobiliare e Progettazione. Codice del filmato e dei video piccoli scritto da zero.
- `proposte/2026-12-10-film-riquadri/`: pagina scritta da zero. La registrazione dello schermo e le schermate sono prese dalla prova del sito con Chromium (Playwright, licenza Apache 2.0, usato solo per registrare, non entra nel sito) e convertite con ffmpeg. Caratteri Playfair Display e Raleway (SIL OFL 1.1).
- `proposte/2026-12-10-prima-schermata/`: pagine (`index.html`, `prova.html`, `proposta.css`, `prova.js`, `strumenti/genera.py`) scritte da zero, niente librerie. Testata, «Chi siamo», `base.css`, `strade.css`, `sito.css`, caratteri e logo sono copiati dalla prova `2026-12-10-scelta/`; il filmato v7 (H.264, media qualità), le sue immagini di inizio e fine, le foto C (tavolo) e D3 (finestra) e i video Immobiliare e Progettazione sono gli stessi della prova, già elencati sopra. Le schermate sono prese dalla prova con Chromium (Playwright, licenza Apache 2.0, usato solo per fotografare, non entra nel sito). Regole seguite, solo lette e niente copiato: sfumatura a più passaggi (Andreas Larsen, «Easing linear gradients», CSS-Tricks 2017, https://css-tricks.com/easing-linear-gradients/); protezione del testo (Material Design, «Imagery», https://material.io/archive/guidelines/style/imagery.html); campi del cartiglio (ISO 7200:2004, solo il riassunto, https://www.iso.org/standard/35446.html). Le idee e i testi sono stati giudicati da due revisori indipendenti; le loro correzioni sono applicate e scritte nella guida.
- `proposte/2026-12-10-cartiglio/` e la nuova prima schermata della prova `2026-12-10-scelta/` (tavola con cartiglio, 10 dicembre 2026 sera): codice scritto da zero, niente librerie. Stessi caratteri (Playfair Display e Raleway, SIL OFL 1.1), logo, foto e filmato della prova; l'icona di WhatsApp è disegnata a mano come le altre icone del sito. Regole delle tavole solo lette, niente copiato: margini, cornice, segni di centratura, zone e posto del cartiglio (isogram, «ISO 5457 A3 border size», https://isogram.design/guides/iso-5457-sheet-borders/); spessori e numero di zone per formato, dal testo della norma tramite IS 10711:2001 (MechPilot, Apache 2.0, https://mechpilot.agentflowbind.com/standards/iso-5457-sheet-sizes/); lettere senza I e O (Paul Munford, «Grid Reference Frame», 2010, https://cadsetterout.com/drawing-standards/grid-reference-frame/); cartiglio (isogram, https://isogram.design/guides/iso-7200-title-block/). Le schermate della pagina sono prese con Chromium (Playwright, licenza Apache 2.0, usato solo per fotografare, non entra nel sito).
- Ombra nera dietro il testo e titolo nuovo (10 dicembre 2026, più tardi): codice scritto da zero, niente librerie. Regole lette, niente copiato: W3C, WCAG 2.2, criterio 1.4.12 «Text Spacing», https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html ; criterio 2.4.7 «Focus Visible», https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html . I video per computer di Immobiliare e Progettazione sono rimontati con ffmpeg dagli stessi spezzoni, con le scene ribaltate a specchio dove il soggetto finiva sotto il testo (`strumenti/montaggio.py`): niente di nuovo generato, nessun credito speso. Le foto e il filmato sono gli stessi della prova. Le schermate e le misure del contrasto sono prese con Chromium (Playwright, licenza Apache 2.0) e Pillow (licenza HPND), usati solo sul computer di lavoro.
- `proposte/2026-12-10-titolo-pari/` (10 dicembre 2026, sera): pagina scritta da zero, niente librerie; stile, caratteri (SIL OFL 1.1) e foto copiati dalla pagina `2026-12-10-cartiglio/`. Schermate del sito di prova prese con Chromium (Playwright, licenza Apache 2.0, usato solo per fotografare).
- `proposte/2026-12-10-apertura-prove/` e le pagine `scelta/prova-1.html`, `prova-2.html`, `prova-3.html` (10 dicembre 2026, sera): codice scritto da zero, niente librerie; caratteri (SIL OFL 1.1) copiati dalla pagina `2026-12-10-titolo-pari/`. Schermate prese con Chromium (Playwright, licenza Apache 2.0, usato solo per fotografare) e ridotte con Pillow (licenza MIT-CMU).
- `proposte/2026-12-10-sezioni-home/` (10 dicembre 2026, notte): pagina scritta da zero, niente librerie; caratteri (SIL OFL 1.1) copiati da `2026-12-10-apertura-prove/`. Fonti lette e citate nella pagina: NN/g (Scrolling and Attention; Homepage Design: 5 Fundamental Principles; Trustworthiness in Web Design; Carousel Usability), BrightLocal Local Consumer Review Survey 2026, NAR 2025 Profile of Home Buyers and Sellers, Tecnoborsa indagine 2024, Fimaa-Nomisma 2019, Google «Tips to improve your local ranking». Solo citazioni brevi, niente testo copiato.
- Icona del sito (`proposte/2026-12-10-scelta/favicon.svg`, `favicon-32.png`, `favicon.ico`, `apple-touch-icon.png`): il tetto con il comignolo e la «D» di DESIDERI, presi dal logo dello studio (`proposte/2026-12-08-logo/finale/logo-per-fondi-chiari.svg`), niente da fuori.

- Fonti citate nella guida: Material Design, «App bars: bottom», https://m2.material.io/components/app-bars-bottom ; Material Design 3, «Floating action buttons», https://m3.material.io/components/floating-action-button/guidelines ; Page Laubheimer, «Bottom Sheets: Definition and UX Guidelines», Nielsen Norman Group (2023), https://www.nngroup.com/articles/bottom-sheet/ (tutte lette il 10 dicembre 2026). Usate solo per l'idea, niente codice né grafica.
- Home, sezioni del 10 dicembre notte e pagina `studio.html`: scritte da zero, niente codice di terzi. Ordine e scelte dalla proposta `proposte/2026-12-10-sezioni-home/` (fonti elencate sopra).
- `proposte/2026-12-12-completare-home/` (12 dicembre 2026): pagina scritta da zero, niente librerie; caratteri (SIL OFL 1.1) copiati da `2026-12-10-sezioni-home/`. Nessuna fonte esterna nuova: la richiesta dell'APE negli annunci viene da `ricerca/01-regole.md` (D.Lgs. 192/2005, art. 6, c. 8).
- `proposte/2026-12-12-home-che-convince/` (12 dicembre 2026): pagina scritta da zero, niente librerie; caratteri (SIL OFL 1.1) copiati da `2026-12-10-sezioni-home/`. Fonti lette elencate in fondo alla pagina e in `ricerca/07-persuasione-e-dati-italiani.md`.
- Home, le nove sezioni del 12 dicembre (`home.css`, `home.js`): scritte da zero, nessuna libreria, nessun codice copiato. Solo spunti visivi presi guardando: modelli Framer «Ashcroft» e «Lumera» (framer.com/marketplace), «Halde» (framplates.com/halde), l'articolo «Best 10 scroll animations in Framer» (framespark.io/blog/best-10-scroll-animations-in-framer) e le sezioni di «Plainware Motion Pro» (plainware-motion-pro.framer.website/sections). Tecniche standard descritte su MDN (developer.mozilla.org): scroll-snap, IntersectionObserver, stroke-dasharray con pathLength, `details name` per le domande, `interpolate-size`. Per lo schema «la classe si mette solo se il movimento è permesso, e si toglie dopo 3 secondi se lo script non parte» lo spunto è css.dev e sixtusagbo.dev (articoli sulle animazioni legate allo scorrimento con riserva).
- `proposte/2026-12-12-rete-carte-impegni/` (12 dicembre 2026): pagina e disegni (SVG a tratto) scritti da zero, niente librerie, nessuna fonte esterna nuova; caratteri (SIL OFL 1.1) copiati da `2026-12-12-home-che-convince/`.
- `docs/proposte/2026-12-12-progettazione/`: caratteri Playfair Display e Raleway (SIL OFL 1.1), copiati da `proposte/2026-12-12-home-che-convince/fonts`. Nessuna libreria. Le fonti di legge, dei dati e degli studi sono elencate in fondo alla pagina e in `docs/ricerca/08-progettazione-fonti.md`.
- Pagina Progettazione del 12 dicembre (sezioni in `strumenti/genera.py`, stile in `home.css`, strumenti in `home.js`): scritta da zero, nessuna libreria, nessun codice copiato. Regole e numeri dalle fonti in `docs/ricerca/08-progettazione-fonti.md`.
- `docs/proposte/2026-12-12-progettazione-varianti/` (12 dicembre 2026): pagina, strumenti da toccare e disegni (SVG a tratto) scritti da zero, niente librerie; caratteri (SIL OFL 1.1) copiati da `proposte/2026-12-12-progettazione/fonts`. Fonti elencate in fondo alla pagina.
- Tav. 04 della Progettazione (12 dicembre 2026, `strumenti/bonus.json`, `home.js`): scritta da zero, nessuna libreria. Dati dalle pagine ufficiali dell'Agenzia delle Entrate e della Camera dei deputati, elencate dentro `bonus.json`.
