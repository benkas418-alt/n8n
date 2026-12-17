# Outils de viralité, d'accroches, de notation et de visionnage (17 déc.)

Réinstallation des skills dans une nouvelle session : `bash pitup/memoire/3-atelier/installer.sh contenu` (écriture et viralité) et `bash pitup/memoire/3-atelier/installer.sh skills` (dont `watch`).
Ordre d'emploi : skill `pitup-studio`.

## Écrire et noter les accroches et les scripts
| Dépôt | Skills |
|---|---|
| github.com/vyralcontent/content-skills | viral-hooks, viral-short-form, viral-short-form-ideas, viral-tiktok-content, viral-instagram-reels, viral-youtube-shorts, viral-captions-and-ctas |
| github.com/yaxeen/storytelling-skills | storytelling-hooks, retention-audit, wireframe-writer, wireframe-reviewer, carousel-narratives |
| github.com/Ootto-AI/claude-virality-skill | virality (grille d'accroche en 8 points) |
| github.com/rediumvex/viral-hooks-skill | hook-formulas |
| github.com/marcosmodly/marketing-skill | competitor-research, content-repurposer, content-calendar, ad-copy-generator, visual-brief-generator |
| dépôt PitUp | pitup-studio, pitup-content-engine, conversion-copywriting-engine, viral-psychology-strategist |

## Gérer un compte (planning, légendes, analyse)
| github.com/Nocyl/instagram-agent-skills | ig-reel, ig-caption, ig-viral, ig-human, ig-audit, ig-plan, ig-carousel. Ne publient jamais. `hookscore.py` ne lit que l'anglais. |

## Regarder une vidéo à partir d'un lien
- `watch` (github.com/bradautomates/claude-video) : yt-dlp + images + transcription. Gratuit en local.
- vidIQ `vidiq_watch_shortform_content` : lien Instagram ou TikTok, résumé plan par plan (connecteur, crédits vidIQ).
- À la main, gratuit : `yt-dlp` (lien → mp4), `ffmpeg` (images), `python3 -I pitup/tools/tr_dir.py` (transcription whisper).
- Lien Instagram « share » : le résoudre d'abord avec `curl -sIL` pour avoir l'adresse /reel/.

## Mesurer, et ce qui est payant
- Grille gratuite : OpenMontage (github.com/calesthio/OpenMontage, AGPL : ne jamais copier son code dans le dépôt), contrôles short-form.
- Higgsfield Virality Predictor : plan Basic payant, 16 s max. Non approuvé.
- Seule vraie preuve : les statistiques TikTok (durée moyenne, complétion, partages) dans `2-dossiers/performances-tiktok.md`.
