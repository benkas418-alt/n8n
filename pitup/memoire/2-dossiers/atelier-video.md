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
| `remotion-dev/remotion` | vidéo écrite en React, rendue image par image | **Remotion License** : gratuit pour un particulier, une entreprise de 3 salariés au plus ou une association ; au-delà, licence entreprise payante | absent (mais `video-shotcraft` montre ses exemples en Remotion) | **pas installé globalement**. Test 4.0.548 dans le brouillon : 45 images 1080×1920 en 19 s avec le Chromium déjà présent. À n'utiliser qu'après sa réponse sur le nombre de salariés de PitUp |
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

## Test HyperFrames 0.10.10 (3 déc.)

Projet : Motion 3D v1 (749 images, WebGL), copié dans le brouillon, rendu avec 0.10.10 pour le comparer au rendu livré en 0.8.181.
Résultat : voir la ligne ajoutée à la fin de ce dossier.
