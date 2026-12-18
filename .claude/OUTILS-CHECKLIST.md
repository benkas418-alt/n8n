# Checklist des outils du dépôt (19 décembre 2026)

Ce qui est installé, à quoi ça sert, et ce qui peut encore aider. À relire avant de chercher un nouvel outil.

## 1. Football Intel

| Outil | Où | État |
|---|---|---|
| Site (pages, tickets, scénarios du week-end) | `football-intel/src/footintel/api/static/`, `web/` | En service, mis en ligne sur Vercel |
| Calcul du matin (données, modèles, tickets, e-mail) | `.github/workflows/util-football-intel-daily.yml` | Lancé chaque jour par Supabase (D79) |
| Essais sans e-mail sur une copie de la base | workflow `model-check` (études `*_check`) | En service |
| Contrôle de restauration de la sauvegarde | workflow `restore-check` | En service |
| Tests sur le passé (33 scripts) | `football-intel/scripts/*_check.py`, `*_experiment.py` | Rejouables ; chacun a sa décision dans `docs/DECISIONS.md` |
| Relevé betPawa (coller une page) | page privée « Relevé betPawa » | En service ; plus il y a de cotes, mieux les tickets sont estimés |
| Lecture du jour | Gemini (clé gratuite) | En service depuis le 12/12 |

## 2. PitUp (`pitup/tools/`, 45 scripts)

| Famille | Scripts | Usage |
|---|---|---|
| Captures de l'appli et du site | appshot, cartshot, loginshot, chicshot, glbshot, mapzoom, ttgrab | Images d'écran pour les vidéos |
| Voix | tts_edge, tts_edge_words (Rémy, Vivienne), vox_design, vox_clone* (voix de l'égérie) | Jamais ElevenLabs (MEMORY.md) |
| Rythme et musique | beats_* (11 styles), music, mix_duck | Musique calée sur le montage |
| Montage | cut_v5, cut_v6, build_quoi*, build_tuto, tuto_master, build_voix2 | Assemblage des vidéos |
| Images | lama_clip, lama_wm (retouche), upscale, chicimg, cardlogo, shoplogo | Produits et logos |
| Contrôles | ear (voix réaliste ?), av, jserr, sheet, sheet_all | Vérifier avant d'envoyer |
| Instagram | 13 commandes `/ig-*`, voix dans `pitup/instagram/voice.md` | Il manque le compte et 3 vrais posts |

## 3. Compétences de Claude (`.claude/skills/`, 160)

Rangées par thème dans `.claude/CLAUDE.md`. Les plus utilisées ici : impeccable et ui-ux-pro-max (design du site), prediction-modeling et statistical-analyst (tests), football-data-sources, decision-council, ig-*, seedance-video, video-processing-editing.

## 4. Connecteurs disponibles dans les sessions

Supabase, Vercel, Gmail, Google Agenda et Drive, recherche web, vidIQ (vidéos courtes), Higgsfield, Canva, Descript, HyperFrames, apify. ElevenLabs est connecté mais interdit pour les voix PitUp.

## 5. Ce qui peut encore aider, par ordre d'intérêt

1. **Un fichier DESIGN.md pour le site Football Intel** (format lu par impeccable et les outils de design) : couleurs, polices, tailles, règles. Chaque nouvelle page resterait cohérente. Rien à installer.
2. **Plus de cotes betPawa relevées** (page « Relevé betPawa ») et des captures du bonus gagnant pour 3 à 8 sélections : c'est ce qui rend les tickets moins approximatifs.
3. **Le même DESIGN.md pour PitUp**, quand l'appli sera dans un dépôt.
4. **Google Stitch** (stitch-skills, Apache-2.0) : dessine des écrans à partir d'une description. Demande une clé Stitch et son serveur ; à essayer seulement pour un nouvel écran PitUp.
5. **awesome-design-md** (MIT) : 134 DESIGN.md de grandes marques. Utile comme exemple de format, pas pour copier l'allure d'une marque.

## 6. Vus et écartés le 19/12 (vidéos du propriétaire)

| Outil | Pourquoi pas |
|---|---|
| homelab-diagram | Schémas de réseau domestique : rien à voir avec nos projets |
| Ladybird | Navigateur web |
| Blender Skills | 3D avec Blender : pas de besoin |
| Cursor Plugins | Pour l'éditeur Cursor, pas pour Claude Code |
| ffmpeg-skill (66 Mo) | Déjà couvert par video-processing-editing et les scripts PitUp |
| MiniMind | Entraîner un petit modèle de langue : pas utile pour les pronostics |
| ARTEX | Déjà refusé (outil d'attaque informatique, D-table de CLAUDE.md) |
| Orca | Application de bureau qui fait tourner plusieurs agents : demande l'ordinateur du propriétaire allumé |
