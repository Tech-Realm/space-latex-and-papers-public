#!/bin/sh
# check_paper.sh <pdf> [expected text...]: exists, >=1 page, no unresolved refs/cites ("??" or "[?]"), expected text present.
set -e
P="$1"; shift
test -s "$P" || { echo "FAIL missing $P"; exit 1; }
N=$(pdfinfo "$P" | awk '/^Pages:/{print $2}')
test "${N:-0}" -ge 1 || { echo "FAIL pages=$N"; exit 1; }
T=$(pdftotext "$P" - | tr -s ' \n' ' ')
echo "$T" | grep -q '??' && { echo "FAIL unresolved reference (??)"; exit 1; }
echo "$T" | grep -q '\[?\]' && { echo "FAIL unresolved citation [?]"; exit 1; }
for w in "$@"; do echo "$T" | grep -qF "$w" || { echo "FAIL missing text: $w"; exit 1; }; done
echo "OK pages=$N"
