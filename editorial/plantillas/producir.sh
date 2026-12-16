#!/usr/bin/env bash
# Produce una semana completa: valida textos, exporta posts y carruseles (JPG), compone la música
# y renderiza los reels en video (MP4 con música). Uso: plantillas/producir.sh semana-NN [semana-NN ...]
set -euo pipefail
cd "$(dirname "$0")/.."
PY=${PY:-python3}
for S in "$@"; do
  echo "== $S"
  python3 plan/validar.py "$S" fab | tail -1
  python3 plan/validar.py "$S" ha | tail -1
  node plantillas/exportar.js "$S"
  $PY plantillas/sonido/temporada.py "$S" --procesos 3 | tail -1
  node plantillas/exportar_reels.js "$S" --workers 3 --crf 24 | tail -2
done
