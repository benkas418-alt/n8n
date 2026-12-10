#!/usr/bin/env bash
# Remet en place les outils PitUp qui vivent HORS du dépôt (ils disparaissent avec le conteneur).
# usage : bash pitup/memoire/3-atelier/installer.sh etat|skills|voix|son|sondesign|video|tout
# Chaque module ne fait rien si l'outil est déjà là. Aucun secret, aucune dépense.
set -u
H=/home/user; SK=${SKILLS_DIR:-$HOME/.claude/skills}
ok() { printf '  ok      %s\n' "$1"; }; ko() { printf '  MANQUE  %s\n' "$1"; }

etat() {
  echo "Outils :"
  [ -x "$H/voxcpm/.venv/bin/python" ] && ok "voix (VoxCPM2) : $H/voxcpm/.venv" || ko "voix : lancer « installer.sh voix »"
  [ -x "$H/fw/bin/python" ] && ok "transcription (faster-whisper) : $H/fw" || ko "transcription : lancer « installer.sh voix »"
  [ -d "$H/leonxlnx/earshot/.venv" ] && ok "écoute (earshot) : $H/leonxlnx/earshot" || ko "écoute : lancer « installer.sh son »"
  [ -x "$H/sonvenv/bin/python" ] && ok "sound design (sonvenv) : $H/sonvenv" || ko "sound design : lancer « installer.sh sondesign »"
  command -v ffmpeg >/dev/null && ok "ffmpeg" || ko "ffmpeg"
  command -v npx >/dev/null && ok "npx (HyperFrames se lance par npx, rien à installer)" || ko "npx"
  echo "Compétences : $(ls "$SK" 2>/dev/null | wc -l) dans $SK"
  [ -x "$H/ext/blender/blender-5.2.5-linux-x64/blender" ] && ok "Blender 5.2.5 LTS : $H/ext/blender" || ko "Blender : lancer « installer.sh video »"
  # gsap-timeline, kinetic-typography et mockup-device-3d venaient d'iart-ai/motion-skills (11 nov.) ; aucun module ne les réinstalle.
  for s in pitup-content-engine conversion-copywriting-engine viral-psychology-strategist earshot real-sound hyperframes video-shotcraft sound sound-effects free-audio motion-doctrine animation-principles remotion-motion-graphics gsap-timeline motionsmith; do
    [ -f "$SK/$s/SKILL.md" ] && ok "$s" || ko "$s"
  done
  echo "Disque libre : $(df -h / | awk 'NR==2{print $4}') (HyperFrames refuse de rendre sous 1 Go)"
}

# Copie chaque dossier qui contient un SKILL.md depuis un dépôt public vers ~/.claude/skills.
skills() {
  mkdir -p "$SK" "$H/.skills-src"
  # Les trois compétences du fondateur sont dans le dépôt.
  for d in "$(dirname "$0")/../../skills"/*/; do [ -f "$d/SKILL.md" ] && cp -r "$d" "$SK/" ; done
  for r in Leonxlnx/earshot charlie947/motion-graphics-skills kylezantos/design-motion-principles LottieFiles/motion-design-skill \
           dickwu/apple-design-skill nextlevelbuilder/ui-ux-pro-max-skill bradautomates/claude-video \
           muratcankoylan/agent-skills-for-context-engineering Vincentwei1021/video-shotcraft ayghri/i-have-adhd; do
    d="$H/.skills-src/$(basename "$r")"
    [ -d "$d" ] || git clone -q --depth 1 "https://github.com/$r.git" "$d" || { echo "  échec du clonage : $r"; continue; }
    find "$d" -name SKILL.md -not -path '*/node_modules/*' | while read -r f; do
      n=$(basename "$(dirname "$f")"); [ -e "$SK/$n" ] || cp -r "$(dirname "$f")" "$SK/$n"
    done
  done
  # p5.js 2.4.0 (dessin génératif) dans $H/ext/npm/node_modules (27 nov. : le fondateur garde p5.js et video-shotcraft seulement)
  mkdir -p "$H/ext/npm"; [ -d "$H/ext/npm/node_modules/p5" ] || (cd "$H/ext/npm" && { [ -f package.json ] || npm init -y >/dev/null; } && npm install --silent p5@2.4.0)
  [ -f "$SK/hyperframes/SKILL.md" ] || npx -y skills add heygen-com/hyperframes -g --agent claude-code -y </dev/null >/dev/null 2>&1 || true
  echo "Compétences : $(ls "$SK" | wc -l) dans $SK"
}

voix() {
  [ -x "$H/voxcpm/.venv/bin/python" ] || { mkdir -p "$H/voxcpm" && python3 -m venv "$H/voxcpm/.venv" &&
    "$H/voxcpm/.venv/bin/pip" install -q voxcpm==2.0.3 librosa soundfile; }
  [ -x "$H/fw/bin/python" ] || { python3 -m venv "$H/fw" && "$H/fw/bin/pip" install -q faster-whisper soundfile numpy; }
  etat | sed -n 2,3p
}

son() {
  d="$H/leonxlnx/earshot"
  [ -d "$d" ] || { mkdir -p "$H/leonxlnx" && git clone -q --depth 1 https://github.com/Leonxlnx/earshot.git "$d"; }
  [ -d "$d/.venv" ] || { python3 -m venv "$d/.venv" && "$d/.venv/bin/pip" install -q -e "$d"; }
  etat | sed -n 4p
}

# Sound design (3 déc.) : 3 compétences MIT + l'outil Mixkit de sxhzju/sfx, un seul venv pour tout (numpy 2.1.2 épinglé par sound-effects).
# FSD50K (CC0, 2,9 Go à télécharger, 7,2 Go en tout) n'est PAS installé ici : le demander au fondateur, puis
#   $H/sonvenv/bin/python ~/.claude/skills/sound-effects/scripts/sfx.py samples --download-fsd50k $H/fsd50k
sondesign() {
  mkdir -p "$SK" "$H/ext/sound"
  for r in ruminoob/sound-skill owoevan-dev/sfx-skill MichaelBarney/agent-skills sxhzju/sfx; do
    d="$H/ext/sound/$(echo "$r" | tr / _)"
    [ -d "$d" ] || git clone -q --depth 1 "https://github.com/$r.git" "$d" || echo "  échec du clonage : $r"
  done
  E="$H/ext/sound"
  [ -e "$SK/sound" ] || cp -r "$E/ruminoob_sound-skill/sound" "$SK/sound"
  [ -e "$SK/sound-effects" ] || cp -r "$E/owoevan-dev_sfx-skill/skills/sound-effects" "$SK/sound-effects"
  [ -e "$SK/free-audio" ] || cp -r "$E/MichaelBarney_agent-skills/skills/free-audio" "$SK/free-audio"
  # sfx-sources (sxhzju) n'est pas installé comme compétence : seule sa commande « mixkit » est permise (voir pitup-son).
  [ -x "$H/sonvenv/bin/python" ] || { python3 -m venv "$H/sonvenv" &&
    "$H/sonvenv/bin/pip" install -q -r "$SK/sound-effects/requirements.txt" &&
    "$H/sonvenv/bin/pip" install -q scipy soundfile matplotlib pyloudnorm pedalboard; }
  (cd /tmp && "$H/sonvenv/bin/python" "$SK/sound-effects/scripts/sfx.py" doctor | sed -n 1,3p)
  [ -d "$H/leonxlnx/earshot/.venv" ] || echo "  earshot manque : lancer « installer.sh son »"
}

# Atelier vidéo (3 déc.) : compétences de iart-ai/motion-design-skills, haidrrrry/claude-remotion-skill et des compétences
# internes du dépôt HyperFrames, plus Blender 5.2.5 LTS (binaire officiel vérifié par SHA-256, rendu sans écran).
# Plus les compétences GSAP officielles et Motionsmith (3 déc., 2e lot). Remotion et la bibliothèque GSAP ne s'installent pas ici : Remotion par projet (version exacte, licence à vérifier), GSAP est dans pitup/shared-assets.
video() {
  mkdir -p "$SK" "$H/ext/video"
  for r in iart-ai/motion-design-skills haidrrrry/claude-remotion-skill heygen-com/hyperframes greensock/gsap-skills manuvegax/motionsmith; do
    d="$H/ext/video/$(echo "$r" | tr / _)"
    [ -d "$d" ] || git clone -q --depth 1 "https://github.com/$r.git" "$d" || echo "  échec du clonage : $r"
  done
  V="$H/ext/video"
  # after-effects (iart-ai) est laissé de côté : pas d'After Effects dans le conteneur.
  for s in animation-principles beat-sync-editing logo-animation motion-art-direction shot-composition color-motion motion-background remotion-video; do
    [ -e "$SK/$s" ] || cp -r "$V/iart-ai_motion-design-skills/skills/$s" "$SK/$s"; done
  # changelog-video (HyperFrames) est laissé de côté : polices sous licence et musique maison.
  for s in motion-doctrine cut-the-curve seam-craft captions-overlay oversized-cursor; do
    [ -e "$SK/$s" ] || cp -r "$V/heygen-com_hyperframes/.claude/skills/$s" "$SK/$s"; done
  if [ ! -e "$SK/remotion-motion-graphics" ]; then
    cp -r "$V/haidrrrry_claude-remotion-skill/remotion-motion-graphics" "$SK/"
    # Son déclencheur d'origine (« chaque vidéo ») prendrait la main sur HyperFrames : on le limite aux projets Remotion.
    sed -i 's|^description:.*|description: Motion design rules and patterns for Remotion (React video). PitUp scope - use ONLY when a video is built with Remotion, which needs the Remotion licence check first (see pitup/memoire/2-dossiers/atelier-video.md). PitUp videos are built with HyperFrames by default; for those, read references/design-rules.md and motion-patterns.md as craft rules only. Covers springs and easing, staggered entrances, the five-layer scene stack, Ken Burns, grain, and the render-look-fix loop.|' "$SK/remotion-motion-graphics/SKILL.md"
  fi
  # Les 8 compétences officielles GSAP (MIT).
  for s in "$V"/greensock_gsap-skills/skills/*/; do n=$(basename "$s"); [ -e "$SK/$n" ] || cp -r "$s" "$SK/$n"; done
  # Motionsmith (MIT) par son propre installateur ; il trouve Playwright grâce à MOTION_NODE_MODULES.
  # Son compagnon motion-architect n'est pas utilisé (il appelle l'API Gemini et télécharge des vidéos).
  [ -e "$SK/motionsmith" ] || (cd "$V/manuvegax_motionsmith" && python3 install.py --claude >/dev/null)
  # Ses outils Python tournent avec le venv son (NumPy, Pillow) ; OpenCV sert à watch_reference.py (analyse d'une vidéo de référence).
  [ -x "$H/sonvenv/bin/python" ] && { "$H/sonvenv/bin/python" -c "import cv2" 2>/dev/null || "$H/sonvenv/bin/pip" install -q opencv-python-headless; }
  MOTION_NODE_MODULES=/opt/node-tools/node_modules node "$SK/motionsmith/scripts/kit/runtime.mjs" --probe 2>/dev/null | grep -q '"launch":true' \
    && echo "  Motionsmith : rendu prêt (exporter MOTION_NODE_MODULES=/opt/node-tools/node_modules)" || echo "  Motionsmith : Playwright introuvable"
  B="$H/ext/blender"; BV=5.2.5
  if [ ! -x "$B/blender-$BV-linux-x64/blender" ]; then
    mkdir -p "$B" && (cd "$B" && curl -sS -O "https://download.blender.org/release/Blender5.2/blender-$BV-linux-x64.tar.xz" &&
      curl -sS -O "https://download.blender.org/release/Blender5.2/blender-$BV.sha256" &&
      grep linux-x64.tar.xz "blender-$BV.sha256" | sha256sum -c - && tar -xJf "blender-$BV-linux-x64.tar.xz" && rm "blender-$BV-linux-x64.tar.xz")
  fi
  # Eevee a besoin d'EGL (rendu logiciel Mesa) ; Cycles en CPU marche sans.
  ldconfig -p | grep -q libEGL.so.1 || apt-get install -y -q libegl1 libegl-mesa0 libgl1-mesa-dri libgbm1 >/dev/null 2>&1 || echo "  EGL manque : Eevee ne rendra pas (Cycles marche)"
  "$B/blender-$BV-linux-x64/blender" --version 2>/dev/null | head -1
}

video2() {
  # 2e lot de dépôts motion (4 déc.) : audit dans 2-dossiers/atelier-video.md, section « 3e lot ».
  mkdir -p "$SK" "$H/ext/video2"; V="$H/ext/video2"
  for r in frankxai/awesome-motion-design-agent-skills jangles-byte/atelier iart-ai/motion-skills kiselas/every-frame-is-code VisualxIntelligence/motion-tools-and-skills Hmzbo/animation-skills; do
    d="$V/$(echo "$r" | tr / _)"; [ -d "$d" ] || git clone -q --depth 1 "https://github.com/$r.git" "$d" || echo "  échec du clonage : $r"
  done
  [ -e "$SK/motion-kit" ] || { cp -r "$V/kiselas_every-frame-is-code" "$SK/motion-kit"; rm -rf "$SK/motion-kit/.git"; }
  # Noms génériques (motion, color, critique…) préfixés pour ne pas se déclencher à la place d'autres compétences.
  for s in typography-and-layout motion critique color design-direction; do
    [ -e "$SK/atelier-$s" ] || { cp -r "$V/jangles-byte_atelier/skills/$s" "$SK/atelier-$s"; sed -i "0,/^name:.*/s//name: atelier-$s/" "$SK/atelier-$s/SKILL.md"; }; done
  # saas-motion-video : ne pas lancer tools/fal_shots.py (API payante fal.ai). talking-head-b-roll : transcription locale seulement, jamais son option ElevenLabs.
  for s in saas-motion-video product-launch-motion motion-design-principles talking-head-b-roll ffmpeg-skill color-grade hyperframes-motion-reel; do
    [ -e "$SK/$s" ] || cp -r "$V/VisualxIntelligence_motion-tools-and-skills/skills/$s" "$SK/$s"; done
  [ -e "$SK/gsap-motion" ] || cp -r "$V/Hmzbo_animation-skills/skills/proprietary-free/gsap-motion" "$SK/gsap-motion"
  [ -e "$SK/motion-director" ] || cp -r "$V/frankxai_awesome-motion-design-agent-skills/skills/motion-director" "$SK/motion-director"

  # Design d'interface (10 déc.) : pbakaus/impeccable, Leonxlnx/taste-skill, vercel-labs/agent-skills
  for r in pbakaus/impeccable Leonxlnx/taste-skill vercel-labs/agent-skills; do
    [ -d "$V/${r/\//_}" ] || git clone -q --depth 1 "https://github.com/$r" "$V/${r/\//_}"; done
  [ -e "$SK/impeccable" ] || cp -r "$V/pbakaus_impeccable/.claude/skills/impeccable" "$SK/impeccable"
  [ -e "$SK/design-taste-frontend" ] || cp -r "$V/Leonxlnx_taste-skill/skills/taste-skill" "$SK/design-taste-frontend"
  [ -e "$SK/web-design-guidelines" ] || cp -r "$V/vercel-labs_agent-skills/skills/web-design-guidelines" "$SK/web-design-guidelines"
  # Packs iart (pubs, e-commerce, TikTok) et compétences officielles Remotion (décision du 4 déc. : licence « individu »).
  for r in iart-ai/ad-video-skills iart-ai/ecommerce-video-skills iart-ai/tiktok-video-skills remotion-dev/skills; do
    d="$V/$(echo "$r" | tr / _)"; [ -d "$d" ] || git clone -q --depth 1 "https://github.com/$r.git" "$d" || echo "  échec du clonage : $r"
    for s in "$d"/skills/*/; do n=$(basename "$s"); t=$n; [ "$n" = launch-video ] && [ "$r" = iart-ai/ad-video-skills ] && t=iart-launch-video
      [ -e "$SK/$t" ] || { cp -r "$s" "$SK/$t"; [ "$t" != "$n" ] && sed -i "0,/^name:.*/s//name: $t/" "$SK/$t/SKILL.md"; }; done
  done
}

video3() {
  # 3e lot (5 déc., dépôts cités dans le reel de shiro_sns01) : audit et usage dans 2-dossiers/motion-collage.md.
  mkdir -p "$SK" "$H/ext/video3"; V="$H/ext/video3"
  for r in lemomo-ai/lemo-opuscar Vincentwei1021/mg-styles-15 JohnHeibel/ClaudeAnimationBase yihui-dev/awesome-opus5-5-videos athemeroy/awesome-claude-5-5-videos; do
    d="$V/${r#*/}"; [ -d "$d" ] || git clone -q --depth 1 "https://github.com/$r.git" "$d" || echo "  échec du clonage : $r"
  done
  # lemo-opuscar : 99 styles (STYLE.md) + méthode de réalisation (DIRECTOR.md). Docs CC BY-NC 4.0 avec permission de les suivre pour nos
  # propres films, commerciaux compris ; ne jamais les copier dans ce dépôt public. Code MIT. Clawd (personnage d'Anthropic) exclu.
  [ -e "$HOME/lemo-opuscar" ] || ln -s "$V/lemo-opuscar" "$HOME/lemo-opuscar"   # dossier par défaut de la compétence
  [ -e "$SK/lemo-opuscar" ] || cp -r "$V/lemo-opuscar/plugin/skills/lemo-opuscar" "$SK/lemo-opuscar"
  [ -d "$V/lemo-opuscar/node_modules/three" ] || (cd "$V/lemo-opuscar" && npm install --no-audit --no-fund --loglevel=error >/dev/null)
  # mg-styles-15 (MIT) : 15 prompts de style + grille de notation ; petite compétence d'accès écrite par nous.
  if [ ! -e "$SK/mg-styles" ]; then mkdir -p "$SK/mg-styles"; cat > "$SK/mg-styles/SKILL.md" <<EOF
---
name: mg-styles
description: Reference prompts for 15 motion-graphics styles (flat vector, line art, isometric, 3D render, cel boil, collage, liquid, morph, Bauhaus, synthwave, aurora glass, paperclip, pixel, HUD) and a jury rubric to score and improve a finished film. Use to define the signature features of a style before building, and to review a render (independent jury pass, then a fix pass).
---
# mg-styles (Vincentwei1021/mg-styles-15, MIT)
- Style prompts: $V/mg-styles-15/prompts/<nn-style>.md. Read "Signature features" and "How to work"; keep PitUp rules (charte, 9:16, French copy) over the prompt's defaults.
- Jury rubric: $V/mg-styles-15/rubric.md. Step 1 = review a render as an outside jury (contact sheet every 0.5 s, scores 1-10, ranked fixes). Step 2 = apply the fixes.
- Demo sources (window.renderAt(t) pages): $V/mg-styles-15/demos/.
EOF
  fi
}

contenu() {
  # Studio de contenu (4 déc.) : audit dans 2-dossiers/studio-contenu.md ; chef d'orchestre = compétence pitup-studio.
  mkdir -p "$SK" "$H/ext/contenu"; C="$H/ext/contenu"
  for r in vyralcontent/content-skills yaxeen/storytelling-skills Ootto-AI/claude-virality-skill marcosmodly/marketing-skill Nocyl/instagram-agent-skills rediumvex/viral-hooks-skill; do
    d="$C/$(echo "$r" | tr / _)"; [ -d "$d" ] || git clone -q --depth 1 "https://github.com/$r.git" "$d" || echo "  échec du clonage : $r"
  done
  for s in "$C"/vyralcontent_content-skills/skills/*/; do n=$(basename "$s"); [ -e "$SK/$n" ] || cp -r "$s" "$SK/$n"; done
  for n in storytelling-hooks retention-audit wireframe-writer wireframe-reviewer carousel-narratives; do
    [ -e "$SK/$n" ] || cp -r "$C/yaxeen_storytelling-skills/skills/$n" "$SK/$n"; done
  [ -e "$SK/virality" ] || cp -r "$C/Ootto-AI_claude-virality-skill/virality" "$SK/virality"
  # Même nom que viral-hooks (vyral) : renommé pour que les deux restent appelables.
  [ -e "$SK/hook-formulas" ] || { mkdir -p "$SK/hook-formulas"; cp -r "$C"/rediumvex_viral-hooks-skill/* "$SK/hook-formulas/"; sed -i "0,/^name:.*/s//name: hook-formulas/" "$SK/hook-formulas/SKILL.md"; }
  # Pas de short-form-video (doublon avec iart, rendu et publication automatiques), ni publish-pipeline, full-pipeline, e-mails, montage, SEO.
  for n in ad-copy-generator competitor-research content-repurposer visual-brief-generator content-calendar; do
    [ -e "$SK/$n" ] || cp -r "$C/marcosmodly_marketing-skill/skills/$n" "$SK/$n"; done
  # Nocyl : scripts locaux sans réseau ; lancer avec python -I depuis le dossier de la compétence.
  for n in ig-reel ig-caption ig-viral ig-human ig-audit ig-plan ig-carousel; do
    [ -e "$SK/$n" ] || cp -r "$C/Nocyl_instagram-agent-skills/skills/$n" "$SK/$n"; done
}

case "${1:-etat}" in
  etat) etat ;; skills) skills ;; voix) voix ;; son) son ;; sondesign) sondesign ;; video) video ;; video2) video2 ;; video3) video3 ;; contenu) contenu ;;
  tout) skills; voix; son; sondesign; video; video2; video3; contenu; etat ;;
  *) echo "usage : installer.sh etat|skills|voix|son|sondesign|video|video2|contenu|tout"; exit 2 ;;
esac
