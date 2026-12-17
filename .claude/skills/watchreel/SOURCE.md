Source: https://github.com/chevgan/watchreel (skills/watchreel), MIT, commit 06154275, copied 2026-12-17.
CLI: watchreel 0.8.1 from PyPI (`uv tool install --python 3.12 watchreel==0.8.1`).

Audit (2026-12-17): no hooks, no API keys, no telemetry (it sets ORT_DISABLE_TELEMETRY=1).
Network: yt-dlp for the video, Hugging Face for the speech models (about 2 GB on first
use), modelscope.cn for the OCR models (13 MB). Cookies are used only when the user
passes a cookies file. Tested in the cloud on a generated reel: frames, audio labels
and the "no speech" check work. OCR failed there because modelscope.cn is blocked.

Not installed, same job:
- bradautomates/claude-video (MIT): its best mode needs a Gemini, Groq or OpenAI key,
  and it adds a SessionStart hook.
- mfrashad/video-analyze (MIT): shell scripts; watchreel does more (honest speech
  labels, reel facts, MCP server).
- criscatalyst/video-breakdown-skill: the repository does not exist or is private.

Our change: one line in SKILL.md that points to references/our-projects.md.
