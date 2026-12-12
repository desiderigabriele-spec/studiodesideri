# Spec

Ogni task di implementazione parte da un file in questa cartella. La spec è l'unico contesto che il worker riceve: deve bastare da sola, senza la conversazione da cui è nata.

## Nome del file

`NNN-nome-breve.md`, con numero progressivo a tre cifre e nome in minuscolo con trattini.

Esempi: `001-modello-ordine.md`, `014-fix-totale-carrello.md`.

## Formato

```markdown
# NNN — Titolo

**Worker:** implementer-fast | implementer | implementer-deep
**Stato:** bozza | pronta | in corso | in review | completata

## Obiettivo
Cosa va ottenuto e perché, in poche frasi. Il perché serve al worker
per decidere bene nei casi che la spec non prevede.

## File da toccare
Elenco completo dei file che il worker può creare o modificare.
I file di test corrispondenti sono sempre ammessi.
Tutto ciò che non è in elenco è fuori perimetro.

## Contesto
File da leggere per capire dove si inserisce il lavoro: dipendenze,
interfacce da rispettare, convenzioni da seguire.

## Comportamento richiesto
Interfacce pubbliche (firme, tipi, formati) e comportamento atteso,
compresi casi limite e casi di errore.

## Criteri di accettazione
Elenco verificabile: ogni voce deve poter essere confermata da un test
o da un controllo preciso.

## Test richiesti
Quali test scrivere, con quale framework e con quale comando eseguirli.

## Fuori perimetro
Cosa il worker NON deve fare, se c'è il rischio che lo faccia.
```

Per un bug, alla sezione "Comportamento richiesto" si aggiungono:

- **Comportamento attuale**: cosa succede oggi, con i passi per riprodurlo.
- **Comportamento atteso**: cosa dovrebbe succedere.

## Regole

- Una spec descrive un solo task affidabile a un solo worker. Se servono due worker, sono due spec.
- Due spec in lavorazione nello stesso momento non devono elencare gli stessi file.
- Se durante il lavoro la spec si rivela sbagliata, la corregge l'orchestratore e il task riparte: il worker non la reinterpreta.
