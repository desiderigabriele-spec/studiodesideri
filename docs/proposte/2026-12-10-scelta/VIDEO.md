# Il video in alto: com'è fatto (10 dicembre 2026)

Per le pagine **Immobiliare** e **Progettazione**. Un video per pagina che gira da solo dietro al titolo, senza audio: cinque scene di 3 secondi con una dissolvenza di mezzo secondo, 13 secondi in tutto, poi ricomincia. Sopra, una parola dice cosa si vede (`SCENE_PAROLE` in `strumenti/genera.py`). C'è sempre «Ferma il video»; con «riduci movimento» resta il primo fotogramma fermo.

## Le regole

- **Niente facce riconoscibili:** persone di spalle o solo le mani. Nessuno sembra un cliente vero, non serve il consenso di nessuno. I pezzi in cui una faccia si girava sono stati tagliati.
- **Niente scritte leggibili, niente loghi.**
- **Sono scene d'esempio, non case dello studio.** Sul video c'è «Scene d'esempio, non sono nostri clienti» con il cartellino giallo: la dicitura va confermata dall'avvocato (punto 89 di `DA-CONFERMARE.md`).
- **La visita e le carte** mostrano il lavoro dell'agenzia: vanno online solo quando l'agenzia apre (punto 90).

## Come è fatto

1. **Primo fotogramma.** Dove c'era, la foto Firefly del cliente (C, D1, D2, D3), caricata su Higgsfield. Per le altre scene una foto di partenza con Nano Banana Pro, 2K, 16:9 (2 crediti l'una; la coda gratuita era ferma).
2. **Movimento.** Minimax Hailuo 2.3, 6 secondi, 768 (6 crediti a scena). Esce 1376×768, 24 fotogrammi al secondo.
3. **Montaggio.** `python3 strumenti/montaggio.py CARTELLA_DEI_CLIP` dalla cartella della proposta. Prende 3 secondi da ogni clip a partire dal secondo indicato sotto, li unisce con la dissolvenza, fa la versione larga (1280×720) e quella del telefono (576×768, ritagliata su chi si muove).
4. **Compressione.** AV1 CRF 40 (prima scelta) e H.264 CRF 27 (riserva). Studio e pesi nella guida, sezione «Il video in alto».

Costo totale: 6 foto × 2 + 10 scene × 6 = **72 crediti**.

## Immobiliare

| # | Parola | Clip | Primo fotogramma | Da dove taglio (s) | Lavoro Higgsfield |
|---|---|---|---|---|---|
| 1 | La vista | `i4-finestra.mp4` | foto D3 del cliente | 0,5 | c11f5929… |
| 2 | La porta di casa | `i1-porta.mp4` | foto D1 del cliente | 0,5 | ef5fb660… |
| 3 | La visita | `i2-visita.mp4` | foto di partenza «visita» | 1,1 (dopo i 4,5 s si girava la faccia dell'agente) | 3f9f1257… |
| 4 | Le carte, controllate | `i3-carte.mp4` | foto di partenza «carte» | 0,5 | 81d6dd08… |
| 5 | Le chiavi | `i5-chiave.mp4` | foto D2 del cliente | 2,9 (prima il cartellino volava strano) | 0ad494b4… |

## Progettazione

| # | Parola | Clip | Primo fotogramma | Da dove taglio (s) | Lavoro Higgsfield |
|---|---|---|---|---|---|
| 1 | Il progetto | `p0-tavolo.mp4` | foto C del cliente | 0,8 | 2bc773e1… |
| 2 | Il disegno | `p1-disegno.mp4` | foto di partenza «disegno» | 0,2 (dopo i 4 s il foglio si deformava) | 832d1ece… |
| 3 | Il sopralluogo | `p2-sopralluogo.mp4` | foto di partenza «sopralluogo» | 0,2 (alla fine l'uomo si girava) | b2519843… |
| 4 | Il rilievo | `p3-rilievo.mp4` | foto di partenza «rilievo» | 0,5 | dee7fc87… |
| 5 | La casa finita | `p4-casa.mp4` | foto di partenza «casa» | 0,5 | b2905648… |

## I prompt usati

### Foto di partenza (Nano Banana Pro, 2K, 16:9)

**visita**
```
Documentary-style photograph, 35mm lens, natural colors. Inside a bright, empty living room of a restored Tuscan country house: terracotta tile floor, white lime-plaster walls, dark wooden ceiling beams, a tall window open onto green olive-covered hills. A couple seen only from behind walks in slowly, holding hands. On the right edge, a woman in a navy blazer, partly out of frame and turned away, gestures toward the window. Soft morning light, calm and honest mood. No faces visible, no text, no logos, no watermarks.
```

**disegno**
```
Documentary-style close-up photograph, 50mm lens, shallow depth of field. A surveyor's hands drawing with a pencil on a large printed architectural floor plan spread on an old wooden desk; a scale ruler, a yellow laser distance meter and a folded site survey beside it. Warm afternoon window light from the right, dust in the air, calm and precise mood. Lines on the plan are abstract and unreadable. No faces, no readable text, no logos, no watermarks.
```

**carte**
```
Documentary close-up photograph, three-quarter overhead view of a wooden kitchen table in a Tuscan house: an open navy cardboard folder with printed sheets and a small floor plan, all lines and text unreadable and blurred; one hand points at a line on the page, another hand holds a pen; a ring of keys rests at the edge. Warm window light from the right, natural colors, shallow depth of field. No faces, no readable text, no logos, no watermarks.
```

**sopralluogo**
```
Documentary photograph, 28mm lens, natural colors. A man seen only from behind, in a navy work jacket, stands in a half-renovated room of an old Tuscan farmhouse with exposed brick walls, old chestnut ceiling beams and a dusty terracotta floor; he holds a tablet and looks up at the beams. Warm light enters from a window on the right, dust in the air. No face visible, no text, no logos, no watermarks.
```

**rilievo**
```
Documentary photograph, 35mm lens, early morning. A surveying total station on a yellow tripod stands in a grassy Tuscan field, placed in the right third of the frame; behind it, softly out of focus, an old stone farmhouse among olive trees and gentle hills with light mist. Warm low sun from the right. No people, no text, no logos, no watermarks.
```

**casa**
```
Documentary aerial photograph at golden hour: a restored Tuscan stone farmhouse with a terracotta roof and navy-blue shutters, placed in the right third of the frame, among olive trees and cypresses; warm lights glowing in two windows; soft rolling hills behind. Calm, natural colors. No people, no text, no logos, no watermarks.
```

### Movimento (Minimax Hailuo 2.3, 6 s, 768)

**i2-visita**
```
The couple, seen only from behind, walks slowly hand in hand toward the open window. The woman on the right turns her head toward the window and walks out of frame to the right, her face never visible. Slow, steady dolly forward. Soft morning light, realistic natural motion, calm documentary style.
```

**p1-disegno**
```
The hand draws a straight pencil line along the scale ruler, then lifts the pencil slightly. Dust floats in the warm window light. Static camera with a very slow push in. Realistic hands, calm documentary style.
```

**i1-porta**
```
The right leaf of the navy arched door swings slowly further open, revealing more of the bright interior with the terracotta floor and the window onto the hills. Very slow, smooth camera push in toward the doorway. Warm afternoon light. No people. Realistic, calm.
```

**i4-finestra**
```
A light breeze gently moves the open navy shutters; outside, the olive trees and cypresses sway softly and the warm sunlight shimmers. Very slow camera push in toward the window. No people. Realistic, calm.
```

**i5-chiave**
```
The brass key turns slowly in the lock with a small click; the red leather key tag sways gently; the door opens a few centimetres and warm light spills through the gap. Static camera. No people, no hands. Realistic, calm.
```

**p0-tavolo**
```
Very slow, smooth camera push in and slight pan toward the floor plan drawing on the right of the sheet; the soft window light and shadows drift slowly across the paper. No people, no hands. Realistic, calm.
```

**i3-carte**
```
The pointing finger slides slowly down the page and stops on a line; the other hand gently taps the pen. Static camera, shallow depth of field, warm window light. Realistic hands, calm documentary style.
```

**p2-sopralluogo**
```
The man, always seen from behind, slowly raises his head following the old ceiling beam, holding the tablet; dust floats in the warm light from the window. Slow camera tilt up toward the beams. His face never turns to the camera. Realistic, calm.
```

**p3-rilievo**
```
The head of the surveying instrument rotates slowly on the tripod; the morning mist drifts gently over the hills and the grass moves in a light breeze. Slow, smooth camera push in. No people. Realistic, calm.
```

**p4-casa**
```
Slow, smooth aerial drone push-in toward the restored farmhouse at golden hour; the cypresses sway slightly and the warm window lights glow. No people. Realistic, calm.
```
