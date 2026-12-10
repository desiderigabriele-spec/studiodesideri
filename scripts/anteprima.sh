#!/bin/sh
# Prepara la cartella che Vercel pubblica come anteprima, partendo dalle proposte.
# /             porta alla prova del sito più recente (/scelta/home.html): così l'indirizzo principale mostra sempre l'ultima versione
# /apertura/    l'apertura dell'8 dicembre (filmato e tre scelte), tenuta per confronto
# /scorrimento/ la versione di prima, con il film che avanza scorrendo (per confronto)
# /dieci/       le dieci soluzioni per la schermata di scelta
# /home/        proposta del 9 dicembre: fondo bianco e blu marina, logo che si disegna con la linea di caricamento, riquadri e partner (filmato v7 con il trasferimento dal foglio al terreno, solo a 1080)
# /struttura/   proposta del 9 dicembre: tre strutture della pagina iniziale (Tre tavole, Il sopralluogo, Il metro), con guida e note
# /strade/      proposta del 9 dicembre: dopo il filmato si sceglie Immobiliare o Progettazione, e si cambia con un pulsante fisso (tre varianti)
# /scelta/      proposta del 10 dicembre: la home con le due porte, menu con le tendine sul computer, barra in basso sul telefono, elenco immobili con i filtri
# /barra/       proposta del 10 dicembre: la barra in basso del telefono con il tondo «Contatta» al centro (quattro varianti)
# /orologio/    proposta del 10 dicembre: la barra a orologio disegnata dal cliente (tre colori dei cinturini)
# /scorre/      proposta del 10 dicembre: cosa fa la barra a orologio quando si scorre (piccola, sparisce, trasparente)
# /prima/       proposta del 10 dicembre: la prima schermata della home, cinque impaginazioni con testi nuovi e le alternative al velo blu
set -e
P=docs/proposte
mkdir -p _anteprima/apertura _anteprima/scorrimento _anteprima/dieci _anteprima/home _anteprima/struttura _anteprima/strade _anteprima/scelta _anteprima/barra _anteprima/orologio _anteprima/scorre _anteprima/prima
cp -r "$P/2026-12-08-presentazione/." _anteprima/apertura/
cp -r "$P/2026-12-08-esperienza/." _anteprima/scorrimento/
cp -r "$P/2026-12-08-dieci-soluzioni/." _anteprima/dieci/
# -L: nella cartella «home» il filmato è un collegamento a quello della presentazione, qui serve la copia vera
cp -rL "$P/2026-12-09-home/." _anteprima/home/
rm -rf _anteprima/home/strumenti
cp -r "$P/2026-12-09-struttura/." _anteprima/struttura/
cp -r "$P/2026-12-09-due-strade/." _anteprima/strade/
rm -rf _anteprima/strade/strumenti
cp -r "$P/2026-12-10-scelta/." _anteprima/scelta/
rm -rf _anteprima/scelta/strumenti
cp -r "$P/2026-12-10-barra-tonda/." _anteprima/barra/
cp -r "$P/2026-12-10-orologio/." _anteprima/orologio/
cp -r "$P/2026-12-10-barra-scorre/." _anteprima/scorre/
cp -r "$P/2026-12-10-prima-schermata/." _anteprima/prima/
rm -rf _anteprima/prima/strumenti
# indirizzo principale: icona del sito e una pagina che porta alla prova più recente (il rinvio vero è in vercel.json)
cp "$P/2026-12-10-scelta/favicon.svg" "$P/2026-12-10-scelta/favicon-32.png" "$P/2026-12-10-scelta/apple-touch-icon.png" "$P/2026-12-10-scelta/favicon.ico" _anteprima/
cat > _anteprima/index.html <<'FINE'
<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><title>Studio Desideri</title><meta name="robots" content="noindex">
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta http-equiv="refresh" content="0; url=/scelta/home.html"></head>
<body><p><a href="/scelta/home.html">Vai al sito</a></p></body></html>
FINE
