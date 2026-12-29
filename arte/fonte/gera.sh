#!/bin/bash
# gera TODA a arte de mod/ de novo.  uso: bash gera.sh PASTA_TEMP   (precisa de node + playwright, python3 + numpy, scipy, pillow)
set -e; cd "$(dirname "$0")"; T=${1:?diga uma pasta temporaria}; mkdir -p $T/px/nt $T/px/ic $T/cen
python3 pele.py                                                             # recorta as cabecas dos sprites originais (sprites/)
for q in 0 1 2 3; do node exporta.js CMI $T/px/campos $q/4 & done; wait      # campos da gosma do Miolo
for c in CMI CLM CCH CRI CUR; do node exporta_px.js $c $T/px/$c & done; wait # bonecos em pixel art
python3 miolo_gosma.py $T/px/campos $T/px/q $T/px/CMI                       # gosma por cima do Miolo e vozes roubadas
for c in sonho broa; do node exporta_casal.js $c $T/cs/$c & done; wait; python3 casal_gosma.py $T/cs sonho,broa   # Seu Sonho e Dona Broa
python3 cenario_px.py $T/cen; python3 cenario_luz.py; python3 cenario_gosma.py $T/cen; python3 palco.py $T
python3 notas_px.py $T/px/nt; python3 notas.py $T/px/nt
node icones_px.js $T/px/ic; python3 icones_px.py $T/px/ic; python3 caras.py $T/px/ic $T/caras.png
python3 junta.py $T lm,chaz,rilley,urso; python3 junta.py $T miolo; python3 junta.py $T vozes; python3 junta.py $T casal
python3 barra.py; python3 efeitos.py; python3 brasas.py; python3 sombras.py; python3 efeitos_gosma.py; python3 golpes.py
node morte_poses.js $T/morte; python3 morte.py $T/morte                      # cena de morte
python3 pausa.py                                                            # menu de pausa (modo varredura)
python3 capa.py                                                             # capa do disco no Freeplay
python3 verifica.py
