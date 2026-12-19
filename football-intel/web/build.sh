#!/usr/bin/env bash
# Build the private site into web/dist: the dashboard files plus the Supabase layer.
# Run from any directory: football-intel/web/build.sh
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
static="$here/../src/footintel/api/static"
dist="$here/dist"
rm -rf "$dist"
mkdir -p "$dist"
cp "$static"/{index.html,app.js,names.js,nav.js,style.css,value.html,value.js,value.css} "$here"/{anime.min.js,site.js,site.css,config.js,betpawa-paste.js} "$dist"/
cp "$here/vercel.json" "$here/manifest.webmanifest" "$here/sw.js" "$dist"/
# D150: every deploy changes sw.js (cache name + build id), so installed apps notice it,
# take the new files and reload once (site.js).
build_id="${CF_PAGES_COMMIT_SHA:-$(git -C "$here" rev-parse HEAD 2>/dev/null || date +%s)}"
sed -i "s/^const SHELL = \"\(fi-shell-v[0-9]*\)\";/const SHELL = \"\1-${build_id:0:8}\";/" "$dist/sw.js"
grep -q "^const SHELL = \"fi-shell-v[0-9]*-" "$dist/sw.js"
cp -r "$here/icons" "$dist"/
# D146: sign-in mascot sprite sheets (rendered with Blender, packed by mascot/pack_sheets.py).
mkdir -p "$dist/mascot" && cp "$here"/mascot/*.webp "$here/mascot/mascot.json" "$dist/mascot"/
# D143: Cloudflare Pages reads the same security headers from _headers.
python3 - "$here/vercel.json" "$dist/_headers" <<'PY'
import json, sys
rules = json.load(open(sys.argv[1]))["headers"]
out = []
for rule in rules:
    out.append("/*" if rule["source"] == "/(.*)" else rule["source"])
    out += [f"  {h['key']}: {h['value']}" for h in rule["headers"]]
open(sys.argv[2], "w").write("\n".join(out) + "\n")
PY
# Cloudflare Pages strips ".html" with a redirect; serve the old names directly so the
# offline cache (sw.js) and existing links keep working.
printf '/index.html / 200\n/value.html /value 200\n' > "$dist/_redirects"

SUPABASE_JS='<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js" integrity="sha384-0w2KAL2YHP6wKOkUDzkCDGgVvfmHnj02DHeQ6XcHOgTfFsGyonKOpShMH1x6nk9o" crossorigin="anonymous"></script>'
# D127: installable app (manifest, icons, theme colour for the phone's status bar).
PWA_HEAD='<link rel="manifest" href="manifest.webmanifest">\n<meta name="theme-color" content="#000000">\n<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="Football Intel">'
for page in index.html:app.js value.html:value.js; do
  file="$dist/${page%%:*}"
  script="${page##*:}"
  grep -q "<script src=\"$script\"></script>" "$file"
  sed -i \
    -e "s|</head>|<meta name=\"robots\" content=\"noindex, nofollow\">\n<link rel=\"stylesheet\" href=\"site.css\">\n$PWA_HEAD\n</head>|" \
    -e "s|<script src=\"$script\"></script>|$SUPABASE_JS\n<script src=\"config.js\"></script>\n<script src=\"betpawa-paste.js\"></script>\n<script src=\"anime.min.js\"></script>\n<script src=\"site.js\"></script>\n<script src=\"$script\"></script>|" \
    "$file"
done
# CDN_COMMIT=<sha>: serve the scripts and styles from jsDelivr at that pushed commit, with
# integrity hashes, so the Vercel deployment holds only the small HTML and config files.
if [ -n "${CDN_COMMIT:-}" ]; then
  cdn="https://cdn.jsdelivr.net/gh/benkas418-alt/n8n@$CDN_COMMIT/football-intel"
  for asset in app.js:src/footintel/api/static names.js:src/footintel/api/static nav.js:src/footintel/api/static style.css:src/footintel/api/static \
               value.js:src/footintel/api/static value.css:src/footintel/api/static site.js:web site.css:web \
               betpawa-paste.js:web; do
    name="${asset%%:*}"
    url="$cdn/${asset##*:}/$name"
    sri="sha384-$(openssl dgst -sha384 -binary "$dist/$name" | openssl base64 -A)"
    curl -fsS "$url" | cmp -s - "$dist/$name" || { echo "!! $url differs from the local file: push first" >&2; exit 1; }
    sed -i -e "s|src=\"$name\"|src=\"$url\" integrity=\"$sri\" crossorigin=\"anonymous\"|" \
           -e "s|href=\"$name\"|href=\"$url\" integrity=\"$sri\" crossorigin=\"anonymous\"|" \
      "$dist/index.html" "$dist/value.html"
    rm "$dist/$name"
  done
fi
echo "Site built in $dist"
