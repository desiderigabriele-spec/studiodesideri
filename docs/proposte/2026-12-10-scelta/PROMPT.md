# Immagini da generare per la home con le due porte (10 dicembre 2026)

**Aggiornamento 10 dicembre 2026:** C e D sono fatte (C tavolo, D1 porta, D2 chiave, D3 finestra). Nel riquadro Immobiliare va la **D3**; D1 e D2 sono nel video in alto (vedi `VIDEO.md`). Mancano A, B, E.

Le fa il cliente con Adobe Firefly; io le metto nel sito. Questo elenco sostituisce quello di prima (A–L per le dieci varianti): servono solo queste.

**Regole**
- Sono immagini d'atmosfera, **non case vere dello studio**. Sul sito non si scrive mai «una nostra casa» accanto a queste immagini, e non si usano per gli annunci: per quelli servono foto vere.
- Niente persone, niente mani, niente scritte o loghi dentro l'immagine.
- Nei testi del sito non si dice come sono state fatte.

**Impostazioni uguali per tutte**
- Risoluzione: **2K**.
- Proporzioni: **16:9**, con il soggetto al centro. Sul telefono le ritaglio io quasi quadrate: se il soggetto è al centro, si vede tutto.
- Fanne 4 per prompt e scegli quella che ti piace di più. Scarica al massimo, in JPG o PNG.
- Nomi dei file: quelli scritti accanto a ogni immagine.

## Quelle che servono subito

### 1 · D · Porta Immobiliare: la prima foto (le chiavi a terra) non è piaciuta. Quattro strade nuove

**Regola di composizione, per tutte:** il soggetto sta nel **terzo di destra**; a sinistra spazio calmo e un po' scuro, perché lì va il testo. Sul telefono il riquadro è quasi quadrato e prende la parte destra; sul computer è largo e la foto si vede quasi tutta. Sopra ci va un velo blu, quindi servono forme chiare e una luce calda, non scura.
**Modello: Gemini 3 (Nano Banana Pro), 16:9, 2K, 4 varianti.** Nome: `D-immobiliare.jpg`.

#### D1 · La porta che si apre (consigliata)
```
A restored Tuscan front door seen from outside: a solid arched wooden door freshly painted deep navy blue, half open, on a clean grey pietra serena stone threshold. Through the opening, a warm bright interior with terracotta floor tiles, and at the far end a window with a glimpse of green Tuscan hills and cypresses. Warm late-afternoon sunlight, inviting and calm. The open door and the light are in the right third of the frame; the left two thirds are a smooth warm ochre plaster wall in soft shade, uncluttered. Well kept and clean: no peeling paint, no dirt, no moss. Palette of deep navy blue, brick red and warm cream. Editorial architecture photography, 35mm, eye level. No people, no text, no house numbers, no logos, no watermark.
```

#### D2 · La chiave nella serratura
```
Close-up of an elegant brass key inserted in the lock of a restored solid wooden front door freshly painted deep navy blue, with a small brick-red leather key tag hanging from the key. Soft warm late-afternoon sunlight grazing the door, shallow depth of field. The key and lock are in the right third of the frame; the left two thirds are the smooth painted door surface, calm and uncluttered. Clean, premium, well kept: no peeling paint, no scratches, no dirt. Palette of deep navy blue, brass, brick red and warm cream. Editorial still-life photography, 85mm. No people, no hands, no text, no logos, no watermark.
```

#### D3 · Le persiane aperte sulla campagna
```
View from inside a bright, empty, freshly restored Tuscan room: a tall window with its wooden shutters painted deep navy blue opened wide onto rolling green hills, cypresses and olive trees at golden hour. Warm cream lime-plastered walls, a terracotta windowsill. The window is in the right third of the frame; the left two thirds are a plain warm plaster wall in soft light, uncluttered. Airy, hopeful, calm. Palette of deep navy blue, brick red and warm cream. Editorial interior photography, 35mm. No people, no furniture, no text, no logos, no watermark.
```

#### D4 · Le chiavi sul tavolo, con la planimetria
Fa da ponte tra le due parti (la casa e le carte). **Se scegli questa, la C va cambiata**, se no ci sono due tavoli.
```
Still life on a warm oak table: a set of house keys on a brick-red leather key tag resting on the corner of a rolled-out cream paper floor plan of a house, a sprig of olive leaves beside it. Soft warm morning window light from the right. Keys and plan in the right third of the frame; the left two thirds are the calm plain wooden table surface, slightly out of focus. Clean, premium, inviting. Palette of warm oak, brick red, cream paper and deep navy shadows. Editorial still-life photography, 50mm. No people, no hands, no readable text, no logos, no watermark.
```

### 2 · C · Il tavolo da disegno → porta Progettazione (`C-tavolo.jpg`) · aggiornata: oggetti a destra, come la D
**Modello: Gemini 3 (Nano Banana Pro).** Se non ti convince: Flux 1.1 Ultra.
```
Top-down flat lay of a geometra's drafting table in a Tuscan studio: a large sheet of cream paper with a precise pencil floor plan of a house, a clear set square, a metal drawing compass, mechanical pencils, a triangular scale ruler, a rolled blueprint tied with string. Warm late-afternoon window light from the right, soft long shadows. Objects grouped in the right third of the frame; the left two thirds mostly plain cream paper, calm and uncluttered. Palette of warm cream paper, deep navy blue accents and brick red details. Editorial, premium, calm. No people, no hands, no readable text, no logos, no watermark.
```

### 3 · A · La casa vera → testata della pagina Immobiliare, e «prima» nel cursore delle carte (`A-casa.jpg`)
**Modello: Gemini 3 (Nano Banana Pro).** Se non ti convince: Flux 1.1 Ultra.
```
Photorealistic exterior of a restored two-storey Tuscan stone farmhouse on a gentle hill. Warm ochre plaster with exposed stone corners, low-pitched terracotta tile roof with one square chimney, symmetrical facade with three windows on each floor, open wooden shutters painted deep navy blue, arched wooden front door. Golden hour, soft warm light, windows glowing from inside. Two tall cypresses on the sides, olive trees, rolling hills fading into haze. Straight-on frontal view at eye level, house centered, empty sky above. Calm, elegant editorial architecture photography, 35mm. Palette of deep navy blue, brick red and warm cream. No people, no cars, no text, no logos, no watermark.
```

### 4 · B · La stessa casa come progetto → testata della pagina Progettazione, e «dopo» nel cursore delle carte (`B-progetto.jpg`)
**Si fa partendo dalla A.** Carica la A come immagine da modificare.
**Modello: Gemini 3 (Nano Banana Pro)**, perché arriva a 2K. In alternativa **Flux Kontext Max**, che tiene molto bene la composizione: usalo se con Gemini le linee non cadono sulla casa, anche se non ti dà il 2K.
```
Transform this image into an architectural technical drawing of the same farmhouse front elevation. Keep exactly the same framing, position, proportions and outline of the house, roof, chimney, windows and door, so the drawing lines sit precisely over the original photo. Fine white ink lines on deep navy blue blueprint paper with a faint square grid, precise dimension lines and measurement ticks in terracotta orange, a dashed center axis, a hatched ground line. Cypresses and hills as light outline sketches. Flat frontal orthographic look, clean and elegant like a hand-drafted plate. No readable text, no letters or numbers, no people, no watermark.
```

## Se ti avanza tempo

### 5 · E · L'archivio dello studio → «Chi siamo» nella home (`E-archivio.jpg`)
**Modello: Gemini 3 (Nano Banana Pro).**
```
Interior of a small Tuscan geometra's office archive: wooden shelves with rows of old cardboard folders and rolled drawings tied with string, a large wooden plan chest with wide flat drawers, one drawer half open showing yellowed technical drawings. Warm afternoon light through a window with navy blue shutters, dust in the light. Calm, honest, a sense of decades of work. Palette of warm cream, brick red and deep navy. Editorial photography, 35mm. No people, no readable text, no labels, no logos, no watermark.
```

### 6 · Le due icone → menu e barra del telefono (`icona-immobiliare.png`, `icona-progettazione.png`)
**Modello: GPT Image 2.** Proporzioni **1:1**, 2K, sfondo bianco. Io poi le trasformo in vettoriale e le pulisco.
```
Minimal line icon, centered on a plain white background: a house key whose head is shaped like a simple house with a low pitched roof and a small square chimney. One consistent stroke weight, rounded line ends, flat vector style, only two colors: deep navy blue #0F1E38 lines and a brick red #B8432F roof. No fill, no shading, no text.
```
```
Minimal line icon, centered on a plain white background: an open drawing compass whose two legs form the low pitched roof of a house, with a small square chimney, drawing the base line of the house below. One consistent stroke weight, rounded line ends, flat vector style, only two colors: deep navy blue #0F1E38 lines and a brick red #B8432F compass legs. No fill, no shading, no text.
```

### 7 · Due trame per gli sfondi (`trama-blu.jpg`, `trama-crema.jpg`)
**Modello: Firefly Image (il modello Adobe più recente)**, tipo «Arte». Oggi la quadrettatura la disegno io in codice: queste servono solo se vuoi più «carta vera».
```
Seamless texture of deep navy blue technical drawing paper with a faint fine square grid and very subtle paper fibers, even lighting, no drawings, no text.
```
```
Seamless texture of warm cream Tuscan lime plaster wall, very subtle, soft even daylight, no cracks, no text.
```

## Dove va ogni immagine

| Immagine | Dove | Formato sul sito |
|---|---|---|
| D chiavi | Porta Immobiliare, home (riquadri 4) | ritaglio quasi quadrato sul telefono, largo sul computer |
| C tavolo | Porta Progettazione, home (riquadri 4) | come sopra |
| A casa | Testata pagina Immobiliare; «prima» nel cursore «le carte sopra la casa» | 16:9 |
| B progetto | Testata pagina Progettazione; «dopo» nel cursore | 16:9, deve combaciare con la A |
| E archivio | «Chi siamo», home | 16:9 |
| Icone | Menu del computer e barra del telefono | vettoriali |
| Trame | Sfondi delle porte (riquadri 1 e 4) | ripetute |
