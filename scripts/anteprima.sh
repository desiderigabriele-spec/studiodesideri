#!/bin/sh
# Prepara la cartella che Vercel pubblica come anteprima, partendo dalle proposte.
# /             apertura scelta: il filmato che parte da solo e le tre scelte
# /scorrimento/ la versione di prima, con il film che avanza scorrendo (per confronto)
set -e
P=docs/proposte
mkdir -p _anteprima/scorrimento
cp -r "$P/2026-12-08-presentazione/." _anteprima/
cp -r "$P/2026-12-08-esperienza/." _anteprima/scorrimento/
