#!/usr/bin/env bash
# Refuses a PitUp video page whose ending is not the animated signature logo (arrow entering the P).
# usage: check_fin.sh <index.html>
set -u
f="${1:?usage: check_fin.sh <index.html>}"
if grep -q "PitUpFin.add" "$f" || { grep -q 'id="cv"' "$f" && grep -q "arrow_white.png" "$f"; }; then
  echo "ok: fin avec le logo signature animé"
else
  echo "REFUSÉ: $f n'a pas la fin avec le logo animé (voir pitup/tools/fin_signature/README.md)" >&2
  exit 1
fi
