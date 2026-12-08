# Proposte

Ogni proposta mostrata, con data, motivo, link e scelta fatta.

| Data | Proposta | Perché | Dove | Scelta |
|---|---|---|---|---|
| 8 dicembre 2026 | Tre direzioni creative (A · L'Archivio, B · Stato di fatto, C · Foglio 1), con nome, tre marchi, studio grafico e idee 3D | Fase 3: scegliere la direzione prima di costruire il sito | Cartella [2026-12-08-direzioni/](2026-12-08-direzioni/) · pagina pubblicata: https://claude.ai/artifact/HGgECVvstgbiyuWS1zaRyp | **Scelta l'8 dicembre 2026: B · Stato di fatto**, con l'archivio per decenni della A e le quattro situazioni della C. Nome confermato: «Studio Desideri · Geometri & Immobiliare · dal 1985» |
| 8 dicembre 2026 | Apertura con il film che scorre: a tutto schermo, dal progetto su carta alla casa finita, in versione computer e telefono | Dare al sito un tocco più «da vivere», senza togliere spazio a servizi e case in vendita | Cartella [2026-12-08-esperienza/](2026-12-08-esperienza/) · pagina pubblicata: https://claude.ai/artifact/AXQyuACD6YU7RvRM96tGfW | **In attesa.** I testi sopra il film sono provvisori |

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

## Anteprima su Vercel

- Indirizzo: https://studiodesideri.vercel.app (progetto Vercel `studiodesideri`, collegato a questo repository l'8 dicembre 2026).
- Cosa mostra, per ora: l'apertura con il film (cartella `2026-12-08-esperienza`). Lo decide il file `vercel.json` nella cartella principale. Quando ci sarà il sito vero, si cambia lì.
- È nascosta ai motori di ricerca: ogni pagina esce con l'indicazione `noindex`, sia nel file `vercel.json` sia dentro la pagina.
- Si aggiorna da sola a ogni modifica unita al ramo `main`.
- Il dominio vero dello studio non è collegato.

## Documenti non ancora scritti

- `AUDIT-SITO-ATTUALE.md` e `REDIRECT-301.md`: non servono, non esiste un sito precedente.
- `STRUTTURA.md`, `IMMAGINI.md`, `LISTA-FOTO-VIDEO.md`: arrivano con la Fase 4, dopo la scelta della direzione.
