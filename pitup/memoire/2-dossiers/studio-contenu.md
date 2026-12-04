# Studio de contenu (4 déc.)

Demande : installer et auditer 6 dépôts d'écriture et de viralité, puis les organiser en « Content Intelligence Studio » (directeur éditorial, copywriting, accroches, storytelling, viralité, analyse des performances, amélioration continue, production), sans doublons.

Chef d'orchestre : la compétence `pitup-studio` (`.claude/skills/pitup-studio/SKILL.md`). Elle dit quelle compétence ouvrir à chaque étape et rappelle que les règles PitUp passent avant tout conseil générique.
Réinstallation : `bash pitup/memoire/3-atelier/installer.sh contenu` (clones dans `/home/user/ext/contenu`).

## Audit

Les 6 dépôts sont sous licence MIT. Lus avant installation ; aucun script ne contacte le réseau sauf ceux de marcosmodly, non installés.

| Dépôt (commit) | Installé | Laissé de côté, et pourquoi |
|---|---|---|
| vyralcontent/content-skills (349e495) | les 7 `viral-*` : hooks, short-form, short-form-ideas, tiktok-content, instagram-reels, youtube-shorts, captions-and-ctas | rien |
| yaxeen/storytelling-skills (24ef3c1) | storytelling-hooks, retention-audit, wireframe-writer, wireframe-reviewer, carousel-narratives | long-form-youtube, channel-formula, titles-and-thumbnails (YouTube long), email-hooks |
| Ootto-AI/claude-virality-skill (542ed54) | virality | rien |
| rediumvex/viral-hooks-skill (e26b339) | renommé `hook-formulas` (même nom que `viral-hooks`) | rien |
| marcosmodly/marketing-skill (ef655ef) | ad-copy-generator, competitor-research, content-repurposer, visual-brief-generator, content-calendar | short-form-video (doublon avec iart, rendu et publication automatiques), publish-pipeline et full-pipeline (publient seuls), e-mails, montage, SEO, community-post |
| Nocyl/instagram-agent-skills (d03c56b) | ig-reel, ig-caption, ig-viral, ig-human, ig-audit, ig-plan, ig-carousel | ig-dm, ig-reply, ig-comment, ig-story, ig-profile, ig-repurpose (gestion de compte, pas création) |

Déjà présentes dans le dépôt et gardées comme référence PitUp : `pitup-content-engine`, `conversion-copywriting-engine`, `viral-psychology-strategist`.

## Premier essai : l'accroche de la Motion Pro

`ig-reel/hookscore.py` sur notre script : « À Lubumbashi, tout ce que tu cherches… » = 36/100, verdict faible, point le plus faible : l'enjeu (on ne dit pas ce que le spectateur perd ou gagne). Les autres phrases autour de 30, faibles en précision.
Limite : c'est une grille de mots pensée pour l'anglais, pas une mesure de rétention. Elle sert à comparer deux versions d'une accroche, pas à prédire une vue.

## Ce qui reste à faire

- Obtenir ses statistiques réelles (durée moyenne, complétion, rétention seconde par seconde, partages, enregistrements, commandes) pour chaque vidéo publiée, et les ranger dans `2-dossiers/statistiques.md`. Sans elles, l'amélioration continue reste une hypothèse.
- Prochaine vidéo : écrire 5 accroches avec `viral-hooks`, `hook-formulas` et `storytelling-hooks`, les noter, et lui en proposer 2.
