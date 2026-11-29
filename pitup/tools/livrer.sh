#!/usr/bin/env bash
# Render a HyperFrames project, check it against the PitUp charter, and copy it to the deliverables only if it passes.
# usage: [SON=mix.wav] livrer.sh <project dir> <Deliverable-Name.mp4> [charte_lint options: --script build.py --musique name:start]
set -euo pipefail
PROJ=$1; NAME=$2; shift 2
SP=/tmp/claude-0/-home-user-n8n/3a1d2361-6d15-5131-aa88-7efcec5ec51a/scratchpad
HERE=$(cd "$(dirname "$0")" && pwd)
rm -rf /root/.cache/hyperframes/history/* /tmp/hyperframes-extract-cache-0
mkdir -p "$PROJ/renders" "$SP/livrables"
OUT="$PROJ/renders/${NAME%.mp4}.mp4"
(cd "$PROJ" && npx -y hyperframes@0.8.181 render . --quality high --fps 30 -o "renders/${NAME%.mp4}.mp4" > "$SP/render_last.log" 2>&1) || { tail -20 "$SP/render_last.log"; exit 1; }
# SON=<wav>: put our own mastered mix back on the render (the renderer can lower a mix with sharp clicks by several dB)
if [ -n "${SON:-}" ]; then
  ffmpeg -v error -y -i "$OUT" -i "$SON" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -aac_coder twoloop -shortest "$OUT.son.mp4" && mv "$OUT.son.mp4" "$OUT"
  echo "son : $(ffmpeg -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -A1 'True peak' | tail -1 | xargs) (true peak, attendu <= -1 dBTP)"
fi
if python3 "$HERE/charte_lint.py" "$PROJ" --video "$OUT" "$@"; then
  cp "$OUT" "$SP/livrables/$NAME"; echo "livré : $SP/livrables/$NAME"
else
  echo "non livré : corriger les erreurs de charte ci-dessus"; exit 1
fi
