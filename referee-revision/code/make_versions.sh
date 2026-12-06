#!/bin/sh
# make_versions.sh <main.tex> <outdir>: build the three PDFs a revision needs from one source.
#   marked.pdf  - changes package in default mode (bold additions, per our markup rule)
#   clean.pdf   - \usepackage[final]{changes}: additions plain, deletions gone
# The source keeps the MARKUP token in \usepackage[MARKUP]{changes}; this script substitutes it.
set -e
SRC="$1"; OUT="$2"; D=$(cd "$(dirname "$SRC")" && pwd); B=$(basename "$SRC" .tex)
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$OUT"
for v in marked clean; do
  if [ $v = marked ]; then opt=draft; else opt=final; fi
  sed "s/\[MARKUP\]{changes}/[$opt]{changes}/" "$SRC" > "$D/$B-$v.tex"
  sh "$HERE/compile.sh" "$D/$B-$v.tex" "$OUT" >/dev/null
  rm -f "$D/$B-$v.tex"
  echo "built $OUT/$B-$v.pdf"
done
