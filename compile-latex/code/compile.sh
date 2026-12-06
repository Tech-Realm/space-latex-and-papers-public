#!/bin/sh
# compile.sh <main.tex> [outdir]: tectonic if present (fetches packages on demand), else latexmk -pdf, else pdflatex+bibtex x3.
set -e
TEX="$1"; OUT="${2:-$(dirname "$TEX")}"
mkdir -p "$OUT"
if command -v tectonic >/dev/null 2>&1; then
  tectonic -X compile --outdir "$OUT" "$TEX"
elif command -v latexmk >/dev/null 2>&1; then
  latexmk -pdf -interaction=nonstopmode -output-directory="$OUT" "$TEX"
else
  B=$(basename "$TEX" .tex); D=$(dirname "$TEX")
  (cd "$D" && pdflatex -interaction=nonstopmode -output-directory="$OUT" "$B" && bibtex "$OUT/$B" && pdflatex -interaction=nonstopmode -output-directory="$OUT" "$B" && pdflatex -interaction=nonstopmode -output-directory="$OUT" "$B")
fi
echo "PDF: $OUT/$(basename "$TEX" .tex).pdf"
