# Dossier : l'atelier vidéo et motion design (3 déc.)

Il a envoyé 7 dépôts le 3 déc. : `blender/blender`, `mrdoob/three.js`, `remotion-dev/remotion`, `greensock/GSAP`,
`haidrrrry/claude-remotion-skill`, `iart-ai/motion-design-skills`, `heygen-com/hyperframes`.
Même méthode que l'atelier son : audit, rien de supprimé ni remplacé, installation de ce qui manque, test réel de chaque outil.
Remise en place : `bash pitup/memoire/3-atelier/installer.sh video` (clones dans `/home/user/ext/video`, Blender dans `/home/user/ext/blender`).

## Audit (3 déc.)

| Dépôt | Ce que c'est | Licence | État avant | Décision et test |
|---|---|---|---|---|
| `heygen-com/hyperframes` | notre moteur de rendu (HTML + GSAP vers MP4) et ses compétences | Apache-2.0 | utilisé depuis novembre, CLI épinglée en **0.8.181** ; compétences `hyperframes` et `hyperframes-cli` identiques au dépôt | **reste le moteur par défaut**. Ajout des 5 compétences internes du dépôt : `motion-doctrine`, `cut-the-curve`, `seam-craft`, `captions-overlay`, `oversized-cursor`. Pas `changelog-video` (polices TT Norms Pro sous licence, musique maison). CLI 0.10.10 : voir « Test HyperFrames » plus bas |
| `greensock/GSAP` | la bibliothèque d'animation qu'utilise HyperFrames | licence standard « no charge » (gsap.com/standard-license) | 3.14.2 dans `pitup/shared-assets/gsap.min.js` ; le dépôt ne contient que les fichiers compilés | rien à installer. Dernière version 3.15.1 : on garde 3.14.2 tant qu'une vidéo n'a pas été testée avec. Tous les plugins sont gratuits (SplitText, MorphSVG, DrawSVG…) : utiles pour le texte mot par mot et le logo qui se dessine |
| `mrdoob/three.js` | 3D dans le navigateur (WebGL) | MIT | 0.170.0 dans `/home/user/ext/npm/node_modules/three`, utilisé pour la Motion 3D v1 | rien à changer (dernière version 0.187.0). Garder une version exacte par projet |
| `blender/blender` | logiciel 3D complet (modèles, lumières, matières, rendu photoréaliste) | GPL (le programme) | absent | **installé** : binaire officiel 5.2.5 LTS, somme SHA-256 vérifiée, 1,2 Go, sans compiler les sources. Test d'une image 540×960 : **Cycles (processeur) 5 s**, Eevee 32 s (rendu logiciel Mesa, il a fallu installer `libegl1`). Les deux images sont sorties |
| `remotion-dev/remotion` | vidéo écrite en React, rendue image par image | **Remotion License** : gratuit pour un particulier, une entreprise de 3 salariés au plus ou une association ; au-delà, licence entreprise payante | absent (mais `video-shotcraft` montre ses exemples en Remotion) | **pas installé globalement**. Test 4.0.548 dans le brouillon : 45 images 1080×1920 en 19 s avec le Chromium déjà présent. **Décision du 3 déc. : PitUp a une dizaine de salariés, donc licence entreprise payante ; on ne rend pas avec Remotion** sans un nouvel accord du fondateur |
| `haidrrrry/claude-remotion-skill` | compétence `remotion-motion-graphics` : règles de motion (pas d'interpolation linéaire, entrées en décalé, 5 couches par scène, grain, vérification image par image) | MIT | absent | **installée**, avec une description réduite aux projets Remotion (l'originale se déclenchait pour « chaque vidéo » et aurait pris la main sur HyperFrames). Son script `gen-sfx.mjs` synthétise des bruitages : non utilisé, le son passe par `pitup-son` |
| `iart-ai/motion-design-skills` | 9 compétences de métier, indépendantes de l'outil | MIT | absent | **8 installées** : `motion-art-direction`, `animation-principles`, `shot-composition`, `color-motion`, `beat-sync-editing`, `logo-animation`, `motion-background`, `remotion-video`. Pas `after-effects` (pas d'After Effects ici). Ses 3 scripts (`contact-sheet.sh`, `probe-mp4.sh`, `seek-shot.sh`) lus : aucun accès réseau |

Contrôle de sécurité : tous les scripts installés ont été lus avant usage ; seul `motion-doctrine/scripts/seam-gate.mjs` lance un serveur d'aperçu local (`localhost`), rien vers l'extérieur.

## Conflits trouvés et décision

1. **« Les éléments au repos respirent »** (`remotion-motion-graphics`) contre **« pas de petit mouvement au repos »** (`motion-doctrine`). Pour HyperFrames, `motion-doctrine` l'emporte (elle le dit elle-même). À trancher par lui si une vidéo montre la différence.
2. **Qui décide en premier** : `motion-doctrine` se dit « à charger d'abord ». Ordre retenu : la charte et ses règles (`1-essentiel/`), puis `motion-art-direction`, puis `motion-doctrine` et les techniques.
3. **Trois compétences Remotion** (`remotion-video`, `remotion-motion-graphics`, `video-shotcraft`) : elles ne servent que si Remotion est retenu. Leurs règles de métier restent lisibles pour HyperFrames.
4. **Bruitages** : les compétences vidéo en proposent (synthèse, banques) ; seule `pitup-son` décide du son.
5. `installer.sh etat` cherchait `gsap-timeline`, `kinetic-typography` et `mockup-device-3d`, venues d'un autre dépôt (`iart-ai/motion-skills`, 11 nov.) qu'aucun module ne réinstalle : contrôle corrigé.

## Architecture

```mermaid
flowchart LR
  B[Brief + charte + règles du fondateur] --> D[motion-art-direction : langage, énergie, retenue]
  D --> C[shot-composition, animation-principles, color-motion]
  C --> E{Moteur}
  E -->|par défaut| H[HyperFrames : HTML + GSAP 3.14.2, three.js 0.170]
  E -->|objet 3D réaliste| BL[Blender 5.2.5 : rendu Cycles en images, puis plan dans HyperFrames]
  E -->|seulement si licence OK| R[Remotion 4.0.548]
  H --> T[Transitions : motion-doctrine, cut-the-curve, seam-craft]
  BL --> T
  R --> T
  T --> S[Rythme : beat-sync-editing + son par pitup-son]
  S --> Q[Contrôle image par image + livrer.sh]
```

Blender ne remplace pas HyperFrames : il fabrique un plan (un téléphone, un sac, un colis éclairé comme en vrai) rendu en images, que HyperFrames monte avec le texte, le logo et le son. Pas encore testé : rendu avec fond transparent puis import dans HyperFrames.

## 2e lot : son plan « MotionStudio » (3 déc., le soir)

Il a collé un plan complet (architecture, dépôts, installation Windows, structure de dossiers, prompt maître, ordre de déploiement).
Ce qui en a été fait :

| Élément du plan | Décision | Raison |
|---|---|---|
| `iart-ai/motion-design-skills`, HyperFrames | déjà installés (1er lot) | — |
| `greensock/gsap-skills` (MIT, officiel) | **installé** : 8 compétences `gsap-*` | timelines, plugins (SplitText, Flip, MotionPath), performances |
| `manuvegax/motionsmith` (MIT, 5 nov.) | **installé** par son installateur (`install.py --claude`, vérifié avec `--check`) | code lu : outils locaux, aucun appel réseau dans le module principal. Test : recette `promo-sequence` rendue (8 s, 1080×1920, 60 i/s) et images regardées ; tests JS 5/5 et tests Python 30/30 passent (avec `/home/user/sonvenv/bin/python -I`, après ajout d'OpenCV pour `watch_reference.py`). Il faut `MOTION_NODE_MODULES=/opt/node-tools/node_modules` pour qu'il trouve Playwright. Son compagnon `motion-architect` n'est pas utilisé (API Gemini, téléchargement de vidéos) |
| `remotion-dev/skills` (14 compétences) | **pas installé** | Remotion attend la réponse sur la licence ; sa compétence `remotion-license` ne contient que 3 liens |
| `kevinbadi/blender-skills` | **pas installé** | aucun fichier de licence (donc aucun droit accordé) et il exige Blender MCP. On pilote Blender directement par script `bpy`, testé. Les textures et HDRI de Poly Haven (CC0) restent utilisables, à vérifier au moment de s'en servir |
| Blender MCP | non | il faut Blender ouvert avec son extension ; inutile ici, le script fait le même travail |
| Rive | non | éditeur graphique et compte ; rien à faire depuis le conteneur. Utile plus tard pour l'appli, pas pour les vidéos |
| Commandes Windows (PowerShell, `npx skills add`) | non appliquées | la session tourne dans un conteneur Linux ; l'équivalent est dans `installer.sh video`. Copie des dossiers plutôt que le sélecteur `npx skills add` (le dépôt HyperFrames avertit qu'un `--all` mal placé efface des dossiers) |
| Dossier `MotionStudio/` et un 2e `CLAUDE.md` | non | le dépôt est public (pas d'audio ni de vidéo dedans) et `CLAUDE.md` existe déjà. Correspondance : références → `2-dossiers/`, marque → `pitup/charte/`, composants → `pitup/tools/` et `pitup/shared-assets/`, médias lourds → brouillon ou `/home/user/ext` |
| Prompt maître | **repris** dans la compétence `pitup-motion` (`.claude/skills/pitup-motion/SKILL.md`) | adapté : ses règles et la charte passent avant, outils réellement présents seulement, 6 phases avec les commandes |

Nouveau conflit : les recettes Motionsmith font « respirer » le plan tenu ; `motion-doctrine` l'interdit. Même décision que le point 1 ci-dessus.

## Test HyperFrames 0.10.10 (3 déc.)

Projet : Motion 3D v1 (749 images, WebGL), copié dans le brouillon, rendu avec 0.10.10 pour le comparer au rendu livré en 0.8.181.
Résultat (mesuré le 3 déc.) :
- le rendu passe sans erreur ; même format (1080×1920, 30 i/s), 24,97 s au lieu de 24,93 s (une image de plus à la fin) ;
- ressemblance image par image (SSIM) : 0,9989 en moyenne ; l'image la plus différente (n° 415) est identique à l'œil, côte à côte ; écarts de l'ordre de l'arrondi d'encodage ;
- durée : 27 min contre 23,5 min, mais la machine rendait Motionsmith et des tests en même temps : comparaison de vitesse non valable.
Décision : **on garde 0.8.181** pour les projets en cours (aucun gain constaté). Passer à 0.10.10 seulement au début d'un nouveau projet, et vérifier la durée finale.

## 3e lot : 6 dépôts motion (4 déc.)

Clones (lecture seule) dans `/home/user/ext/video2` ; remise en place : `bash pitup/memoire/3-atelier/installer.sh video2`.

| Dépôt (commit) | Ce que c'est | Licence | Décision |
|---|---|---|---|
| `VisualxIntelligence/motion-tools-and-skills` (`e26528d`) | compilation de 163 dépôts : 39 compétences, guides, gabarits, chaque dossier avec sa licence d'origine et un `NOTES.md` | MIT + licences d'origine | **7 installées** : `saas-motion-video` (HyperFrames, méthode en 7 étapes), `product-launch-motion`, `motion-design-principles` (LottieFiles), `hyperframes-motion-reel`, `ffmpeg-skill`, `color-grade` (LUT), `talking-head-b-roll` (pour ses interviews de studio). `video-shotcraft` était déjà là. Le reste en référence (`docs/techniques.md` en premier) |
| `kiselas/every-frame-is-code` (`603357f`) | « motion-kit » : 18 fiches de règles (typo animée, transitions, son calé, contrôle du rendu) | MIT | **installé** sous `motion-kit` |
| `jangles-byte/atelier` (`058576a`) | 7 compétences de design (typo, couleur OKLCH, critique chiffrée, mouvement) | MIT | **5 installées**, renommées `atelier-*` (noms d'origine trop génériques : `motion`, `color`…) : typography-and-layout, motion, critique, color, design-direction. Pas `generative-motion` ni `performance-craft` (art génératif, interfaces web) |
| `Hmzbo/animation-skills` (`42dd41e`) | manim, motion-canvas, three.js, shaders wgpu, Remotion, GSAP | MIT ; Remotion = licence Remotion | **`gsap-motion` installée**. Pas `remotion` (licence entreprise). manim, motion-canvas, wgpu : pas notre besoin, en référence |
| `frankxai/awesome-motion-design-agent-skills` (`eb9767e`) | liste commentée + 5 compétences | CC0 | **`motion-director` installée**. Les 4 autres visent les sites web ou Remotion |
| `iart-ai/motion-skills` (`e8ba1f4`) | index des 19 packs iart (pas de compétence dans ce dépôt) | MIT | rien à installer ici. Packs utiles pour nous, à cloner si besoin : `ad-video-skills`, `ecommerce-video-skills`, `tiktok-video-skills` |

Contrôle de sécurité (lecture, rien exécuté) :
- `saas-motion-video/tools/fal_shots.py` appelle fal.ai (payant) : ne pas le lancer.
- `talking-head-b-roll/scripts/transcribe.mjs` : whisper.cpp local (télécharge le modèle depuis Hugging Face) ou l'API ElevenLabs : **jamais l'option ElevenLabs**.
- `motion-kit/runtime/film.js` charge une carte du monde depuis jsdelivr (seulement pour les scènes de carte).
- Ordre de décision inchangé : charte (`1-essentiel/`), puis `motion-art-direction`, puis les techniques. Les nouvelles compétences sont des règles de métier ; HyperFrames reste le moteur.

### Ajouts du 4 déc. (suite)

- Packs iart (MIT) : `ad-video-skills` (`cc80716`) : `ad-creative-video`, `testimonial-video`, et `launch-video` installée sous `iart-launch-video` (le nom était pris) ; `ecommerce-video-skills` (`a430fbb`) : `promo-video`, `photo-slideshow`, `product-demo-video` ; `tiktok-video-skills` (`88e7152`) : `short-form-video`, `caption-animation`, `countdown-video`, `lower-thirds`. Scripts lus : pas d'appel réseau.
- `remotion-dev/skills` (`10b5cd0`, pas de fichier de licence, compétences officielles de Remotion) : les 14 `remotion-*` installées. **Décision du fondateur (4 déc.) : Remotion utilisé « comme pour un individu »** (licence gratuite). Signalé une fois : la licence Remotion demande une licence entreprise au-delà de 3 salariés. HyperFrames reste le moteur par défaut ; Remotion devient possible quand une compétence ou un effet le justifie.
- `promo-video` parle de prix barrés et de codes promo : **jamais de prix** chez PitUp, n'en garder que le rythme.
