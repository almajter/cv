#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

latexmk -pdf -interaction=nonstopmode -halt-on-error cv.tex >/dev/null \
  || { echo "Build failed: cv.tex (see cv.log)" >&2; exit 1; }
latexmk -c cv.tex >/dev/null
echo "Built cv.pdf"
