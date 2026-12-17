#!/usr/bin/env bash
# Reinstalls the whole PitUp video and motion workshop in a fresh cloud container (tested 17 Dec. 2026).
# usage (from the n8n repository root): bash pitup/tools/atelier_cloud.sh
# What it installs, outside the repository (lost when the container is reset):
#   - the PitUp installer from branch claude/pitup-video-direction-jpjm8l (installer.sh tout):
#     ~180 skills in ~/.claude/skills (HyperFrames, GSAP, motionsmith, motion-doctrine, earshot, sound,
#     sound-effects, free-audio, remotion, mg-styles, lemo-opuscar, virality, ig-*...), VoxCPM2 voice cloning,
#     faster-whisper, earshot, the sound-design venv;
#   - Blender 5.2.5 LTS as the official bpy module from PyPI (download.blender.org is blocked here);
#     run Blender scripts with /home/user/ext/bpyvenv/bin/python script.py (Cycles CPU works, Eevee needs EGL);
#   - OpenMontage (AGPL-3.0: use it as a tool, never copy its code into this public repository).
# About 20 GB of disk. No key, no payment.
set -u
S=${TMPDIR:-/tmp}/pitup-atelier; H=/home/user
git fetch -q origin claude/pitup-video-direction-jpjm8l
if [ -d "$S" ]; then git -C "$S" checkout -q --detach FETCH_HEAD; else git worktree add -f --detach "$S" FETCH_HEAD -q; fi
(cd "$S" && bash pitup/memoire/3-atelier/installer.sh tout)
# The founder's own skills live in that branch's .claude/skills: pitup-studio (orchestrator: which skill at which
# step), pitup-motion (image chain), pitup-son (sound chain), pitup-apprentissage (memory). Load pitup-studio first.
for n in pitup-studio pitup-motion pitup-son pitup-apprentissage pitup-content-engine conversion-copywriting-engine viral-psychology-strategist; do
  [ -d "$S/.claude/skills/$n" ] && rm -rf "$HOME/.claude/skills/$n" && cp -r "$S/.claude/skills/$n" "$HOME/.claude/skills/"
done
[ -x "$H/ext/bpyvenv/bin/python" ] || { python3 -m venv "$H/ext/bpyvenv" && "$H/ext/bpyvenv/bin/pip" install -q bpy==5.2.5; }
"$H/ext/bpyvenv/bin/python" -c "import bpy; print('Blender', bpy.app.version_string)"
if [ ! -d "$H/ext/OpenMontage/.venv" ]; then
  mkdir -p "$H/ext" && { [ -d "$H/ext/OpenMontage" ] || git clone -q --depth 1 https://github.com/OpenMontageInc/OpenMontage.git "$H/ext/OpenMontage"; }
  (cd "$H/ext/OpenMontage" && env -u VIRTUAL_ENV make setup >/dev/null 2>&1) && echo "OpenMontage ok" || echo "OpenMontage: setup failed"
fi
# 17 Dec.: video-use (MIT; transcription with local faster-whisper, never ElevenLabs) and brag-slim (MIT, launch videos).
SK=$HOME/.claude/skills
if [ ! -d "$H/ext/video-use" ]; then git clone -q --depth 1 https://github.com/browser-use/video-use.git "$H/ext/video-use"; fi
[ -d "$SK/video-use" ] || { mkdir -p "$SK/video-use" && cp "$H/ext/video-use/SKILL.md" "$SK/video-use/" &&
  printf '\n## PitUp\nNever ElevenLabs: transcribe word by word with /home/user/fw (faster-whisper). Tools in /home/user/ext/video-use.\n' >> "$SK/video-use/SKILL.md"; }
if [ ! -d "$SK/brag-slim" ]; then
  git clone -q --depth 1 https://github.com/latent-spaces/brag.git "$H/ext/brag" && cp -r "$H/ext/brag/skills/brag-slim" "$SK/"
fi
# Blender method skills (arjun988/blender-skills, MIT), the film subset only, renamed blender-<name>.
if [ ! -d "$SK/blender-realistic-style" ]; then
  git clone -q --depth 1 https://github.com/arjun988/blender-skills.git "$H/ext/blender-skills" && for s in blender-director realistic-style lighting rendering lookdev materials texture-workflow set-dressing environment-artist scene-assembly camera-cinematography compositing vegetation-artist archviz procedural-modeling geometry-nodes prop-artist vehicle-artist qa-review animation vfx-fx uv-workflow; do
    d="$SK/blender-${s#blender-}"; cp -r "$H/ext/blender-skills/.claude/skills/$s" "$d" && sed -i "0,/^name: .*/s//name: $(basename "$d")/" "$d/SKILL.md"; done
fi
exit 0
