#!/usr/bin/env bash
# Baja de myinstants.com los memes de lista.txt y los efectos de efectos.txt y los deja nivelados (-16 LUFS, mono, máx. 25 s) en la carpeta indicada.
# Uso: bash preparar.sh /ruta/salida   ·   después: SONIDOS_DIR=/ruta/salida BOT_USER=... BOT_PASS=... node ../build.js
# Los MP3 NO se suben al repo: solo van los paquetes cifrados, cifrado con la clave del operador.
set -e; AQUI=$(cd "$(dirname "$0")" && pwd); OUT=${1:?carpeta de salida}; mkdir -p "$OUT/raw"; i=0
while IFS='|' read -r cat nombre archivo; do i=$((i+1)); [ -s "$OUT/raw/$archivo" ] || curl -sS -A "Mozilla/5.0" --max-time 30 -o "$OUT/raw/$archivo" "https://www.myinstants.com/media/sounds/$archivo"
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/raw/$archivo"); fl=""; awk "BEGIN{exit !($d>25)}" && fl=",afade=t=out:st=24:d=1,atrim=0:25"
  ffmpeg -nostdin -v error -i "$OUT/raw/$archivo" -af "silenceremove=start_periods=1:start_threshold=-50dB,loudnorm=I=-16:TP=-1.5:LRA=11$fl" -ac 1 -ar 44100 -b:a 80k -y "$OUT/$(printf %03d $i).mp3"
done < "$AQUI/lista.txt"
while IFS='|' read -r id archivo; do [ -s "$OUT/raw/$archivo" ] || curl -sS -A "Mozilla/5.0" --max-time 30 -o "$OUT/raw/$archivo" "https://www.myinstants.com/media/sounds/$archivo"; done < "$AQUI/efectos.txt"
python3 "$AQUI/efectos.py" "$OUT"; echo "listo: $i memes + efectos en $OUT"
