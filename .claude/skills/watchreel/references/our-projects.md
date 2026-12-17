# watchreel in our projects

The owner writes in French: answer in French, in plain words. Say what the video
shows and what to do with it. Do not paste the report.

## Where it runs

| Place | Works | Limits |
|---|---|---|
| Owner's PC (Claude Code, Windows) | Everything: Instagram, TikTok, YouTube, OCR | Instagram and TikTok often need a login. Export a `cookies.txt` from the browser (extension "Get cookies.txt LOCALLY") and pass `--cookies`. Never look for a cookies file on disk |
| Cloud session (this container) | Local files, frames, speech, reel facts | Instagram returns a login page. YouTube and TikTok hosts are not allowed. OCR models (modelscope.cn) are blocked: read the frames yourself |

In the cloud, the fallback for a reel link is vidIQ `vidiq_watch_shortform_content`
(10 credits per reel; ask the owner first). Or ask the owner to send the video file.

Install on the PC (PowerShell, any folder):

```powershell
winget install ffmpeg
pip install uv
uv tool install --python 3.12 watchreel==0.8.1
watchreel doctor
```

Then in Claude Code: `/plugin marketplace add chevgan/watchreel` and
`/plugin install watchreel@watchreel` (adds the MCP server). The skill is already in this repository.

## PitUp: art direction and marketing

- Use `--mode reel`. Break down competitors' reels and the owner's own reels: hook
  in the first 2 seconds, cuts, pace, captions, call to action, loop.
- Write the lessons into `pitup/MARKETING-ET-MOTION.md`, one numbered section per reel,
  with the reel id, as the existing sections do.
- To remake a reel's style for PitUp, pass the report to the `video-to-superprompt`,
  `seedance-video` or `html-reel` skills. Copy the method, never the footage, music or text.
- For the owner's own published reels, compare the report with real results (views,
  messages, orders). Views are not orders.
- Batch mode (`--batch 10`) on a competitor's profile shows what their best videos share.

## Forge (polytech/): metallurgy courses

- Course videos (YouTube lectures, lab demos): run with `--ocr` on the PC (slides,
  formulas). In the cloud, read the key frames.
- The transcript goes into Forge through "Mes cours" → "Ou coller du texte".
  The Demander search and the flash cards then work on it.
- A new lesson in `polytech/js/content.js` built from a video must cite the video
  (title, author, time) and be checked against the course: the transcript can mishear
  numbers and units.

## Football Intel

- Little use. Video adds nothing the model can measure: line-ups and late news are
  already in the closing price (D117).
- Use it only to read a video the owner sends (press conference, tipster reel) and
  say what it claims. A tipster's claim is not evidence: check it against
  `docs/RESULTS.md` before anyone bets on it.
