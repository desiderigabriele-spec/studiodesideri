# Gestionale: funzioni in più, come si costruisce, collegamenti

Ricerca del 12 dicembre 2026, dopo `09-gestionale-funzioni.md`. Risponde alla richiesta del cliente: tenere la grafica dello studio, cercare le funzioni che nel video non si vedono, studiare come costruirlo e dire tutti i collegamenti che servono.

Ogni riga ha la fonte letta quel giorno. Dove c'è scritto «da verificare» il dato non è stato letto alla fonte e non va usato come certo. Prezzi in dollari o euro come scritti nel listino, senza tasse.

## 1. Funzioni dei programmi per studi tecnici (non presenti nel video)

Letti cinque siti di programmi in commercio. Servono come elenco di idee, non come confronto di prezzi (i prezzi non sono stati letti).

- **Procedure tipo per pratica, pianificazione delle attività, controllo di tempi, costi e risorse, carico di lavoro del personale, preventivi e compensi.** — https://www.acca.it/software-gestione-studio-tecnico
- **Commesse, cantieri e sopralluoghi, documenti in un posto solo, dati sempre esportabili.** — https://magoot.it/
- **Pratiche con stato di avanzamento, modelli di SCIA e altri moduli, stima semplificata, parcelle, cassa e scadenzario, agenda, più utenti con password e permessi diversi.** — https://www.finson.com/software/gestionali/per-una-specifica-attivita-o-professione/progetto-geometri
- **Scheda pratica con storico «chi, quando, cosa», controllo dei doppioni, controllo formale di codice fiscale e partita IVA, comune/CAP/provincia automatici, protocollo dei documenti in entrata e uscita (anche email trascinate), scadenze con avviso a un altro utente.** — https://www.praticadigitale.com/software-gestionale-geometri/
- **Agenda, clienti e pratiche collegati, modelli di documento che si compilano da soli, protocollo, profili utente, procedure con attività a cascata, modelli di preventivo e di contratto d'incarico, costi e ricavi per pratica, calendario allineato con Outlook e Google.** — https://www.edilizianamirial.it/software-gestione-ufficio/

Scadenze di legge da calcolare: sono quelle già lette in `08-progettazione-fonti.md` (SCIA 30 giorni, sanatoria art. 36-bis 45 giorni, permesso di costruire 60 + 30, variazione catastale 30 giorni, agibilità 15 giorni; quest'ultima letta su Brocardi e da ricontrollare sul testo ufficiale).

## 2. Catasto e valori di mercato (Agenzia delle Entrate)

- **Mappa catastale (WMS).** Servizio pubblico, standard WMS 1.3.0, usabile da «specifiche applicazioni dell'utente». Licenza CC-BY 4.0; è obbligatorio citare l'Agenzia come titolare dei dati. C'è un limite di richieste contemporanee. Copre tutta Italia tranne Trento e Bolzano. Indirizzo del servizio: `https://wms.cartografia.agenziaentrate.gov.it/inspire/wms/ows01.php`. — https://www.agenziaentrate.gov.it/portale/schede/fabbricatiterreni/consultazione-cartografia-catastale/servizio-consultazione-cartografia
- **Visure.** Con SPID, CIE o CNS si consultano gratis le banche dati catastali anche per immobili non propri (visure attuali per soggetto, visure attuali o storiche per immobile, visure della mappa), in PDF. La piattaforma Sister dà anche il formato XML ma chiede una convenzione e un canone. Non risulta un collegamento automatico gratuito: le visure si scaricano a mano. — https://www.agenziaentrate.gov.it/portale/schede/fabbricatiterreni/visura-catastale/visura-catastale-online
- **Quotazioni OMI.** Per ogni zona di ogni comune un intervallo minimo/massimo in euro al metro quadro, per vendita e affitto, per tipo di immobile e stato. Uscita ogni sei mesi; ultimo semestre pubblicato: 1° semestre 2026 (pagina aggiornata il 15 ottobre 2026). Consultazione gratuita; scaricabili gratis i perimetri delle zone. Esiste una «fornitura dati OMI»: condizioni **da verificare**. — https://www.agenziaentrate.gov.it/portale/schede/fabbricatiterreni/omi/banche-dati/quotazioni-immobiliari
- **Visure tramite un servizio a pagamento (esempio, non una scelta).** Richieste singole al catasto da 0,10 €; visure catastali da 0,39 € con abbonamento e 1,90 € a richiesta singola; visure ipocatastali da 6,90 €; estratto di mappa 6,90 €; elaborato planimetrico 6,90 €. Limite giornaliero da 40 a 2.000 richieste secondo l'abbonamento. — https://console.openapi.com/it/apis/catasto/faq

## 3. Obblighi che toccano l'agenzia

- **Antiriciclaggio.** Tra gli «altri operatori non finanziari» obbligati ci sono «gli agenti in affari che svolgono attività in mediazione immobiliare in presenza dell'iscrizione al Registro delle imprese, ai sensi della legge 3 febbraio 1989, n. 39», anche per le locazioni con canone mensile pari o superiore a 10.000 euro. — D.Lgs. 231/2007, art. 3, comma 5, lettera e): https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2007-11-21;231~art3
- **Da verificare:** per quanti anni vanno conservati i documenti (l'art. 31 non si è aperto) e cosa va registrato di preciso. Lo decide chi segue l'agenzia.
- **Da verificare:** obbligo del preventivo scritto per il professionista (il testo di legge non si è aperto; un sito di programmi cita l'art. 9 del D.L. 1/2012).

## 4. Servizi da collegare: costi e condizioni

### Database e file
- Piano gratuito 0 $ al mese, ma i progetti si mettono in pausa dopo una settimana senza uso; piano a pagamento da 25 $ al mese, con copie giornaliere tenute 7 giorni. — https://supabase.com/pricing (letto il 12 dicembre 2026, già in `09`)
- Sedi precise in Europa: Irlanda, Parigi, Francoforte, Stoccolma. La sede generica «Europa» può comprendere Londra e Zurigo: va scelta una sede precisa. La sede non si può cambiare dopo la creazione. — https://supabase.com/docs/guides/platform/regions

### Server dell'applicazione
- Piano gratuito 0 $; piano Pro 20 $ al mese per ogni posto da sviluppatore, con 20 $ di consumo compresi; i posti di sola lettura sono gratis. — https://vercel.com/pricing
- Il piano gratuito è solo per uso personale o non commerciale: «You shall only use the Services under a Hobby plan for your personal or non-commercial use». Per un gestionale di lavoro serve il piano a pagamento. — https://vercel.com/legal/terms (punto 4)

### Email di servizio (inviti, cambio password, avvisi)
- Gratis fino a 3.000 email al mese e 100 al giorno; 20 $ al mese fino a 50.000. Per spedire dall'indirizzo dello studio vanno aggiunte alcune righe nelle impostazioni del dominio: serve il via libera del cliente sul dominio. — https://resend.com/pricing

### Calendario Google
- Uso senza costo nella fascia standard, con limiti pubblicati (10.000 richieste al minuto per progetto). — https://developers.google.com/workspace/calendar/api/guides/quotas

### Recensioni Google
- Per avere l'accesso serve gestire un profilo dell'attività verificato e attivo da almeno 60 giorni, avere un sito che rappresenta l'attività, e mandare una richiesta con un modulo; poi si aspetta l'approvazione. — https://developers.google.com/my-business/content/prereqs

### WhatsApp (piattaforma per le aziende)
- Si paga a messaggio consegnato, solo per i messaggi dall'azienda al cliente; i messaggi del cliente all'azienda non costano. Le risposte libere si possono mandare solo entro 24 ore dall'ultimo messaggio del cliente; per scrivere per primi servono messaggi con un modello approvato. I primi 1.000 messaggi di servizio al mese per ogni numero sono gratis. Le tariffe cambiano da paese a paese (pagina aggiornata l'11 dicembre 2026). Tariffa per l'Italia: **da leggere nel listino**. — https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing

### Firma a distanza con codice (esempio, non una scelta)
- Firma elettronica semplice 0,90 € a documento; firma elettronica avanzata 1,40 € a documento; codice via SMS 0,08 €, via email gratis; uso del collegamento gratis; ricarica minima 25 €; prezzi IVA esclusa. — https://www.otpservice.io/prezzi/
- Quale tipo di firma serve per ogni documento: **non lo decido io**.

### Lettura automatica dei documenti
Fornitore e nomi dei modelli sono stati detti al cliente in chat; qui solo fasce e regole.
- Fascia economica: 0,10 $ per milione di token in ingresso e 0,50 $ in uscita (fino a 100.000 token per richiesta). Fascia alta: 4 $ e 20 $. Lavori in differita a metà prezzo. — https://platform.claude.com/docs/en/about-claude/pricing
- I dati tenuti non sono usati per addestrare i modelli senza permesso esplicito; di norma il contenuto delle richieste non viene conservato, tranne per alcuni modelli che chiedono 30 giorni; i lavori in differita restano 29 giorni; i file caricati restano finché non si cancellano. — https://platform.claude.com/docs/en/manage-claude/api-and-data-retention
- Dove gira il calcolo: «global» (qualunque area) oppure solo Stati Uniti. Non c'è una scelta «solo Europa» nel collegamento diretto; su due piattaforme di altri fornitori la zona dipende dall'indirizzo usato: disponibilità in Europa **da verificare**. — https://platform.claude.com/docs/en/manage-claude/data-residency
- **Stima mia, non un dato:** con l'ipotesi di 2.500 token in ingresso e 300 in uscita per pagina, 10.000 pagine costano circa 4 $ nella fascia economica e circa 160 $ nella fascia alta. Va misurato su 50 pagine prima di partire.

### Non collegati per scelta o non letti
- **Portali immobiliari:** servono accordi con ogni portale. Non letto: **da verificare**.
- **PEC e fattura elettronica:** non si collegano. Il gestionale tiene registro e allegati; le fatture restano nel programma del commercialista.
- **Deposito privato del codice:** costo **da verificare**.

## 5. Pezzi di programma con licenza libera

Licenze lette sul registro dei pacchetti (`registry.npmjs.org`, campo `license` dell'ultima versione) il 12 dicembre 2026. Quando si usano vanno scritte in `docs/CREDITI.md` del gestionale.

| A cosa serve | Pacchetto | Licenza |
|---|---|---|
| Trascinare le schede tra le colonne | `@dnd-kit/core` | MIT |
| Calendario | `@fullcalendar/core` | MIT |
| Mappa | `leaflet` | BSD-2-Clause |
| Leggere e scrivere fogli Excel | `xlsx` | Apache-2.0 |
| Leggere file CSV | `papaparse` | MIT |
| Creare PDF | `pdf-lib` | MIT |
| Mostrare PDF | `pdfjs-dist` | Apache-2.0 |
| Leggere il testo delle scansioni | `tesseract.js` | Apache-2.0 |
| Controllo dei dati inseriti | `zod` | MIT |
| Struttura dell'applicazione | `next` | MIT |
| Collegamento al database | `@supabase/supabase-js` | MIT |

## 6. Cose non verificate

- Tariffa WhatsApp per l'Italia; costo del deposito privato del codice; condizioni dei portali; fornitura dati OMI.
- Art. 31 del D.Lgs. 231/2007 (conservazione) e regola sul preventivo scritto: Normattiva non ha risposto.
- Disponibilità in Europa della lettura automatica tramite altre piattaforme.
- Il sito pubblico dello studio è ancora in un deposito pubblico (controllato il 12 dicembre 2026): il gestionale va in un deposito separato e chiuso.
