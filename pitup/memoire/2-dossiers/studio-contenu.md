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
**Corrigé le 4 déc. : cette note ne vaut rien en français.** `hookscore.py` compte des mots anglais (listes `STAKES`, etc.) et son découpage `[A-Za-z…]` ignore les lettres accentuées. Toutes les accroches françaises tombent entre 23 et 39. Ne plus l'utiliser pour PitUp. Juger avec la grille de `viral-hooks` (nom concret, bénéfice visible, sens compris avant 3 s, image lisible sans le son) et les leviers de `storytelling-hooks`.

## Ce qui reste à faire

- Obtenir ses statistiques réelles (durée moyenne, complétion, rétention seconde par seconde, partages, enregistrements, commandes) pour chaque vidéo publiée, et les ranger dans `2-dossiers/statistiques.md`. Sans elles, l'amélioration continue reste une hypothèse.
- Prochaine vidéo : écrire 5 accroches avec `viral-hooks`, `hook-formulas` et `storytelling-hooks`, les noter, et lui en proposer 2.

## Accroches proposées pour la Motion Pro (4 déc.)

Actuelle : « À Lubumbashi, tout ce que tu cherches, tu le trouves dans une boutique d'ici. » Défaut : on ne sait pas quel problème elle règle ; elle ressemble à une phrase de présentation.
Proposées (environ 23 syllabes, pour tenir dans les 4,5 s de la phrase actuelle et enchaîner sur « des chaussures, des maillots… ») :
- A, conflit : « Pas besoin de commander à Dubaï. Ce que tu cherches est déjà à Lubumbashi. » Image : « Dubaï » s'écrit, se barre, « Lubumbashi » prend sa place dans le cadre bleu.
- B, situation vécue : « Tu as fait tout le marché sans trouver ta paire. Elle était dans une boutique d'ici. » Image : la chaussure arrive en grand sur « ta paire ».
Écartées : « Les boutiques de Lubumbashi viennent chez toi » (redit la livraison sans nouveauté) ; les formules avec « +100 boutiques » (chiffre réservé aux vendeurs) ; les questions (« question artificielle » interdite).
Choix : « Fais les deux » (4 déc.).
- Voix : `scratchpad/audio/s10/` (VoxCPM, même référence et même style que v9). A = `a_2` (195 Hz, 4,5 s, « l u b o m b a ʃ i », texte écrit « Doubaï » ; `a_0` mangeait le « à », `a_1` disait « le-bombash »). B = `b_0` (204 Hz, 3,8 s, « tʃa fe » pour « Tu as fait », naturel). Lignes suivantes décalées pour garder le même silence (0,55 s). `voice_a.json`, `voice_b.json`.
- Montage : `HOOK=A|B` dans `build_pro2.py` (projets `pitup-pro2-a` et `-b`). A : « Dubaï » se barre et reste barré pendant « ce que tu cherches est déjà à », puis « Lubumbashi » dans le cadre bleu avec 5 logos de vraies boutiques. B : la chaussure arrive sur « ta paire » et reste pour « des chaussures ».
- Défaut trouvé à l'aperçu : le haut d'un « d » dépassait sous son masque avant d'être dit. Les mots attendent maintenant à 140 % sous leur ligne (au lieu de 115 %).
- Livrées le 4 déc. : `PitUp-Motion-Pro-v4-A-Dubai.mp4` (25,5 s, −14,9 LUFS, crête −1,5 dB) et `PitUp-Motion-Pro-v4-B-Marche.mp4` (24,8 s, −14,9 LUFS, crête −1,9 dB), charte 0 erreur ; 9 images de chaque fichier vérifiées.
- Piège B : mixage à −2,0 dBFS, mais l'AAC remontait la crête à 0,0 dB (livraison bloquée). Corrigé : +0,9 dB puis limiteur suréchantillonné à −4 dB (`volume=0.9dB,aresample=192000,alimiter=limit=-4dB:attack=1:release=60:level=false,aresample=48000`), dynamique 10,6 → 10,2 dB. À refaire si une livraison bute sur la crête.
- Suite : publier A et B, comparer la rétention des 3 premières secondes et le taux de complétion, ranger les chiffres dans `2-dossiers/statistiques.md`.

## Accroche C (4 déc.) : Chine, Dubaï, Tanzanie

Retour : « au lieu de commander à Dubaï seulement, parle aussi de Chine, de Tanzanie et tout. »
- Texte : « Pas besoin de commander en Chine, à Doubaï ou en Tanzanie. Ce que tu cherches est déjà à Lubumbashi. » (« Doubaï » écrit pour la voix.)
- 4 prises (`audio/s11/`) : `c_1` gardée (211 Hz, 6,4 s, « d u b aɪ », « t ɑ̃ z a n i », « l u b u m b a ʃ i ») ; `c_0` disait « Douba-ou », `c_2` « ou besoin », `c_3` « Dabai… le Bombachi ».
- Montage `HOOK=C` (projet `pitup-pro2-c`) : 4 lignes, chaque pays barré juste après être dit ; « Ce que tu cherches est déjà à Lubumbashi » dessous, puis les logos. Vidéo 27,3 s.
- Crête AAC à +0,4 dB sur le premier mixage : même correction que B (+0,9 dB, limiteur −4 dB) → −2,1 dB, −14,9 LUFS, dynamique 10,2 dB. Corriger la crête AVANT le rendu : encoder le mix en AAC et mesurer.
- Livrée le 4 déc. : `PitUp-Motion-Pro-v5-Chine-Dubai-Tanzanie.mp4`, 27,3 s, −14,9 LUFS, crête −2,1 dB, charte 0 erreur ; 9 images du fichier vérifiées.

## v6 (4 déc.) : le pont

Retour : « Il manque un pont » entre l'accroche et « Aujourd'hui, ces boutiques… ».
- Phrase ajoutée après la liste : « Tout ça, tu le trouves dans les boutiques d'ici. » (« boutiques » dans le cadre bleu, « d'ici » en italique bleu), logos des 5 boutiques sur « boutiques » (retirés de l'accroche).
- Voix `audio/s12/p_3.wav` (193 Hz, « t u s a … b u t i k d i s i ») ; `p_2` disait « Dou ça », `p_0` mangeait « Tout ça ».
- Fabrication : la phrase pont est la ligne 6 de `voice_cp.json` (ajoutée à la fin pour ne pas décaler les numéros des lignes) ; `build_pro2.py` la détecte (`BR`). Vidéo 30,5 s.
- Crête AAC : +1,5 dB puis limiteur −4 dB → −14,6 LUFS, crête −3,3 dB, dynamique 11 dB.
- Livrée le 4 déc. : `PitUp-Motion-Pro-v6-pont.mp4`, 30,4 s, −14,6 LUFS, crête −3,3 dB, charte 0 erreur ; 9 images du fichier vérifiées.

## v7 (4 déc.) : musique plus présente

Retour : « La musique en fond ne s'écoute pas très bien. Ça donne une certaine morosité. »
- Mesure v6 (pleine bande, voix moins musique) : 19 à 30 dB. v7 : environ 11 à 15 dB (`MM_DEPTH=-12`, `MM_RIDEMAX=10`, `MM_LAST_DB=-4`, `OUTRO_DB=9.5`), soit une musique environ 12 dB plus forte.
- `motion_mix.py` : deux réglages ajoutés, `MM_RIDEMAX` (remontée maximale d'un passage calme de la musique, 6 dB par défaut) et `MM_LAST_DB` (creux de plus sous la dernière phrase).
- À −10, « Télécharge » semblait se perdre ; contrôle phrase seule : même transcription dans le mixage et dans la voix seule. Le doute venait de whisper sur le fichier entier.
- Son final : +2,3 dB puis limiteur −4 dB → −15,0 LUFS, crête AAC −2,8 dB, dynamique 11,3 dB.
- Livrée le 4 déc. : `PitUp-Motion-Pro-v7-musique.mp4`, 30,4 s, −15,0 LUFS (limite basse de la charte : viser −14,6 la prochaine fois), crête −2,8 dB, charte 0 erreur.
- **Validée le 4 déc. : « C'est bon. »** v7 = version retenue.
