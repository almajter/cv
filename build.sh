#!/usr/bin/env bash
# Build PDFs from the LaTeX sources.
#   ./build.sh          build CV and cover letter
#   ./build.sh cv       build only the CV (cv.pdf)
#   ./build.sh cover    build only the cover letter (cover.pdf)
#   ./build.sh docx     convert the cover letter to Word (cover.docx, needs pandoc)
set -euo pipefail
cd "$(dirname "$0")"

build() {
  latexmk -pdf -interaction=nonstopmode -halt-on-error "$1.tex" >/dev/null \
    || { echo "Build failed: $1.tex (see $1.log)" >&2; exit 1; }
  latexmk -c "$1.tex" >/dev/null
  echo "Built $1.pdf"
}

docx() {
  # glyphtounicode is a pdfTeX-only file; pandoc can't load it and doesn't need it.
  pandoc "$1.tex" -f latex -t docx -o "$1.docx" 2> >(grep -v glyphtounicode >&2)
  uv run --quiet docx_layout.py "$1.docx"
  echo "Built $1.docx"
}

case "${1:-all}" in
  cv)    build cv ;;
  cover) build cover ;;
  docx)  docx cover ;;
  all)   build cv; if [ -f cover.tex ]; then build cover; fi ;;
  *)     echo "Usage: $0 [cv|cover|docx|all]" >&2; exit 1 ;;
esac
