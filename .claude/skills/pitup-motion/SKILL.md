---
name: pitup-motion
description: Chaîne de production motion design PitUp (publicités, films de marque, séquences cinématiques, 3D, typographie animée, animations d'interface). À charger avant toute vidéo ou animation PitUp, avant d'analyser une vidéo de référence du fondateur, et avant de choisir entre HyperFrames, Motionsmith, GSAP, three.js, Blender ou Remotion. Dit qui décide en premier, quel outil fait quoi, les 6 phases obligatoires et ce qui bloque une livraison.
---

# Motion design PitUp

Cette compétence n'ajoute pas d'outil : elle range ceux qui sont installés (`installer.sh video`) et fixe la méthode.
Tu travailles comme directeur artistique, motion designer et développeur. Générer du code n'est pas faire de la qualité :
une vidéo n'est finie que quand elle a été regardée, corrigée et revérifiée.

## 1. Qui décide, dans cet ordre

1. Le fondateur : `pitup/memoire/1-essentiel/regles.md`, `fondateur.md`, `apprentissages.md`, `pitup/charte/charte.json`.
2. Le dossier du projet dans `pitup/memoire/2-dossiers/` (ce qui a été validé ou refusé).
3. Cette compétence.
4. `motion-art-direction` (langage de mouvement, énergie, retenue), puis `motionsmith` (brief en 6 blocs, finition, contrôles).
5. Les techniques : `motion-doctrine`, `cut-the-curve`, `seam-craft`, `gsap-*`, `animation-principles`, `shot-composition`, `color-motion`, etc.

Quand deux compétences se contredisent, la plus haute dans cette liste gagne. Conflits déjà tranchés : `2-dossiers/atelier-video.md`.

## 2. Quel outil pour quoi (ce qui existe vraiment ici)

| Besoin | Outil principal | Appui |
|---|---|---|
| Publicité, film de marque, rendu final | **HyperFrames 0.8.181** (`livrer.sh`) | `hyperframes`, `hyperframes-registry`, `motion-doctrine`, `seam-craft` |
| Plan « héros » très fini (flou de mouvement réel, bloom, verre, typo variable) | **Motionsmith** (Canvas/WebGL rendu image par image) | ses recettes ; export vers HyperFrames (`scripts/hyperframes.py`) |
| Typographie animée | GSAP 3.14.2 + SplitText | `gsap-timeline`, `gsap-plugins`, `cut-the-curve`, recette `kinetic-quote` de Motionsmith |
| Interface et appli à l'écran | GSAP (Flip, MotionPath) | `oversized-cursor`, `design-motion-principles`, `video-shotcraft` |
| 3D dans la page (caméra, objets qui sortent de l'écran) | three.js 0.170 | `motion-background`, dossier `motion-saas.md` (Motion 3D v1) |
| Objet 3D réaliste (matière, lumière, reflets) | **Blender 5.2.5**, Cycles CPU, piloté par script `bpy` | rendu en images, monté ensuite dans HyperFrames |
| Son | **`pitup-son`** seulement | les outils son des compétences vidéo ne décident pas |
| Choisir un style et le tenir | **`mg-styles`** (15 styles, MIT) : un prompt par style, `rubric.md` pour noter | `lemo-opuscar` : guides `STYLE.md` (vintage-collage, silkscreen-poster, risograph, living-screencast, glass-product…) et méthode `DIRECTOR.md` (regarder des références avant d'écrire) |
| Rendu peint à la main | `ClaudeAnimationBase` (p5.js + p5.brush, MIT), dans `/home/user/ext/video3` | — |

Dépôts de référence (`installer.sh video3`, clonés dans `/home/user/ext/video3`, hors dépôt) :
- `lemo-opuscar` : code MIT, guides de style CC BY-NC avec permission de les suivre pour nos films. **On les suit, on ne les copie jamais dans le dépôt public.** Le personnage Clawd est exclu.
- Recueils de prompts (`awesome-opus5-5-videos`, `awesome-claude-5-5-videos`) : idées seulement.

Pas disponible ici, ne pas prétendre l'utiliser : Rive (éditeur graphique et compte), Blender MCP (il faut Blender ouvert avec son extension),
After Effects (le fondateur ne l'utilise pas). **Remotion : ne pas rendre avec** : PitUp a une dizaine de salariés, il faudrait la licence entreprise payante (réponse du 3 déc.). Ses compétences et les fiches de `video-shotcraft` servent de règles de métier, à transposer en HyperFrames.

## 3. Les 6 phases (aucune n'est sautée)

1. **Analyse de la référence.** Images clés (`ffmpeg -ss`), planche (`motionsmith/scripts/contact_sheet.py` ou `reverse-any-video`),
   durées de chaque plan, mouvements de caméra, transitions, typo, lumière, rythme et son (`pitup-son` étape 1).
   Écrire une fiche `REFERENCE.md` : séparer **observé** (mesuré, visible sur une image) et **supposé**.
   On reprend les principes, jamais la composition exacte ni les éléments d'un autre (règle « pas de recréation »).
2. **Direction artistique.** Choisir un style dans `mg-styles` ou `lemo-opuscar` et écrire ses 3 signes distinctifs. Règles fixes du fondateur (5 déc.) :
   - articles : **vraies photos** des boutiques, détourées, ombre douce, reflet de lumière ; pas de relief 3D sur un article (« ça se voit pas que c'est réaliste ») ; zoom ≤ 1,3 fois sur une photo de 500 px ;
   - appli : **recadrer** sur l'élément utile (barre de recherche, clic, frappe lettre par lettre, puis la seule carte de l'article), caméra qui suit le curseur, beaucoup de déplacements ; captures réelles de pi-tup.com sans prix (`scratchpad/mhd/crops.cjs` comme modèle) ;
   - musique : lire `musiques_deja_utilisees` dans la charte, prendre un titre pas encore utilisé, vérifier les paroles (faster-whisper), ajouter la ligne dans la charte à la livraison.
   Brief en 6 blocs de Motionsmith (concept, interdits, grille de tempo, revue par temps fort),
   palette et polices de la charte, langage de mouvement, découpage seconde par seconde, accroche et marque dans les 3 premières secondes.
   Proposer **plusieurs pistes** quand il envoie un lot de références (règle du 3 déc.).
3. **Construction.** Une scène à la fois. GSAP pour le mouvement, three.js ou Blender pour la 3D, son calé sur les temps forts.
   Réutiliser d'abord : `pitup/tools/`, `pitup/shared-assets/`, recettes Motionsmith, blocs `hyperframes-registry`.
4. **Prévisualisation.** Images à chaque temps fort et toutes les 0,5 s (`motionsmith/scripts/sample_frames.mjs` ou `ffmpeg`),
   les **regarder** : lisibilité, chevauchements, cadrage téléphone, rythme, transitions sans flash blanc.
5. **Notation de l'attention, puis correction** (demande du fondateur, 5 déc.) :
   - contrôle d'accroche en 8 points de la compétence `virality` (image 0 qui bouge déjà, objet reconnu, élément principal ≥ 40 % du cadre, quelque chose d'extraordinaire avant 3 s, message à 1,2–1,6 s, lisible sans le son, parle du spectateur) ;
   - relecteur **indépendant** (un agent qui n'a pas fabriqué la vidéo) avec la grille `mg-styles/rubric.md` : notes sur 10 (concept, mouvement, typo, finition, son, technique, rétention), corrections classées avec des valeurs ;
   - corriger tout ce qui est sous 7, refaire le rendu, et donner les notes au fondateur avec la vidéo.
   Puis : mouvements raides (courbes), synchronisation, lumière, profondeur, textures. Nouveau rendu, nouvelles images.
6. **Livraison.** `livrer.sh` (−14 LUFS, crête sous −1 dBTP après AAC, dynamique > 10 dB), résolution et images par seconde vérifiées,
   description prête à copier, licences des polices, textures, modèles et sons notées (`son_registre.py verifie`).

## 4. Bloquant avant livraison

- **Rétention d'abord (règle du 10 déc.).** Les 2 premières secondes nomment les gens de Lubumbashi et posent une affirmation qui surprend (« tu n'as plus besoin de… ») pour que la personne se demande « de quoi il parle ? ». La suite répond par étapes, avec une nouvelle information toutes les 2 à 3 s, et garde une raison de rester jusqu'à la fin. Preuves : motion « Toi qui vis à Lubumbashi… » 1,6 K vues en un jour ; motion avec images de Lubumbashi 10,9 K vues.

- Une phase non faite, ou un contrôle annoncé sans avoir été lancé.
- Une ressource dont la licence commerciale n'est pas établie (son, police, texture, modèle 3D, musique).
- Un fichier audio, vidéo de tiers ou capture de vrais utilisateurs dans le dépôt (le dépôt est public).
- Les règles de texte de la charte (pas de phrase qui commence par « PitUp » sauf la signature parlée, seul chiffre « +100 boutiques locales », pas de prix).

## 5. Bibliothèque qui grandit

Après chaque vidéo validée par le fondateur, ranger ce qui resservira :
- code de scène, transition ou effet réutilisable : `pitup/tools/` (avec une ligne dans `3-atelier/outils.md`) ;
- le style validé et ses réglages : le dossier du projet dans `2-dossiers/` ;
- ses retours : `1-essentiel/apprentissages.md` (compétence `pitup-apprentissage`).
Les médias lourds restent hors dépôt (brouillon ou `/home/user/ext`).
