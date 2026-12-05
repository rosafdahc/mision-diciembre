#!/bin/sh
# Sube el juego a GitHub (lo que ve él). Uso: sh herramientas/publicar.sh "mensaje del cambio"
cd "$(dirname "$0")/.." || exit 1
v=$(date '+%Y-%m-%d %H:%M:%S')
sed -i "s/^const VERSION = '[^']*'/const VERSION = '$v'/" index.html
grep -q "^const VERSION = '$v'" index.html || { echo "no encontré VERSION en index.html"; exit 1; }
git add -A && git commit -q -m "${1:-Actualización}" && git push -q && echo "subido: versión $v"
