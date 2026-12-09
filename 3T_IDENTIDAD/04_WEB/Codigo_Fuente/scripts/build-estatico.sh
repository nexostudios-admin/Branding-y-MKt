#!/usr/bin/env bash
# Genera la versión estática del sitio en out/ (GitHub Pages u otro hosting sin servidor).
# Uso: NEXT_PUBLIC_SITE_URL=https://usuario.github.io/repo NEXT_PUBLIC_BASE_PATH=/repo bash scripts/build-estatico.sh
set -euo pipefail
cd "$(dirname "$0")/.."
# La API del formulario necesita servidor: se aparta durante el build y se restaura siempre.
tmp="$(mktemp -d)"
mv src/app/api "$tmp/api"
trap 'mv "$tmp/api" src/app/api; rmdir "$tmp"' EXIT
NEXT_PUBLIC_STATIC=1 npx next build
touch out/.nojekyll
echo "Sitio estático listo en $(pwd)/out"
